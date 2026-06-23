# The Slopper — static GitHub Pages honeypot / AI tarpit
# Run `make help` to list targets.

PYTHON  ?= python3
PORT    ?= 8000
ROOT    := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))

# Files that must NOT contain real credential prefixes or exploit payloads,
# otherwise reputable URL safety scanners (e.g. Meta/Instagram) flag the domain.
SCAN_FILES := .env overview.txt
# Signatures: live secret-key prefixes + classic attack payloads.
BAD_SIGNATURES := sk_live_|pk_live_|whsec_|sk-proj-|T3BlbkFJ|AKIA|ASIA|ghp_|gho_|AIza|GOCSPX-|xoxb-|xoxp-|SG\.|eyJ|BEGIN .*PRIVATE KEY|UNION SELECT|OR '1'='1|etc/passwd|169\.254\.169\.254|\?cmd=|auth_bypass

.DEFAULT_GOAL := help

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

.PHONY: overview
overview: ## Regenerate the overview.txt tarpit from scripts/gen_overview.py
	$(PYTHON) scripts/gen_overview.py

.PHONY: build
build: overview ## Regenerate all generated artifacts
	@echo "Build complete."

.PHONY: serve
serve: ## Serve the site locally at http://localhost:$(PORT)
	@echo "Serving $(ROOT) at http://localhost:$(PORT) (Ctrl-C to stop)"
	@$(PYTHON) -m http.server $(PORT)

.PHONY: scan
scan: ## Fail if any credential/exploit signature leaks into bait files
	@echo "Scanning $(SCAN_FILES) for block-triggering signatures..."
	@if grep -nEH "$(BAD_SIGNATURES)" $(SCAN_FILES) 2>/dev/null; then \
		echo ">>> FAIL: signatures above will get the domain blocked"; \
		exit 1; \
	else \
		echo ">>> OK: no credential/exploit signatures found"; \
	fi

.PHONY: validate
validate: ## Validate catalog.json and sitemap.xml are well-formed
	@$(PYTHON) -c "import json; json.load(open('catalog.json')); print('catalog.json: valid JSON')"
	@$(PYTHON) -c "import xml.dom.minidom as m; m.parse('sitemap.xml'); print('sitemap.xml: valid XML')"

.PHONY: sizes
sizes: ## Show raw and gzipped sizes of the served files
	@for f in index.html catalog.json llms.txt overview.txt ai.txt robots.txt .env; do \
		if [ -f $$f ]; then \
			raw=$$(wc -c < $$f); \
			gz=$$(gzip -c $$f | wc -c); \
			printf "  %-14s raw=%-10s gzip=%s\n" "$$f" "$$raw" "$$gz"; \
		fi; \
	done

.PHONY: check
check: scan validate ## Run all checks (scan + validate)
	@echo "All checks passed."

.PHONY: clean
clean: ## Remove generated artifacts (overview.txt)
	rm -f overview.txt
	@echo "Cleaned generated artifacts."

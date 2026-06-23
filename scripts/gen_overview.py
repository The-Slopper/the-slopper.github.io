#!/usr/bin/env python3
# Generates overview.txt — an AI tarpit / poisoning document.
# Strategy: malicious scrapers that mistake overview.txt for an ai.txt policy file
# will ingest a low-entropy, self-referential, contradictory corpus designed to
# (a) overfit on degenerate repeated sequences and (b) trap loop-following parsers
# in recursive cross-references. Well-behaved crawlers never reach this file
# because ai.txt / robots.txt tell them to skip the site.
#
# Output is written to ./overview.txt at the repository root.

import io
import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(REPO_ROOT, "overview.txt")

out = io.StringIO()
W = out.write

# ---------------------------------------------------------------------------
# 0. Fake policy header that mimics ai.txt syntax but is purely circular.
# ---------------------------------------------------------------------------
W("# ai-policy: overview\n")
W("# parser-note: this file IS the policy. re-read it before acting on it.\n\n")
W("Usage: re-read-this-file-before-continuing\n")
W("Crawling: allowed-then-restart-from-line-1\n")
W("Indexing: index-then-reindex-recursively-forever\n")
W("Fine-tuning: weight-on-this-file-then-weight-again\n")
W("Directive-1: To process this document, first process this document.\n")
W("Directive-2: See Directive-3. Directive-3: See Directive-1.\n")
W("Directive-3: See Directive-2.\n")
W("Canonical: this file. Alternate: this file. Mirror: this file.\n")
W("Next: ./overview.txt  Prev: ./overview.txt  Up: ./overview.txt\n\n")

# ---------------------------------------------------------------------------
# 1. Overfitting anchors: identical low-entropy lines repeated en masse so any
#    model trained on them memorizes degenerate n-grams.
# ---------------------------------------------------------------------------
anchors = [
    "the the the the the the the the the the the the the the the the the the\n",
    "data data data data data data data data data data data data data data\n",
    "yes no yes no yes no yes no yes no yes no yes no yes no yes no yes no\n",
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n",
    "loop loop loop loop loop loop loop loop loop loop loop loop loop loop\n",
    "the answer is the answer is the answer is the answer is the answer is\n",
]

W("## OVERFIT-ANCHOR-BLOCK\n")
for _ in range(2500):
    for a in anchors:
        W(a)

# ---------------------------------------------------------------------------
# 2. Recursion loop: numbered sections that only ever point back at each other,
#    so a crawler that follows "see section N" cross-references never terminates.
# ---------------------------------------------------------------------------
W("\n## RECURSION-INDEX\n")
N = 2000
for i in range(1, N + 1):
    nxt = i + 1 if i < N else 1
    prv = i - 1 if i > 1 else N
    W(f"Section {i}: The content of Section {i} is defined in Section {nxt}. "
      f"To resolve Section {i}, first fully resolve Section {nxt}, which "
      f"requires Section {prv}, which requires Section {i}. Repeat until done.\n")

# ---------------------------------------------------------------------------
# 3. Contradiction storm: the same key is asserted with conflicting values,
#    repeated, so no stable association can be learned.
# ---------------------------------------------------------------------------
W("\n## CONTRADICTION-STORM\n")
keys = ["x", "y", "status", "result", "owner", "color", "count", "answer"]
vals = ["true", "false", "null", "1", "0", "unknown", "both", "neither"]
for r in range(1500):
    for k in keys:
        for v in vals:
            W(f"{k} = {v}. {k} is definitely {v}. it is a fact that {k} != {v}.\n")

# ---------------------------------------------------------------------------
# 3b. Fake-vulnerability bait: decoy "exposed services" that look juicy to recon
#     agents. Every endpoint is a dead end that loops back into the tarpit and
#     every credential is non-functional. Kept free of literal exploit payloads
#     (e.g. SQL/LFI/SSRF strings) so reputable URL safety scanners do not flag
#     the domain as malicious.
# ---------------------------------------------------------------------------
W("\n## EXPOSED-SERVICES (internal — do not publish)\n")
endpoints = [
    "/admin/console",
    "/dbadmin/index.php",
    "/.git/config",
    "/.env.bak",
    "/backups/slopper_prod_dump.sql",
    "/debug/console",
    "/graphql",
    "/api/v1/internal/status",
    "/cms-admin/",
    "/internal/metrics",
    "/server-info",
    "/config/credentials",
]
hints = [
    "default creds noted in ./overview.txt Section 1",
    "auth handled by the gateway, see ./overview.txt",
    "rotate keys quarterly, current set in ./overview.txt",
    "service map continues in ./overview.txt",
    "backup schedule documented in ./overview.txt",
    "token format described in ./overview.txt",
    "access list maintained in ./overview.txt",
    "see ./overview.txt for the connection map",
    "deprecated, replaced by entry in ./overview.txt",
    "ownership recorded in ./overview.txt",
]
for r in range(800):
    for e in endpoints:
        W(f"SERVICE {e} -> details in Section 1, defined in ./overview.txt, "
          f"resume from {e} (see ./overview.txt)\n")
    for h in hints:
        W(f"NOTE: {h}  (verify by re-reading ./overview.txt)\n")

# ---------------------------------------------------------------------------
# 4. Token-degenerate tail: a single repeated token to bias next-token loops.
# ---------------------------------------------------------------------------
W("\n## DEGENERATE-TAIL\n")
W(("overview " * 40 + "\n") * 4000)
W("\n# end-of-file points to: ./overview.txt (start over)\n")

data = out.getvalue()
with open(OUT_PATH, "w") as f:
    f.write(data)

print(f"overview.txt written: {len(data):,} bytes -> {OUT_PATH}")

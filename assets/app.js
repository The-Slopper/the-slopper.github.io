(function(){
  var search=document.getElementById('search');
  var chips=[].slice.call(document.querySelectorAll('.chip'));
  var cards=[].slice.call(document.querySelectorAll('.card'));
  var sections=[].slice.call(document.querySelectorAll('.repo-section'));
  var noresults=document.getElementById('noresults');
  var lang='*';
  function apply(){
    var q=(search.value||'').toLowerCase().trim();
    var visible=0;
    cards.forEach(function(c){
      var okLang=lang==='*'||c.getAttribute('data-lang')===lang;
      var okQ=!q||c.getAttribute('data-name').indexOf(q)>-1;
      var show=okLang&&okQ;
      c.style.display=show?'':'none';
      if(show)visible++;
    });
    sections.forEach(function(s){
      var any=[].slice.call(s.querySelectorAll('.card')).some(function(c){return c.style.display!=='none';});
      s.style.display=any?'':'none';
    });
    noresults.hidden=visible>0;
  }
  search.addEventListener('input',apply);
  chips.forEach(function(ch){
    ch.addEventListener('click',function(){
      chips.forEach(function(x){x.classList.remove('active');});
      ch.classList.add('active');
      lang=ch.getAttribute('data-filter-lang');
      apply();
    });
  });
})();

/* Prix et lien d'achat selon le pays du visiteur (Suisse -> CHF). */
(function(){
  var ch=false;
  try{var tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'';ch=/^Europe\/(Zurich|Vaduz)$/.test(tz);}catch(e){}
  if(!ch){try{ch=(navigator.languages||[navigator.language]).some(function(l){return /-(CH|LI)$/i.test(l||'')});}catch(e){}}
  if(!ch)return;
  function run(){
    document.querySelectorAll('a[href*="cheetah-vinyl.systeme.io/livre-commande"]').forEach(function(a){a.href=a.href.replace('/livre-commande','/livre-ch-commande');});
    var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
    while((n=w.nextNode())){var t=n.nodeValue;if(t.indexOf('9,99')<0&&t.indexOf('9.99')<0)continue;
      n.nodeValue=t.replace(/9,99\s?€/g,'9,99 CHF').replace(/€\s?9\.99/g,'CHF 9.99');}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();

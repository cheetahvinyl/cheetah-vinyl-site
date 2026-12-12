/* cheetah vinyl – prix et lien d'achat selon la zone du visiteur.
   Une seule source de vérité, chargée par cheetahvinyl.com (et utilisable par les pages systeme.io).
   Règle : Suisse = CHF · USA et Canada = USD · zone euro et reste du monde = EUR.
   Le HTML de base est en EUR (livre FR → /livre-commande, livre EN → /book-eur-order) : sans JavaScript, tout reste cohérent.
   Détection : fuseau horaire du navigateur, puis langue (fr-CH, en-US, fr-CA…).
   Afrique : zones prêtes (prix FCFA indicatif), à brancher le jour d'un tunnel mobile money. */
(function(){
  var SIO='https://cheetah-vinyl.systeme.io';
  var ZONES={
    CH:{fr:SIO+'/livre-ch-commande', en:SIO+'/book-ch-order',  prixFr:'9,99 CHF', prixEn:'CHF 9.99'},
    US:{fr:SIO+'/livre-us-commande', en:SIO+'/book-order',     prixFr:'9,99 $',   prixEn:'$9.99'},
    EU:{fr:SIO+'/livre-commande',    en:SIO+'/book-eur-order', prixFr:'9,99 €',   prixEn:'€9.99'},
    // Afrique de l'Ouest (FCFA XOF) et centrale (FCFA XAF) : FCFA arrimé à l'euro (1 € = 655,957 FCFA), paiement en € en attendant un tunnel FCFA.
    XOF:{prixFr:'9,99 € (≈ 6 550 FCFA)', prixEn:'€9.99 (≈ 6,550 FCFA)'},
    XAF:{prixFr:'9,99 € (≈ 6 550 FCFA)', prixEn:'€9.99 (≈ 6,550 FCFA)'}
  };
  var TZ={
    CH:/^Europe\/(Zurich|Vaduz|Busingen)$/,
    US:/^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Juneau|Sitka|Yakutat|Nome|Adak|Metlakatla|Boise|Detroit|Menominee|Indiana\/.+|Kentucky\/.+|North_Dakota\/.+|Toronto|Montreal|Vancouver|Edmonton|Calgary|Winnipeg|Regina|Swift_Current|Halifax|Glace_Bay|Moncton|Goose_Bay|St_Johns|Whitehorse|Dawson|Dawson_Creek|Fort_Nelson|Creston|Yellowknife|Inuvik|Cambridge_Bay|Rankin_Inlet|Resolute|Iqaluit|Atikokan|Blanc-Sablon|Thunder_Bay|Nipigon|Rainy_River|Pangnirtung)|Pacific\/Honolulu|US\/.+|Canada\/.+)$/,
    XOF:/^Africa\/(Dakar|Abidjan|Bamako|Ouagadougou|Niamey|Lome|Porto-Novo|Bissau)$/,
    XAF:/^Africa\/(Douala|Libreville|Bangui|Ndjamena|Brazzaville|Malabo)$/
  };
  var zone=null,tz='';
  try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'';}catch(e){}
  for(var k in TZ){if(TZ[k].test(tz)){zone=k;break;}}
  if(!zone){try{var L=navigator.languages||[navigator.language];
    if(L.some(function(l){return /-(CH|LI)$/i.test(l||'')}))zone='CH';
    else if(!tz&&L.some(function(l){return /-(US|CA)$/i.test(l||'')}))zone='US';}catch(e){}}
  zone=zone||'EU';
  window.cvZone=zone;
  var Z=ZONES[zone], D=ZONES.EU;
  var lienFr=Z.fr||D.fr, lienEn=Z.en||D.en;
  // ---- Provenance (attribution) ----
  // On garde la 1re source externe de la visite : utm des liens courts, sinon le site d'où vient le visiteur, sinon « direct ».
  // sessionStorage pour la visite (aucun identifiant, rien de personnel) ; localStorage 30 jours seulement si le visiteur a accepté la mesure d'audience.
  var SK='cv_src',src=null,P=new URLSearchParams(location.search);
  function ok(){try{return localStorage.getItem('cv_consent')==='granted'}catch(e){return false}}
  function valid(x){return !!(x&&typeof x.s==='string'&&x.s&&x.t&&Date.now()-x.t<2592e6)}
  try{src=JSON.parse(sessionStorage.getItem(SK)||'null')}catch(e){}
  if(!valid(src))src=null;
  if(!src&&ok()){try{var t=JSON.parse(localStorage.getItem(SK)||'null');if(valid(t))src=t}catch(e){}}
  var us=P.get('utm_source');
  if(us&&us!=='site'){src={s:us,m:P.get('utm_medium')||'',c:P.get('utm_campaign')||'',p:location.pathname,t:Date.now()}}
  else if(!src){var r='';try{r=document.referrer?new URL(document.referrer).hostname.replace(/^www\./,''):''}catch(e){}
    var ext=r&&r!==location.hostname.replace(/^www\./,'')&&r.indexOf('cheetahvinyl.com')<0;
    src={s:ext?r:'direct',m:ext?'referral':'none',c:'',p:location.pathname,t:Date.now()}}
  try{sessionStorage.setItem(SK,JSON.stringify(src))}catch(e){}
  if(ok()){try{localStorage.setItem(SK,JSON.stringify(src))}catch(e){}}
  window.cvSrc=src;
  // Quand le visiteur accepte la mesure d'audience, on garde aussi la provenance 30 jours ; on signale le choix à GTM.
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#cvc button[data-c]');if(!b)return;var c=b.getAttribute('data-c');
    if(c==='granted'){try{localStorage.setItem(SK,JSON.stringify(src))}catch(err){}}
    try{window.dataLayer=window.dataLayer||[];dataLayer.push({event:'cv_consent',cv_consent:c})}catch(err){}},true);
  function slug(x){return String(x||'').replace(/[^a-z0-9_.-]+/gi,'-').slice(0,60)}
  function lang(){return (document.documentElement.lang||'fr').slice(0,2)}
  function pos(a){return a.getAttribute('data-pos')||(a.closest('.mbar')?'mbar':a.closest('header,.hero')?'hero':a.closest('#xend,.xend,footer')?'end':'body')}
  function entry(){return (src.p||'/').replace(/^\/|\.html$|\/$/g,'').replace(/\//g,'-')||'accueil'}
  function tag(a){ // ajoute la provenance au lien vers le bon de commande systeme.io
    var h=a.getAttribute('href')||'';if(h.indexOf('cheetah-vinyl.systeme.io')<0)return;
    var u;try{u=new URL(h)}catch(e){return}
    u.searchParams.set('utm_source',src.s);u.searchParams.set('utm_medium',src.m||'none');
    if(src.c)u.searchParams.set('utm_campaign',src.c);
    u.searchParams.set('utm_content',entry()+'_'+lang());u.searchParams.set('utm_term',pos(a));
    a.setAttribute('href',u.toString());
  }
  // Mesure : zone, source et emplacement du clic d'achat (GoatCounter, sans cookie).
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="cheetah-vinyl.systeme.io"]');
    if(!a)return;tag(a);
    try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'achat-'+slug(zone)+'-'+slug(src.s)+'-'+slug(pos(a)),title:'Clic achat '+zone+' · '+src.s+' · '+pos(a),event:true});}catch(err){}},true);
  function tagAll(){document.querySelectorAll('a[href*="cheetah-vinyl.systeme.io"]').forEach(tag)}
  if(zone==='EU'){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',tagAll);else tagAll();return;} // le HTML est déjà en EUR
  var RE_FR=/(livre|livre-ch|livre-us)-commande(?=$|[?#])/, RE_EN=/(book|book-eur|book-ch)-order(?=$|[?#])/;
  function run(){
    document.querySelectorAll('a[href*="-commande"],a[href*="-order"]').forEach(function(a){
      var h=a.getAttribute('href')||'';
      if(h.indexOf('systeme.io')<0&&h.charAt(0)!=='/')return;
      var q=h.replace(/^[^?#]*/,'');
      if(RE_FR.test(h.replace(/[?#].*$/,'')))a.setAttribute('href',lienFr+q);
      else if(RE_EN.test(h.replace(/[?#].*$/,'')))a.setAttribute('href',lienEn+q);
    });
    var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
    while((n=w.nextNode())){var pn=n.parentNode&&n.parentNode.nodeName;if(/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|TEXTAREA)$/.test(pn))continue;
      var t=n.nodeValue;if(t.indexOf('9,99')<0&&t.indexOf('9.99')<0)continue;
      n.nodeValue=t.replace(/9,99(\s|\u00a0)?(€|\$|CHF)(?!\s*\(≈)/g,Z.prixFr).replace(/(€|\$|CHF\s?)9\.99(?!\s*\(≈)/g,Z.prixEn);}
  }
  function all(){run();tagAll()}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',all);else all();
})();

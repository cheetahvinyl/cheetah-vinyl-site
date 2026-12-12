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
  // Mesure : zone du visiteur au clic sur un bouton d'achat (GoatCounter).
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="systeme.io/livre"],a[href*="systeme.io/book"],a[href*="-commande"],a[href*="-order"]');
    if(a){try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'achat-zone-'+zone,title:'Clic achat zone '+zone,event:true});}catch(err){}}},true);
  if(zone==='EU')return; // le HTML est déjà en EUR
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
    while((n=w.nextNode())){var t=n.nodeValue;if(t.indexOf('9,99')<0&&t.indexOf('9.99')<0)continue;
      n.nodeValue=t.replace(/9,99(\s|&nbsp;| )?(€|\$|CHF)/g,Z.prixFr).replace(/(€|\$|CHF\s?)9\.99/g,Z.prixEn);}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();

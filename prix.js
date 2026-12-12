/* cheetah vinyl – prix et lien d'achat selon la zone du visiteur.
   Une seule source de vérité, chargée par cheetahvinyl.com ET par la page de vente systeme.io.
   Détection : fuseau horaire du navigateur, puis langue (fr-CH, de-CH…).
   Pour ouvrir une nouvelle zone (ex. tunnel FCFA avec mobile money) : remplir `lien` et `prix` de la zone. */
(function(){
  var SIO='https://cheetah-vinyl.systeme.io';
  var ZONES={
    CH:  {lien:SIO+'/livre-ch-commande', prix:'9,99 CHF', prixEn:'CHF 9.99'},
    // Afrique de l'Ouest (UEMOA, FCFA XOF) et centrale (CEMAC, FCFA XAF) : FCFA arrimé à l'euro (1 € = 655,957 FCFA).
    // En attendant un tunnel FCFA + mobile money (Flutterwave/CinetPay…), paiement en € par carte, prix FCFA indicatif.
    XOF: {lien:null, prix:'9,99 € (≈ 6 550 FCFA)', prixEn:'€9.99 (≈ 6,550 FCFA)'},
    XAF: {lien:null, prix:'9,99 € (≈ 6 550 FCFA)', prixEn:'€9.99 (≈ 6,550 FCFA)'},
    // Zones prêtes, encore sans tunnel dédié (prix et lien par défaut) :
    KE:{}, NG:{}, GH:{}, ZA:{}, CD:{}, MA:{}, US:{}
  };
  var TZ={
    CH:/^Europe\/(Zurich|Vaduz)$/,
    XOF:/^Africa\/(Dakar|Abidjan|Bamako|Ouagadougou|Niamey|Lome|Porto-Novo|Bissau)$/,
    XAF:/^Africa\/(Douala|Libreville|Bangui|Ndjamena|Brazzaville|Malabo)$/,
    KE:/^Africa\/Nairobi$/, NG:/^Africa\/Lagos$/, GH:/^Africa\/Accra$/, ZA:/^Africa\/Johannesburg$/,
    CD:/^Africa\/(Kinshasa|Lubumbashi)$/, MA:/^Africa\/Casablanca$/, US:/^America\//
  };
  var zone=null,tz='';
  try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'';}catch(e){}
  for(var k in TZ){if(TZ[k].test(tz)){zone=k;break;}}
  if(!zone){try{if((navigator.languages||[navigator.language]).some(function(l){return /-(CH|LI)$/i.test(l||'')}))zone='CH';}catch(e){}}
  window.cvZone=zone||'EU';
  // Mesure : zone du visiteur au clic sur un bouton d'achat (GoatCounter), pour savoir où ouvrir un tunnel local.
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="systeme.io/livre"],a[href*="systeme.io/book"],a[href*="-commande"],a[href*="book-order"]');
    if(a){try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'achat-zone-'+window.cvZone,title:'Clic achat zone '+window.cvZone,event:true});}catch(err){}}},true);
  var Z=zone&&ZONES[zone];
  if(!Z||(!Z.lien&&!Z.prix))return;
  function run(){
    if(Z.lien)document.querySelectorAll('a[href*="cheetah-vinyl.systeme.io/livre-commande"],a[href="/livre-commande"]').forEach(function(a){a.href=Z.lien;});
    if(Z.prix){var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;
      while((n=w.nextNode())){var t=n.nodeValue;if(t.indexOf('9,99')<0&&t.indexOf('9.99')<0)continue;
        n.nodeValue=t.replace(/9,99\s?€/g,Z.prix).replace(/€\s?9\.99/g,Z.prixEn||Z.prix);}}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();

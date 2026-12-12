#!/usr/bin/env python3
"""Supermarché cheetah vinyl : barre des rayons en haut, bloc livre (achat direct) + rayons
en bas de chaque histoire, bouton livre dans la barre mobile. Idempotent (marqueurs)."""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")

NAV_CSS = ("<style>.cvs-top{display:flex;align-items:center;gap:6px;overflow-x:auto;white-space:nowrap;"
 "background:#10291c;padding:8px max(16px,env(safe-area-inset-left,0px));scrollbar-width:none;"
 "font:600 14px Poppins,sans-serif;position:relative;z-index:30;box-sizing:border-box;width:100%;max-width:100vw;align-self:stretch;flex:none}.cvs-top::-webkit-scrollbar{display:none}"
 ".cvs-top a{color:#f3e6c8;text-decoration:none;padding:7px 12px;border-radius:999px;flex:none}"
 ".cvs-top a:hover{background:rgba(243,230,200,.12)}.cvs-top .h{font-weight:800;margin-right:4px;padding-left:0}"
 ".cvs-top .b{background:#e3a21a;color:#14301f;font-weight:800}.cvs-top .b:hover{background:#f0b43a}</style>")
NAV = ('<!--CVSNAV--><nav class="cvs-top" aria-label="Rayons / Sections">' + NAV_CSS +
 '<a class="h" href="/">cheetah vinyl</a>'
 '<a class="b" href="/ebook.html?utm_source=site&amp;utm_medium=nav&amp;utm_campaign=livre">📖 <span data-l="fr">Le livre · 9,99 €</span><span data-l="en">The book · €9.99</span></a>'
 '<a href="/#histoires"><span data-l="fr">Histoires</span><span data-l="en">Stories</span></a>'
 '<a href="/#africa">Africa</a><a href="/#reggae">Reggae</a>'
 '<a href="/#guides">🎁 <span data-l="fr">Guides offerts</span><span data-l="en">Free guides</span></a>'
 '</nav><!--/CVSNAV-->')

SHOP_CSS = ("<style>.cvs{background:#1c4630;color:#f3e6c8;border-radius:22px;padding:24px;margin:34px auto 10px;max-width:1100px;font-family:Poppins,sans-serif}"
 ".cvs .bk{display:grid;grid-template-columns:130px 1fr;gap:22px;align-items:center}"
 ".cvs .cv img{width:100%;height:auto;display:block;border-radius:6px;box-shadow:0 10px 22px rgba(0,0,0,.35);transform:rotate(-2deg)}"
 ".cvs .k{font:700 12px Poppins,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#e3a21a}"
 ".cvs h2{color:#f3e6c8!important;margin:.25em 0 .3em!important;font-size:clamp(22px,3vw,28px)!important;line-height:1.15}"
 ".cvs p{margin:0 0 12px;font-size:16px;line-height:1.5}"
 ".cvs .pr{display:inline-block;background:#f3e6c8;color:#14301f;font-weight:800;border-radius:10px;padding:2px 12px;margin-bottom:12px}"
 ".cvs .bt{display:flex;flex-wrap:wrap;gap:10px;align-items:center}"
 ".cvs .buy{display:inline-block;background:#e3a21a;color:#14301f;font-weight:800;text-decoration:none;border-radius:999px;padding:12px 22px}"
 ".cvs .buy.alt{background:transparent;color:#f3e6c8;border:2px solid #e3a21a;padding:10px 20px}"
 ".cvs .fr{display:block;margin-top:12px;color:#f3e6c8;font-weight:600}"
 ".cvs .ry{margin-top:22px;padding-top:18px;border-top:1px solid rgba(243,230,200,.2)}"
 ".cvs .ry .k{margin-bottom:10px}.cvs .rg{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}"
 ".cvs .rg a{display:block;background:rgba(10,30,20,.45);border:1px solid rgba(243,230,200,.18);border-radius:14px;padding:12px 14px;color:#f3e6c8;text-decoration:none}"
 ".cvs .rg a:hover{border-color:#e3a21a}.cvs .rg b{display:block;font-size:15px}.cvs .rg small{color:#cfc3a5;font-size:13px}"
 ".cvs .rs{font-size:13px;color:#cfc3a5;margin:10px 0 0}.cvs .sp{font-size:13px;color:#e3a21a;font-weight:600;margin:0 0 10px}"
 ".cvs{box-sizing:border-box;max-width:min(1100px,calc(100vw - 24px))}.cvs .pv{margin-top:18px;min-width:0;max-width:100%}.cvs .pv .k{margin-bottom:8px}.cvs .pg{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none}.cvs .pg::-webkit-scrollbar{display:none}"
 ".cvs .pg a{flex:none}.cvs .pg img{width:120px;height:170px;object-fit:cover;border-radius:6px;display:block;box-shadow:0 6px 14px rgba(0,0,0,.3)}"
 ".cvs .pg small{display:block;font-size:12px;color:#cfc3a5;margin-top:4px;max-width:120px}"
 "@media(max-width:560px){.cvs{padding:18px}.cvs .bk{grid-template-columns:90px 1fr;gap:14px}}</style>")

def shop(slug):
    u = lambda dest, lang: f"{dest}?lang={lang}&amp;utm_source=site&amp;utm_medium=article&amp;utm_campaign=livre&amp;utm_content={slug}"
    return ('<!--CVSHOP--><aside class="cvs" aria-label="Le livre et les rayons / The book and sections">' + SHOP_CSS +
     '<div class="bk">'
     f'<a class="cv" href="{u("ebook.html","fr")}" data-l="fr"><img src="ebook-cover-fr.jpg" alt="Couverture du livre Tu connais la chanson. Pas l’histoire." width="700" height="991" loading="lazy"></a>'
     f'<a class="cv" href="{u("ebook.html","en")}" data-l="en"><img src="ebook-cover-en.jpg" alt="Cover of the book You know the song. Not the story." width="700" height="991" loading="lazy"></a>'
     '<div><div class="k"><span data-l="fr">Le livre cheetah vinyl</span><span data-l="en">The cheetah vinyl book</span></div>'
     '<h2><span data-l="fr">Tu connais la chanson. Pas l’histoire.</span><span data-l="en">You know the song. Not the story.</span></h2>'
     '<p><span data-l="fr">30 chansons cultes de la soul, du funk et du disco racontées de l’intérieur, avec une playlist Spotify et un blind test.</span><span data-l="en">30 iconic soul, funk and disco songs told from the inside, with a Spotify playlist and a music quiz.</span></p>'
     '<p class="sp"><span data-l="fr">Par cheetah vinyl · plus de 49 000 abonnés sur TikTok, Facebook et Instagram</span><span data-l="en">By cheetah vinyl · 49,000+ followers on TikTok, Facebook and Instagram</span></p>'
     '<span class="pr"><span data-l="fr">9,99 €</span><span data-l="en">€9.99</span></span>'
     '<div class="bt"><a class="buy" href="https://cheetah-vinyl.systeme.io/livre-commande" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
     '<a class="buy alt" href="https://cheetah-vinyl.systeme.io/book-eur-order" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a></div>'
     '<p class="rs"><span data-l="fr">🔒 Paiement sécurisé · Lisible sur téléphone · reçu par e-mail juste après l’achat</span><span data-l="en">🔒 Secure payment · Readable on your phone · arrives by email right after purchase</span></p>'
     f'<span data-l="fr"><a class="fr" href="{u("extrait.html","fr")}">📖 Lire le premier chapitre gratuit →</a></span>'
     f'<span data-l="en"><a class="fr" href="{u("extrait.html","en")}">📖 Read the first chapter free →</a></span>'
     '</div></div>'
     '<div class="pv"><div class="k"><span data-l="fr">Feuillette le livre</span><span data-l="en">Flip through the book</span></div><div class="pg">'
     + ''.join(f'<a href="{u("ebook.html",l)}#ebpages" data-l="{l}"><img src="ebook-thumb-{i}-{l}.jpg" alt="{a}" width="240" height="340" loading="lazy"><small>{a}</small></a>'
       for l,i,a in (('fr',1,'Le chapitre « Daddy Cool »'),('fr',3,'Le sommaire des 30 chansons'),('fr',2,'Le chapitre « Juicy Fruit »'),
                     ('en',1,'The “Daddy Cool” chapter'),('en',3,'The contents: 30 songs'),('en',2,'The “Juicy Fruit” chapter')))
     + '</div></div>'
     '<div class="ry"><div class="k"><span data-l="fr">Aussi chez cheetah vinyl</span><span data-l="en">Also at cheetah vinyl</span></div><div class="rg">'
     '<a href="/#histoires"><b><span data-l="fr">Histoires soul, funk & disco</span><span data-l="en">Soul, funk & disco stories</span></b><small><span data-l="fr">Derrière les tubes</span><span data-l="en">Behind the hits</span></small></a>'
     '<a href="/#africa"><b>Cheetah Africa</b><small><span data-l="fr">Musique africaine 1950–1999</span><span data-l="en">African music 1950–1999</span></small></a>'
     '<a href="/#reggae"><b>Cheetah Reggae</b><small><span data-l="fr">Ska, roots, dancehall</span><span data-l="en">Ska, roots, dancehall</span></small></a>'
     '<a href="/africa100.html"><b>🎁 <span data-l="fr">Guide offert</span><span data-l="en">Free guide</span></b><small><span data-l="fr">100 albums africains</span><span data-l="en">100 African albums</span></small></a>'
     '<a href="/reggae100.html"><b>🎁 <span data-l="fr">Guide offert</span><span data-l="en">Free guide</span></b><small><span data-l="fr">100 albums reggae</span><span data-l="en">100 reggae albums</span></small></a>'
     '</div></div>'
     "<script>document.querySelectorAll('.cvs [data-buy]').forEach(function(a){a.addEventListener('click',function(){var l=a.getAttribute('data-buy');"
     "try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'clic-acheter-'+l+'-histoire',title:'Clic Acheter (histoire)',event:true})}catch(e){}"
     f"try{{if(window.gtag)gtag('event','clic_acheter',{{langue:l,page:'{slug}',transport_type:'beacon'}})}}catch(e){{}}}})}})</script>"
     '</aside><!--/CVSHOP-->')


MID_CSS = ("<style>.cvm{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;background:#1c4630;color:#f3e6c8;border-radius:16px;padding:12px 16px;margin:22px 0;font:500 15px/1.4 Poppins,sans-serif}"
 ".cvm .t{flex:1 1 220px}.cvm b{color:#e3a21a}.cvm a{display:inline-block;background:#e3a21a;color:#14301f;font-weight:800;text-decoration:none;border-radius:999px;padding:9px 16px;white-space:nowrap}"
 ".cvm a.alt{background:transparent;color:#f3e6c8;border:2px solid #e3a21a;padding:7px 14px}</style>")
def mid(slug):
    return ('<!--CVMID--><aside class="cvm" aria-label="Le livre / The book">' + MID_CSS +
     '<span class="t">📖 <b><span data-l="fr">Le livre</span><span data-l="en">The book</span></b> · '
     '<span data-l="fr">L’histoire derrière 30 tubes soul, funk &amp; disco · Reçu par e-mail tout de suite · 9,99 €</span><span data-l="en">The story behind 30 soul, funk &amp; disco hits · Sent by email instantly · €9.99</span></span>'
     '<a href="https://cheetah-vinyl.systeme.io/livre-commande" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
     '<a class="alt" href="https://cheetah-vinyl.systeme.io/book-eur-order" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a>'
     "<script>document.currentScript.parentNode.querySelectorAll('[data-buy]').forEach(function(a){a.addEventListener('click',function(){var l=a.getAttribute('data-buy');"
     "try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'clic-acheter-'+l+'-histoire-milieu',title:'Clic Acheter (milieu histoire)',event:true})}catch(e){}"
     f"try{{if(window.gtag)gtag('event','clic_acheter',{{langue:l,page:'{slug}',position:'milieu',transport_type:'beacon'}})}}catch(e){{}}}})}})</script>"
     '</aside><!--/CVMID-->')


BOOK = {"boney-m-daddy-cool","emotions-best-of-my-love","a-taste-of-honey-boogie-oogie-oogie","chic-le-freak",
 "cheryl-lynn-got-to-be-real","gloria-gaynor-i-will-survive","earth-wind-fire-september","jacksons-blame-it-on-the-boogie",
 "whispers-and-the-beat-goes-on","sugarhill-gang-rappers-delight","patrick-hernandez-born-to-be-alive","kool-and-the-gang-ladies-night",
 "anita-ward-ring-my-bell","george-benson-give-me-the-night","brothers-johnson-stomp","yarbrough-peoples-dont-stop-the-music",
 "odyssey-going-back-to-my-roots","imagination-just-an-illusion","patrice-rushen-forget-me-nots","fat-larrys-band-act-like-you-know",
 "indeep-last-night-a-dj-saved-my-life","shalamar-a-night-to-remember","oliver-cheatham-get-down-saturday-night","mtume-juicy-fruit",
 "break-machine-street-dance","rufus-chaka-khan-aint-nobody","cherrelle-alexander-oneal-saturday-love","mac-band-roses-are-red",
 "womack-womack-teardrops","technotronic-pump-up-the-jam"}

END_CSS = ("<style>.cve{display:grid;grid-template-columns:120px 1fr;gap:20px;align-items:center;background:#1c4630;color:#f3e6c8;border-radius:20px;padding:22px;margin:30px 0 8px;font:500 15px/1.5 Poppins,sans-serif}"
 ".cve img{width:100%;height:auto;display:block;border-radius:6px;box-shadow:0 10px 22px rgba(0,0,0,.35);transform:rotate(-2deg)}"
 ".cve .k{color:#e3a21a;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:12px}"
 ".cve h3{font:800 clamp(20px,4.6vw,25px)/1.2 Poppins,sans-serif;margin:6px 0 10px;color:#f3e6c8}"
 ".cve ul{list-style:none;padding:0;margin:0 0 14px;font-size:14px}.cve li{margin:0 0 6px;padding-left:16px;position:relative}.cve li:before{content:'';position:absolute;left:0;top:.6em;width:7px;height:7px;border-radius:50%;background:#e3a21a}"
 ".cve li b{color:#e3a21a}.cve .bt{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 10px}"
 ".cve .pr{font:800 22px Poppins,sans-serif;color:#e3a21a;margin-right:4px}"
 ".cve .bt a{display:inline-block;background:#e3a21a;color:#14301f;font-weight:800;text-decoration:none;border-radius:999px;padding:11px 18px}"
 ".cve .bt a.alt{background:transparent;color:#f3e6c8;border:2px solid #e3a21a;padding:9px 16px}"
 ".cve .tr{font-size:13px;color:#cfc3a5;margin:0}.cve .tr a{color:#e3a21a;font-weight:700}"
 ".cve.g{grid-template-columns:1fr}.cve.g p{margin:0 0 14px}"
 "@media(max-width:520px){.cve{grid-template-columns:84px 1fr;gap:14px;padding:18px}.cve.g{grid-template-columns:1fr}}</style>")

def end_book(slug):
    u = lambda dest, lang: f"{dest}?lang={lang}&amp;utm_source=site&amp;utm_medium=fin-histoire&amp;utm_campaign=livre&amp;utm_content={slug}"
    if slug in BOOK:
        h = ('<span data-l="fr">Cette chanson est dans notre livre… avec 29 autres histoires.</span>'
             '<span data-l="en">This song is in our book… along with 29 other stories.</span>')
    else:
        h = ('<span data-l="fr">Tu as aimé cette histoire ? 30 autres t’attendent dans le livre.</span>'
             '<span data-l="en">Enjoyed this story? 30 more are waiting in the book.</span>')
    return ('<!--CVEND--><aside class="cve" aria-label="Le livre / The book">' + END_CSS +
     f'<a href="{u("ebook.html","fr")}" data-l="fr"><img src="ebook-cover-fr.jpg" alt="Couverture du livre Tu connais la chanson. Pas l’histoire." width="700" height="991" loading="lazy"></a>'
     f'<a href="{u("ebook.html","en")}" data-l="en"><img src="ebook-cover-en.jpg" alt="Cover of the book You know the song. Not the story." width="700" height="991" loading="lazy"></a>'
     '<div><div class="k"><span data-l="fr">Le livre cheetah vinyl</span><span data-l="en">The cheetah vinyl book</span></div>'
     f'<h3>{h}</h3><ul>'
     '<li><b>Le Freak</b> · <span data-l="fr">refoulés au Studio 54, ils écrivent leur plus gros tube</span><span data-l="en">turned away at Studio 54, they wrote their biggest hit</span></li>'
     '<li><b>September</b> · <span data-l="fr">le mot le plus célèbre du disco ne veut rien dire</span><span data-l="en">the most famous word in disco means nothing</span></li>'
     '<li><b>Daddy Cool</b> · <span data-l="fr">une intro jouée avec un crayon sur les dents</span><span data-l="en">an intro played with a pencil against the teeth</span></li>'
     '</ul><div class="bt"><span class="pr"><span data-l="fr">9,99 €</span><span data-l="en">€9.99</span></span>'
     '<a href="https://cheetah-vinyl.systeme.io/livre-commande" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
     '<a class="alt" href="https://cheetah-vinyl.systeme.io/book-eur-order" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a></div>'
     '<p class="tr"><span data-l="fr">🔒 Apple Pay · PayPal · carte · reçu par e-mail tout de suite · </span><span data-l="en">🔒 Apple Pay · PayPal · card · sent by email instantly · </span>'
     f'<span data-l="fr"><a href="{u("extrait.html","fr")}">Lire le 1er chapitre gratuit →</a></span><span data-l="en"><a href="{u("extrait.html","en")}">Read chapter 1 free →</a></span></p></div>'
     "<script>document.currentScript.parentNode.querySelectorAll('[data-buy]').forEach(function(a){a.addEventListener('click',function(){var l=a.getAttribute('data-buy');"
     "try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'clic-acheter-'+l+'-histoire-fin',title:'Clic Acheter (fin histoire)',event:true})}catch(e){}"
     f"try{{if(window.gtag)gtag('event','clic_acheter',{{langue:l,page:'{slug}',position:'fin',transport_type:'beacon'}})}}catch(e){{}}}})}})</script>"
     '</aside><!--/CVEND-->')


KIT_FORM = "10320023"
MAIL_CSS = ("<style>.cvmail{margin:16px 0 0;padding-top:14px;border-top:1px solid rgba(243,230,200,.2)}.cvmail p{margin:0 0 10px;font-size:14px}"
 ".cvmail form{display:flex;flex-wrap:wrap;gap:8px}.cvmail input{flex:1 1 200px;min-width:0;font:500 16px Poppins,sans-serif;padding:11px 14px;border-radius:999px;border:2px solid #e3a21a;background:#f3e6c8;color:#14301f}"
 ".cvmail button{font:800 15px Poppins,sans-serif;background:#e3a21a;color:#14301f;border:0;border-radius:999px;padding:11px 18px;cursor:pointer}"
 ".cvmail small{display:block;margin-top:8px;font-size:12px;color:#cfc3a5}.cvmail .ok{display:none;font-weight:700;color:#e3a21a}</style>")
def mail_form(g, slug):
    return ('<div class="cvmail">' + MAIL_CSS +
     '<p><span data-l="fr">✉️ Reçois le guide complet par e-mail, avec une nouvelle histoire chaque semaine :</span><span data-l="en">✉️ Get the full guide by email, with a new story every week:</span></p>'
     f'<form action="https://app.kit.com/forms/{KIT_FORM}/subscriptions" method="post" data-guide-url="{g}.html?utm_source=kit&amp;utm_medium=form&amp;utm_campaign={g}">'
     '<input type="email" name="email_address" required autocomplete="email" placeholder="email@exemple.com" aria-label="E-mail">'
     '<button type="submit"><span data-l="fr">Je le veux</span><span data-l="en">Send it to me</span></button></form>'
     '<p class="ok"><span data-l="fr">C’est envoyé ! Ouvre l’e-mail de cheetah vinyl et clique sur le bouton pour débloquer le guide. (Pense aux spams.)</span><span data-l="en">Sent! Open the email from cheetah vinyl and tap the button to unlock the guide. (Check your spam folder too.)</span></p>'
     '<small><span data-l="fr">Pas de spam. Désinscription en un clic.</span><span data-l="en">No spam. Unsubscribe in one click.</span></small>'
     "<script>(function(){var w=document.currentScript.parentNode,f=w.querySelector('form'),ok=w.querySelector('.ok');"
     "f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');b.disabled=true;"
     "try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'inscription-email-" + g + "',title:'Inscription e-mail (" + g + ")',event:true})}catch(x){}"
     "fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(j){"
     "if(j&&j.status==='success'){f.style.display='none';ok.style.display='block'}"
     "else{b.disabled=false;var i=f.querySelector('input');i.setCustomValidity(document.documentElement.lang==='en'?'Please check your email address':'Vérifie ton adresse e-mail');i.reportValidity();i.oninput=function(){i.setCustomValidity('')}}})"
     ".catch(function(){f.submit()})})})()</script></div>")

def end_guide(slug, sec):
    g = "africa100" if sec == "africa" else "reggae100"
    fr = "100 albums africains à connaître" if sec == "africa" else "100 albums reggae à connaître"
    en = "100 African albums you need to know" if sec == "africa" else "100 reggae albums you need to know"
    pfr = ("Notre sélection, de 1950 à 1999 : un album par artiste, avec sa pochette, son année et son pays." if sec == "africa"
           else "Notre sélection, du ska au dancehall : un album par artiste, avec sa pochette et son année.")
    pen = ("Our pick, from 1950 to 1999: one album per artist, with its cover, year and country." if sec == "africa"
           else "Our pick, from ska to dancehall: one album per artist, with its cover and year.")
    return ('<!--CVEND--><aside class="cve g" aria-label="Guide offert / Free guide">' + END_CSS +
     '<div><div class="k">🎁 <span data-l="fr">Guide offert</span><span data-l="en">Free guide</span></div>'
     f'<h3><span data-l="fr">{fr}</span><span data-l="en">{en}</span></h3>'
     f'<p><span data-l="fr">{pfr}</span><span data-l="en">{pen}</span></p>'
     f'<div class="bt"><a href="{g}.html?utm_source=site&amp;utm_medium=fin-histoire&amp;utm_campaign={g}&amp;utm_content={slug}" data-guide="{g}"><span data-l="fr">Feuilleter le début du guide →</span><span data-l="en">Preview the guide →</span></a></div>'
     + mail_form(g, slug) + '</div>'
     "<script>document.currentScript.parentNode.querySelectorAll('[data-guide]').forEach(function(a){a.addEventListener('click',function(){"
     f"try{{if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'clic-guide-{g}-fin',title:'Clic guide (fin histoire)',event:true}})}}catch(e){{}}}})}})</script>"
     '</aside><!--/CVEND-->')

def section(t):
    m = re.search(r'<a class="back" href="[^"]*">([^<]*)', t)
    b = (m.group(1) if m else "").lower()
    return "africa" if "africa" in b else "reggae" if "reggae" in b else "vinyl"

EXTRA = {"news.html", "partenariats.html", "404.html"}  # pages hors histoires qui reçoivent aussi le bloc livre

GUIDES = {"africa100.html", "reggae100.html"}   # encart livre dès le 2e écran (en plus du bloc de fin)
EBQ = ('<!--CVEBQ--><div class="ebq"><style>.ebq{display:none;align-items:center;flex-wrap:wrap;gap:8px 10px;margin:14px 0 6px}'
 '.ebq b{font:800 26px Poppins,sans-serif;color:#e3a21a;margin-right:4px}.ebq a{display:inline-block;background:#e3a21a;color:#14301f;font:800 15px Poppins,sans-serif;text-decoration:none;border-radius:999px;padding:10px 16px}'
 '.ebq a.alt{background:transparent;color:#f3e6c8;border:2px solid #e3a21a;padding:8px 14px}@media(max-width:759px){.ebq{display:flex}}</style>'
 '<b><span data-l="fr">9,99 €</span><span data-l="en">€9.99</span></b>'
 '<a href="https://cheetah-vinyl.systeme.io/livre-commande" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
 '<a class="alt" href="https://cheetah-vinyl.systeme.io/book-eur-order" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a></div><!--/CVEBQ-->')

MBAR_OLD = '<a href="news.html">News</a>'
MBAR_NEW = '<a href="/ebook.html?utm_source=site&amp;utm_medium=mbar&amp;utm_campaign=livre">📖 <span data-l="fr">Livre</span><span data-l="en">Book</span></a>'

only = sys.argv[1:]
files = only or sorted(glob.glob("*.html"))
stats = dict(nav=0, shop=0, mbar=0)
for f in files:
    if f.startswith("google") or f == "index.html":
        continue
    t = open(f, encoding="utf-8").read(); o = t
    t = re.sub(r"<!--CVSNAV-->.*?<!--/CVSNAV-->", "", t, flags=re.S)
    t = re.sub(r"<!--CVSHOP-->.*?<!--/CVSHOP-->", "", t, flags=re.S)
    t = re.sub(r"<!--CVMID-->.*?<!--/CVMID-->", "", t, flags=re.S)
    t = re.sub(r"<!--CVEBQ-->.*?<!--/CVEBQ-->", "", t, flags=re.S)
    if f in GUIDES and '<main class="wrap km">' in t:
        t = t.replace('<main class="wrap km">', '<main class="wrap km">' + mid(f[:-5]), 1); stats["guide_mid"] = stats.get("guide_mid", 0) + 1
    if f == "ebook.html" and '<div class="kicker">' in t:
        t = t.replace('<div class="kicker">', EBQ + '<div class="kicker">', 1)
        t = t.replace('<span data-l="fr">Acheter le livre</span><span data-l="en">Buy the French edition</span>', '<span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span>')
        t = t.replace('<span data-l="fr">Édition anglaise</span><span data-l="en">Buy the English edition</span>', '<span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span>')
    t = re.sub(r"<body([^>]*)>", lambda m: m.group(0) + NAV, t, count=1); stats["nav"] += 1
    if '<section id="recit">' in t:
        slug = f[:-5]
        t = re.sub(r"<!--CVEND-->.*?<!--/CVEND-->", "", t, flags=re.S)
        i = t.find('<section id="recit">'); end = t.find("</section>", i)
        box = end_book(slug) if section(t) == "vinyl" else end_guide(slug, section(t))
        if 0 < i < end:
            k = end - 6 if t[end-6:end] == "</div>" else end
            t = t[:k] + box + t[k:]; stats["end"] = stats.get("end", 0) + 1
        t = re.sub(r"<!--CVBOOK--><aside class=\"cvbk\".*?</aside>", "", t, flags=re.S)
        if '<nav class="mbar"' in t:
            t = t.replace('<nav class="mbar"', shop(slug) + '\n<nav class="mbar"', 1)
        else:
            t = t.replace("<footer", shop(slug) + "\n<footer", 1)
        stats["shop"] += 1
    elif f in EXTRA:
        slug = f[:-5]
        if '<nav class="mbar"' in t: t = t.replace('<nav class="mbar"', shop(slug) + '\n<nav class="mbar"', 1)
        elif "<footer" in t: t = t.replace("<footer", shop(slug) + "\n<footer", 1)
        else: t = t.replace("</body>", shop(slug) + "\n</body>", 1)
        stats["shop"] += 1
    if MBAR_OLD in t:
        t = t.replace(MBAR_OLD, MBAR_NEW, 1); stats["mbar"] += 1
    if t != o:
        open(f, "w", encoding="utf-8").write(t)
print(stats)

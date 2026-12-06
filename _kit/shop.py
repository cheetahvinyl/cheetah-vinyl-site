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
 '<a class="b" href="/ebook.html?utm_source=site&amp;utm_medium=nav&amp;utm_campaign=livre">📖 <span data-l="fr">Le livre · 9,90 €</span><span data-l="en">The book · €9.90</span></a>'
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
     '<span class="pr"><span data-l="fr">9,90 €</span><span data-l="en">€9.90</span></span>'
     '<div class="bt"><a class="buy" href="https://payhip.com/b/NVsY0" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
     '<a class="buy alt" href="https://payhip.com/b/5riD7" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a></div>'
     '<p class="rs"><span data-l="fr">🔒 Paiement sécurisé · PDF lisible sur téléphone · reçu par e-mail juste après l’achat</span><span data-l="en">🔒 Secure payment · PDF readable on your phone · arrives by email right after purchase</span></p>'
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
     '<span data-l="fr">L’histoire derrière 30 tubes soul, funk &amp; disco · Livre numérique (PDF), reçu par e-mail tout de suite · 9,90 €</span><span data-l="en">The story behind 30 soul, funk &amp; disco hits · Ebook (PDF), sent by email instantly · €9.90</span></span>'
     '<a href="https://payhip.com/b/NVsY0" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
     '<a class="alt" href="https://payhip.com/b/5riD7" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a>'
     "<script>document.currentScript.parentNode.querySelectorAll('[data-buy]').forEach(function(a){a.addEventListener('click',function(){var l=a.getAttribute('data-buy');"
     "try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:'clic-acheter-'+l+'-histoire-milieu',title:'Clic Acheter (milieu histoire)',event:true})}catch(e){}"
     f"try{{if(window.gtag)gtag('event','clic_acheter',{{langue:l,page:'{slug}',position:'milieu',transport_type:'beacon'}})}}catch(e){{}}}})}})</script>"
     '</aside><!--/CVMID-->')

EXTRA = {"news.html", "partenariats.html", "404.html"}  # pages hors histoires qui reçoivent aussi le bloc livre

GUIDES = {"africa100.html", "reggae100.html"}   # encart livre dès le 2e écran (en plus du bloc de fin)
EBQ = ('<!--CVEBQ--><div class="ebq"><style>.ebq{display:none;align-items:center;flex-wrap:wrap;gap:8px 10px;margin:14px 0 6px}'
 '.ebq b{font:800 26px Poppins,sans-serif;color:#e3a21a;margin-right:4px}.ebq a{display:inline-block;background:#e3a21a;color:#14301f;font:800 15px Poppins,sans-serif;text-decoration:none;border-radius:999px;padding:10px 16px}'
 '.ebq a.alt{background:transparent;color:#f3e6c8;border:2px solid #e3a21a;padding:8px 14px}@media(max-width:759px){.ebq{display:flex}}</style>'
 '<b><span data-l="fr">9,90 €</span><span data-l="en">€9.90</span></b>'
 '<a href="https://payhip.com/b/NVsY0" data-buy="fr"><span data-l="fr">Acheter (FR)</span><span data-l="en">Buy (FR)</span> 🇫🇷</a>'
 '<a class="alt" href="https://payhip.com/b/5riD7" data-buy="en"><span data-l="fr">Acheter (EN)</span><span data-l="en">Buy (EN)</span> 🇬🇧</a></div><!--/CVEBQ-->')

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
        i = t.find('<section id="recit">'); end = t.find("</section>", i); k = i
        for _ in range(2):  # après le 2e paragraphe du récit (avant la fin de lecture des pressés)
            k = t.find("</p>", k + 1)
        if 0 < k < end:
            k += 4; t = t[:k] + mid(slug) + t[k:]; stats["mid"] = stats.get("mid", 0) + 1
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

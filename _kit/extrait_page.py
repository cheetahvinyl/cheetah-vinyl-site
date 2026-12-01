# ATTENTION (1er déc. 2026) : extrait.html et ebook.html ont été modifiés à la main (bloc de fin, « Bien plus qu’un livre », FAQ). Ne pas relancer ce script sans reporter ces changements.
"""Génère extrait.html : lecture gratuite de l'extrait du livre (8 pages), puis l'offre.
Les liens courts /livre (FR) et /book (EN) arrivent ici. Relancer : python3 _kit/extrait_page.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "ebook.html")).read()
head = src[:src.find("<body")]
body_open = re.search(r"<body[^>]*>", src).group(0)
top = re.search(r'<div class="top">.*?</div></div>', src, re.S).group(0)
tail = src[src.find('<nav class="mbar"'):]
btn = re.search(r'<div class="ebbtns">.*?</div>', src, re.S).group(0)
T = "Extrait gratuit · Tu connais la chanson. Pas l’histoire. | cheetah vinyl"
DESC = "Lis gratuitement le début du livre cheetah vinyl : l’histoire complète de « Le Freak » de Chic, en français ou en anglais."
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
head = head.replace("https://cheetahvinyl.com/ebook.html", "https://cheetahvinyl.com/extrait.html")
for k in ("og:title", "twitter:title"):
    head = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{T}">', head)
for k in ("og:description", "twitter:description"):
    head = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{DESC}">', head)
def b(fr, en): return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'
N = 8
pages = "".join(
    f'<figure class="xp"><img data-l="fr" src="extrait-fr-{i:02d}.jpg" alt="Extrait, page {i}" width="1000" height="1417"{"" if i < 3 else " loading=\"lazy\""}>'
    f'<img data-l="en" src="extrait-en-{i:02d}.jpg" alt="Preview, page {i}" width="1000" height="1417"{"" if i < 3 else " loading=\"lazy\""}></figure>'
    for i in range(1, N + 1))
CSS = """<style>
.xhero{padding:26px 0 8px}.xhero .wrap{max-width:760px}
.xbig{font:900 clamp(54px,15vw,92px)/.95 Poppins,sans-serif;color:#e3a21a;margin:22px 0 18px;letter-spacing:-.01em;position:relative}
.xzero{position:absolute;right:0;top:6px;background:#c4502a;color:#f3e6c8;border:4px solid #f3e6c8;border-radius:50%;width:clamp(86px,22vw,120px);height:clamp(86px,22vw,120px);display:flex;align-items:center;justify-content:center;font:900 clamp(26px,7vw,36px) Poppins,sans-serif;transform:rotate(8deg)}
.xrow{display:flex;gap:18px;align-items:center;margin-bottom:20px}
.xcov{width:34%;max-width:200px;height:auto;border-radius:6px;box-shadow:0 10px 24px rgba(0,0,0,.35);transform:rotate(-3deg)}
.xcov[data-l=en]{display:none}html[lang=en] .xcov[data-l=fr]{display:none}html[lang=en] .xcov[data-l=en]{display:block}
.xlist{list-style:none;margin:0;padding:0;font:500 clamp(16px,4.3vw,20px)/1.35 Poppins,sans-serif}
.xlist li{padding:7px 0 7px 30px;position:relative}.xlist li:before{content:"✓";position:absolute;left:0;color:#e3a21a;font-weight:900}
.xgo{display:block;text-align:center;background:#e3a21a;color:#1a2a1e;font:900 clamp(19px,5.4vw,26px) Poppins,sans-serif;padding:20px 18px;border-radius:50px;text-decoration:none;border:4px solid #f3e6c8;box-shadow:0 10px 26px rgba(0,0,0,.3);animation:xp 1.6s ease-in-out infinite;margin-bottom:10px}
@keyframes xp{50%{transform:scale(1.03)}}
.xbar{position:sticky;top:0;z-index:20;background:#c4502a;color:#f3e6c8;font:800 15px Poppins,sans-serif;letter-spacing:.06em;display:flex;justify-content:space-between;padding:10px 18px}
.xread{max-width:760px;margin:0 auto;padding:18px 0 10px}
.xp{margin:0 0 18px}.xp img{width:100%;height:auto;display:block;border-radius:6px;box-shadow:0 10px 26px rgba(0,0,0,.22)}
.xp img[data-l=en]{display:none}html[lang=en] .xp img[data-l=fr]{display:none}html[lang=en] .xp img[data-l=en]{display:block}
.xend{max-width:760px;margin:10px auto 40px;background:#1e5a3c;color:#f3e6c8;border-radius:22px;padding:30px 24px;text-align:center}
.xend h2{font:800 clamp(26px,6vw,38px)/1.15 Poppins,sans-serif;margin:0 0 10px;color:#f3e6c8}
.xend p{font:500 17px/1.5 Poppins,sans-serif;margin:0 0 14px}
.xend .ebprice{font:800 30px Poppins,sans-serif;color:#e3a21a;margin:8px 0 14px}
.xend .ebbtns{justify-content:center}
.xmore{display:block;margin-top:16px;color:#f3e6c8;font:600 15px Poppins,sans-serif}
.xdl{text-align:center;font:600 14px Poppins,sans-serif;margin:0 0 26px}.xdl a{color:#1c4630}
</style>"""
html = f"""{head}{CSS}
</head>
{body_open}
<header class="hero st-hero kmhero eb xhero"><div class="wrap">{top}
<div class="xbig">{b("EXTRAIT<br>GRATUIT","FREE<br>PREVIEW")}<span class="xzero">0 €</span></div>
<div class="xrow"><img class="xcov" src="ebook-cover-fr.jpg" data-l="fr" alt="" width="700" height="991"><img class="xcov" src="ebook-cover-en.jpg" data-l="en" alt="" width="700" height="991">
<ul class="xlist"><li>{b("<b>1 histoire complète</b> : <b>Le Freak</b>","<b>1 full story</b>: <b>Le Freak</b>")}</li><li>{b("<b>8 pages</b> à lire ici","<b>8 pages</b> to read right here")}</li><li>{b("<b>Sans inscription</b>, sans paiement","<b>No sign-up</b>, no payment")}</li></ul></div>
<a class="xgo" href="#lire">{b("📖 LIRE L’EXTRAIT GRATUIT","📖 READ THE FREE PREVIEW")}</a>
</div></header>
<div class="xbar" id="xbar">{b("📖 EXTRAIT GRATUIT","📖 FREE PREVIEW")}<span id="xpg">1 / {N}</span></div>
<main class="wrap km">
<div class="xread" id="lire">{pages}</div>
<p class="xdl"><span data-l="fr"><a href="extrait-livre-fr.pdf" download>Télécharger l’extrait en PDF</a></span><span data-l="en"><a href="extrait-livre-en.pdf" download>Download the preview as a PDF</a></span></p>
<section class="xend" id="xend">
<h2>{b("Tu veux lire les 29 autres histoires ?","Want to read the other 29 stories?")}</h2>
<p>{b("Le livre complet : 30 tubes, 108 pages, le blind test avec ses réponses et la playlist Spotify.","The full book: 30 hits, 106 pages, the music quiz with answers and the Spotify playlist.")}</p>
<div class="ebprice">{b("9,90 €","€9.90")}</div>
{btn}
<a class="xmore" href="ebook.html">{b("Tout savoir sur le livre →","Everything about the book →")}</a>
</section>
</main>
<script>(function(){{var q=new URLSearchParams(location.search).get('lang');if(q==='en'||q==='fr'){{try{{localStorage.setItem('cv-lang',q)}}catch(e){{}}}}
var pg=document.getElementById('xpg'),fs=document.querySelectorAll('.xp');if('IntersectionObserver'in window){{var po=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting)pg.textContent=(Array.prototype.indexOf.call(fs,x.target)+1)+' / '+fs.length}})}},{{rootMargin:'-45% 0px -45% 0px'}});fs.forEach(function(f){{po.observe(f)}})}}
var e=document.getElementById('xend');if(e&&'IntersectionObserver'in window){{var o=new IntersectionObserver(function(x){{if(x[0].isIntersecting){{if(window.gtag)gtag('event','fin_extrait',{{transport_type:'beacon'}});o.disconnect()}}}});o.observe(e)}}
document.addEventListener('click',function(ev){{var a=ev.target.closest('[data-buy]');if(a&&window.gtag)gtag('event','clic_acheter',{{langue:a.getAttribute('data-buy'),page:'extrait',transport_type:'beacon'}})}});}})();</script>
{tail.replace("<script>document.addEventListener('click',function(e){var a=e.target.closest('[data-buy]');if(a&&window.gtag)gtag('event','clic_acheter',{langue:a.getAttribute('data-buy'),transport_type:'beacon'})});</script>","")}"""
open(os.path.join(ROOT, "extrait.html"), "w").write(html)
print("extrait.html", len(html))

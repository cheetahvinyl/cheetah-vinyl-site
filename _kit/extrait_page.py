"""Génère extrait.html : lecture gratuite de l'extrait du livre (14 pages), puis l'offre.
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
DESC = "Lis gratuitement le début du livre cheetah vinyl : 3 histoires de tubes disco et funk (Daddy Cool, Le Freak, Juicy Fruit), en français ou en anglais."
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
head = head.replace("https://cheetahvinyl.com/ebook.html", "https://cheetahvinyl.com/extrait.html")
for k in ("og:title", "twitter:title"):
    head = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{T}">', head)
for k in ("og:description", "twitter:description"):
    head = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{DESC}">', head)
def b(fr, en): return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'
N = 14
pages = "".join(
    f'<figure class="xp"><img data-l="fr" src="extrait-fr-{i:02d}.jpg" alt="Extrait, page {i}" width="1000" height="1417"{"" if i < 3 else " loading=\"lazy\""}>'
    f'<img data-l="en" src="extrait-en-{i:02d}.jpg" alt="Preview, page {i}" width="1000" height="1417"{"" if i < 3 else " loading=\"lazy\""}></figure>'
    for i in range(1, N + 1))
CSS = """<style>
.xhero{padding:26px 0 8px}.xhero .wrap{max-width:760px}
.xk{display:inline-block;background:#c4502a;color:#f3e6c8;font:800 13px Poppins,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:7px 14px;border-radius:30px;margin:18px 0 12px}
.xhero h1{font:800 clamp(30px,7vw,48px)/1.08 Poppins,sans-serif;margin:0 0 12px}
.xhero h1 em{font-style:normal;background:#e3a21a;color:#1a2a1e;padding:0 .2em;border-radius:8px}
.xhero p{font:500 17px/1.5 Poppins,sans-serif;margin:0 0 6px;opacity:.95}
.xmeta{font:600 14px Poppins,sans-serif;opacity:.8;margin-top:10px}
.xgo{display:inline-block;margin-top:16px;background:#e3a21a;color:#1a2a1e;font:800 17px Poppins,sans-serif;padding:14px 24px;border-radius:40px;text-decoration:none}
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
<span class="xk">{b("Extrait gratuit","Free preview")}</span>
<h1>{b("Lis gratuitement le début du livre <em>avant de te décider.</em>","Read the beginning of the book for free, <em>before you decide.</em>")}</h1>
<p>{b("3 histoires complètes : <strong>Daddy Cool</strong>, <strong>Le Freak</strong> et <strong>Juicy Fruit</strong>, avec le sommaire et un aperçu du blind test.","3 full stories: <strong>Daddy Cool</strong>, <strong>Le Freak</strong> and <strong>Juicy Fruit</strong>, plus the contents and a peek at the music quiz.")}</p>
<div class="xmeta">{b("14 pages · sans inscription · fais défiler pour lire","14 pages · no sign-up · scroll to read")}</div>
<a class="xgo" href="#lire">{b("Commencer la lecture ↓","Start reading ↓")}</a>
</div></header>
<main class="wrap km">
<div class="xread" id="lire">{pages}</div>
<p class="xdl"><span data-l="fr"><a href="extrait-livre-fr.pdf" download>Télécharger l’extrait en PDF</a></span><span data-l="en"><a href="extrait-livre-en.pdf" download>Download the preview as a PDF</a></span></p>
<section class="xend" id="xend">
<h2>{b("Tu veux lire les 27 autres histoires ?","Want to read the other 27 stories?")}</h2>
<p>{b("Le livre complet : 30 tubes, 108 pages, le blind test avec ses réponses et la playlist Spotify.","The full book: 30 hits, 106 pages, the music quiz with answers and the Spotify playlist.")}</p>
<div class="ebprice">{b("9,90 €","€9.90")}</div>
{btn}
<a class="xmore" href="ebook.html">{b("Tout savoir sur le livre →","Everything about the book →")}</a>
</section>
</main>
<script>(function(){{var q=new URLSearchParams(location.search).get('lang');if(q==='en'||q==='fr'){{try{{localStorage.setItem('cv-lang',q)}}catch(e){{}}}}
var e=document.getElementById('xend');if(e&&'IntersectionObserver'in window){{var o=new IntersectionObserver(function(x){{if(x[0].isIntersecting){{if(window.gtag)gtag('event','fin_extrait',{{transport_type:'beacon'}});o.disconnect()}}}});o.observe(e)}}
document.addEventListener('click',function(ev){{var a=ev.target.closest('[data-buy]');if(a&&window.gtag)gtag('event','clic_acheter',{{langue:a.getAttribute('data-buy'),page:'extrait',transport_type:'beacon'}})}});}})();</script>
{tail.replace("<script>document.addEventListener('click',function(e){var a=e.target.closest('[data-buy]');if(a&&window.gtag)gtag('event','clic_acheter',{langue:a.getAttribute('data-buy'),transport_type:'beacon'})});</script>","")}"""
open(os.path.join(ROOT, "extrait.html"), "w").write(html)
print("extrait.html", len(html))

"""Génère reggae100.html : le guide gratuit « 100 albums reggae à connaître » (29 pages).
Part de extrait.html. Liens courts /reggae100 (FR) et /reggae100-en (EN). Relancer : python3 _kit/reggae100_page.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, "extrait.html"), encoding="utf-8").read()
def b(fr, en): return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'
T = "Le guide gratuit : 100 albums reggae à connaître | cheetah vinyl"
DESC = "Des Wailers à Damian Marley : 100 albums reggae de 1965 à 2005, avec un fait pour chacun. Le guide gratuit Cheetah Vinyl Reggae."
s = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", s, count=1, flags=re.S)
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s)
for k in ("og:title", "twitter:title"):
    s = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{T}">', s)
for k in ("og:description", "twitter:description"):
    s = re.sub(rf'<meta (property|name)="{k}" content="[^"]*">', lambda m: f'<meta {m.group(1)}="{k}" content="{DESC}">', s)
s = s.replace("https://cheetahvinyl.com/extrait.html", "https://cheetahvinyl.com/reggae100.html")
s = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="https://cheetahvinyl.com/reggae100-fr-01.jpg">', s)
s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, count=1, flags=re.S)
N = 29
def one(pattern, new, flags=re.S):
    global s
    assert re.search(pattern, s, flags), pattern
    s = re.sub(pattern, lambda m: new, s, count=1, flags=flags)
one(r'<div class="xbig">.*?</div>', '<style>.xbig.xg{font-size:clamp(40px,10.5vw,66px);line-height:1.02;padding-right:clamp(92px,24vw,128px)}.xkick{display:block;font:800 clamp(17px,4.6vw,22px) Poppins,sans-serif;letter-spacing:.12em;color:#f3e6c8;margin-bottom:10px}.xsub{font:500 clamp(18px,4.8vw,22px)/1.4 Poppins,sans-serif;color:#f3e6c8;margin:-4px 0 22px;max-width:620px}</style>'
    '<h1 class="xbig xg"><span class="xkick">' + b("LE GUIDE GRATUIT", "THE FREE GUIDE") + '</span>' + b("100 albums reggae à connaître", "100 reggae albums you should know") + '<span class="xzero">0 €</span></h1>'
    '<p class="xsub">' + b("Des Wailers à Damian Marley&nbsp;: 40 ans de reggae, du ska au dancehall, avec un fait pour chaque album.", "From the Wailers to Damian Marley: 40 years of reggae, from ska to dancehall, with a fact for every album.") + '</p>')
one(r'<div class="xrow">.*?</ul></div>',
    '<div class="xrow"><img class="xcov" src="reggae100-fr-01.jpg" data-l="fr" alt="" width="1000" height="1476"><img class="xcov" src="reggae100-en-01.jpg" data-l="en" alt="" width="1000" height="1476">'
    '<ul class="xlist"><li>' + b("<b>100 albums</b>, du ska au dancehall", "<b>100 albums</b>, from ska to dancehall") + '</li><li>' + b("<b>Sans inscription</b>, sans paiement", "<b>No sign-up</b>, no payment") + '</li></ul></div>')
one(r'<a class="xgo" href="#lire">.*?</a>', '<a class="xgo" href="#lire">' + b("🎧 LIRE LE GUIDE GRATUIT", "🎧 READ THE FREE GUIDE") + '</a>')
one(r'<div class="xbar" id="xbar">.*?</div>', '<div class="xbar" id="xbar">' + b("🎧 GUIDE GRATUIT", "🎧 FREE GUIDE") + f'<span id="xpg">1 / {N}</span></div>')
pages = "".join(
    f'<figure class="xp"><img data-l="fr" src="reggae100-fr-{i:02d}.jpg" alt="Guide, page {i}" width="1000" height="1476"{"" if i < 3 else " loading=\"lazy\""}>'
    f'<img data-l="en" src="reggae100-en-{i:02d}.jpg" alt="Guide, page {i}" width="1000" height="1476"{"" if i < 3 else " loading=\"lazy\""}></figure>'
    for i in range(1, N + 1))
DLTOP = ('<style>#lire{scroll-margin-top:58px}.xdlb{display:none;flex-wrap:wrap;text-align:center;align-items:center;justify-content:center;gap:4px 10px;margin:0 0 20px;padding:16px 18px;border-radius:50px;background:#e3a21a;color:#1a2a1e;font:800 clamp(16px,4.6vw,20px) Poppins,sans-serif;text-decoration:none;border:3px solid #f3e6c8;box-shadow:0 8px 20px rgba(0,0,0,.18)}html:not([lang=en]) .xdlb[data-l=fr],html[lang=en] .xdlb[data-l=en]{display:flex}.xdlb small{font-weight:500;opacity:.85}</style>'
    + '<a class="xdlb" data-l="fr" href="100-albums-reggae-fr.pdf" download>⬇️ Télécharger le guide <small>(PDF gratuit)</small></a>'
    + '<a class="xdlb" data-l="en" href="100-reggae-albums-en.pdf" download>⬇️ Download the guide <small>(free PDF)</small></a>')
one(r'<div class="xread" id="lire">.*?</div>\n', '<div class="xread" id="lire">' + DLTOP + pages + '</div>\n')
one(r'<p class="xdl">.*?</p>', '<p class="xdl">' + b('<a href="100-albums-reggae-fr.pdf" download>Télécharger le guide en PDF</a>', '<a href="100-reggae-albums-en.pdf" download>Download the guide as a PDF</a>') + '</p>')
one(r'<section class="xend" id="xend">\s*<h2>.*?</h2>\s*<p>.*?</p>',
    '<section class="xend" id="xend">\n<style>.xecov{display:block;width:min(240px,60%);height:auto;margin:0 auto 22px;border:8px solid #f3e6c8;border-radius:6px;box-shadow:0 12px 26px rgba(0,0,0,.35);transform:rotate(-3deg)}.xecov[data-l=en]{display:none}html[lang=en] .xecov[data-l=fr]{display:none}html[lang=en] .xecov[data-l=en]{display:block}.xend .xsee{display:inline-block;margin-top:14px;color:#e3a21a;font:800 17px Poppins,sans-serif}</style>'
    + '<a href="ebook.html" data-sales="1"><img class="xecov" src="ebook-cover-fr.jpg" data-l="fr" alt="Couverture du livre Tu connais la chanson. Pas l’histoire." width="700" height="992" loading="lazy"><img class="xecov" src="ebook-cover-en.jpg" data-l="en" alt="Cover of the book You Know the Song. Not the Story." width="700" height="992" loading="lazy"></a>'
    + '<h2>' + b("Envie d’autres histoires ?", "Want more stories?") + '</h2>\n<p>'
    + b("Pour la soul et le funk, découvrez les histoires de 30 chansons mythiques dans notre livre.", "For soul and funk, discover the stories of 30 legendary songs in our book.") + '</p>')
one(r'<a class="xmore" href="ebook.html">.*?</a>', '<a class="xsee" href="ebook.html">' + b("Découvrir le livre →", "Discover the book →") + '</a><br><a class="xmore" href="extrait.html">' + b("Lire un extrait gratuit du livre", "Read a free preview of the book") + '</a>')
s = s.replace("gtag('event','fin_extrait'", "gtag('event','fin_guide_reggae100'").replace("page:'extrait'", "page:'reggae100'")
open(os.path.join(ROOT, "reggae100.html"), "w", encoding="utf-8").write(s)
for d, lang, t in (("reggae100", "fr", "Le guide gratuit : 100 albums reggae à connaître"), ("reggae100-en", "en", "The free guide: 100 reggae albums you should know")):
    os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    u = f"/reggae100.html?lang={lang}"
    open(os.path.join(ROOT, d, "index.html"), "w", encoding="utf-8").write(
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t}</title>\n'
        f'<meta name="robots" content="noindex"><link rel="canonical" href="https://cheetahvinyl.com/reggae100.html">\n'
        f'<meta http-equiv="refresh" content="0; url={u}">\n'
        f"<script>var q=location.search.slice(1);location.replace('{u}'+(q?'&'+q:'')+location.hash)</script></head>\n"
        f'<body><a href="{u}">cheetahvinyl.com/reggae100.html</a></body></html>\n')
print("reggae100.html", len(s))

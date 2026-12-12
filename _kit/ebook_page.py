# ATTENTION (1er déc. 2026) : extrait.html et ebook.html ont été modifiés à la main (bloc de fin, « Bien plus qu’un livre », FAQ). Ne pas relancer ce script sans reporter ces changements.
"""Génère ebook.html (page de vente du livre) à partir du gabarit partenariats.html.
Modifier BUY_FR / BUY_EN / PRICE puis relancer : python3 _kit/ebook_page.py"""
import json, html, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUY_FR = os.environ.get("BUY_FR", "https://cheetah-vinyl.systeme.io/livre-commande")   # lien Payhip/Gumroad/Stan… édition française
BUY_EN = os.environ.get("BUY_EN", "https://cheetah-vinyl.systeme.io/book-eur-order")   # lien édition anglaise
PRICE = os.environ.get("PRICE", "9,99 €")
PRICE_EN = os.environ.get("PRICE_EN", "€9.99")
PLAYLIST = "https://open.spotify.com/playlist/32g8jIKeafruWyQE1fE4VB"

tpl = open(os.path.join(ROOT, "partenariats.html")).read()
head = tpl[:tpl.find("<body")]
tail = tpl[tpl.find('<nav class="mbar"'):]
T = "Tu connais la chanson. Pas l’histoire. | Le livre cheetah vinyl"
DESC = "Le livre cheetah vinyl : 30 tubes disco, funk et soul de 1976 à 1989, leurs histoires cachées, 30 photos et illustrations, et un blind test avec sa playlist Spotify."
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
head = head.replace("https://cheetahvinyl.com/partenariats.html", "https://cheetahvinyl.com/ebook.html")
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{T}">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', head)
head = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="https://cheetahvinyl.com/ebook-cover-fr.jpg">', head)
head = re.sub(r'<meta name="twitter:image" content="[^"]*">', '<meta name="twitter:image" content="https://cheetahvinyl.com/ebook-cover-fr.jpg">', head)
head = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{T}">', head)
head = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{DESC}">', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
ld = {"@context": "https://schema.org", "@type": "Book", "name": "Tu connais la chanson. Pas l’histoire.",
      "alternateName": "You know the song. Not the story.", "bookFormat": "https://schema.org/EBook",
      "numberOfPages": 108, "inLanguage": ["fr", "en"], "author": {"@type": "Organization", "name": "cheetah vinyl"},
      "image": "https://cheetahvinyl.com/ebook-cover-fr.jpg", "url": "https://cheetahvinyl.com/ebook.html",
      "description": DESC}
head = head.replace("</head>", "")

D = json.load(open("/home/claude/ebook/book.json")); D.sort(key=lambda d: int(d["year"]))
DE = {d["slug"]: d for d in json.load(open("/home/claude/ebook/book_en.json"))}
E = html.escape
def b(fr, en): return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'

toc = "".join(f'<li><span class="y">{d["year"]}</span><b>{E(d["song"])}</b><i>{E(d["artist"])}</i></li>' for d in D)

CSS = """<style>
.eb{--g:#1e5a3c;--gd:#163f2b;--o:#e3a21a;--c:#f3e6c8;--r:#c4502a}
.ebwhy{margin:18px 0 22px;padding:16px 18px;border-left:5px solid #e3a21a;background:rgba(243,230,200,.08);border-radius:0 14px 14px 0;font-size:.98rem;line-height:1.55}.ebwhy strong{color:#e3a21a;display:block;margin-bottom:4px}
.ebhero{background:#1e5a3c url(ebook-cover-fr.jpg) center/0 no-repeat}
.ebgrid{display:grid;grid-template-columns:minmax(240px,380px) 1fr;gap:48px;align-items:center}
.ebcov{position:relative}
.ebcov img{width:100%;border-radius:10px;box-shadow:0 24px 50px rgba(0,0,0,.45);transform:rotate(-2deg);display:block}
.ebcov img.en{display:none}
html[lang=en] .ebcov img.fr{display:none} html[lang=en] .ebcov img.en{display:block}
.ebbadge{position:absolute;right:-14px;top:-14px;background:var(--rust,#c4502a);color:#fff;font:800 13px/1.15 Poppins,sans-serif;border-radius:50%;width:92px;height:92px;display:flex;align-items:center;justify-content:center;text-align:center;transform:rotate(8deg);border:3px solid #f3e6c8;text-transform:uppercase}
.ebprice{font:800 40px Poppins,sans-serif;color:#e3a21a;margin:.2em 0 .1em}
.ebprice small{font:500 15px Poppins,sans-serif;color:#f3e6c8;opacity:.85;margin-left:8px}
.ebbtns{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0 10px}
.ebbtn{display:inline-flex;align-items:center;gap:10px;background:#e3a21a;color:#14301f!important;font:800 17px Poppins,sans-serif;padding:15px 26px;border-radius:999px;text-decoration:none!important;box-shadow:0 6px 0 #a8730c}
.ebbtn.soon{background:#f3e6c8;box-shadow:none;cursor:default;opacity:.9}
.ebbtn.alt{background:#f3e6c8;box-shadow:0 6px 0 #b9a77e}
.ebbtn:hover{transform:translateY(2px);box-shadow:0 4px 0 #a8730c}
.ebsafe{font:500 13px Poppins,sans-serif;opacity:.8}
.ebchips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0;list-style:none}
.ebchips li{background:rgba(243,230,200,.14);border:1px solid rgba(243,230,200,.35);border-radius:999px;padding:6px 13px;font:600 13px Poppins,sans-serif}
.ebsec{margin:56px 0}
.ebsec h2{font-family:Poppins,sans-serif;font-weight:800}
.ebteas{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin-top:18px}
.ebteas div{background:#fffaf0;border:2px solid #efe3c4;border-radius:18px;padding:20px}
.ebteas b{display:block;font:800 13px Poppins,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#c4502a;margin-bottom:6px}
.ebteas p{margin:0;font-size:17px}
.ebfree{display:block;text-align:center;margin:16px 0 10px;background:#c4502a;color:#f3e6c8;font:900 20px Poppins,sans-serif;padding:16px 18px;border-radius:44px;text-decoration:none;border:4px solid #f3e6c8;box-shadow:0 8px 22px rgba(0,0,0,.28)}.ebfree small{display:block;font:600 13px Poppins,sans-serif;opacity:.9;margin-top:2px}
.ebpages{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:8px 4px 22px;margin-top:18px;-webkit-overflow-scrolling:touch}
.ebpages figure{flex:0 0 min(560px,86vw);margin:0;scroll-snap-align:center;cursor:zoom-in}
.ebpages img[data-l=en]{display:none!important}html[lang=en] .ebpages img[data-l=fr]{display:none!important}html[lang=en] .ebpages img[data-l=en]{display:block!important}
.ebpages figcaption{font:600 14px Poppins,sans-serif;color:#1c4630;margin-top:10px;text-align:center}
.ebnav{display:flex;gap:10px;justify-content:center;margin-top:4px}
.ebnav button{border:2px solid #1c4630;background:#fffaf0;color:#1c4630;border-radius:999px;width:48px;height:48px;font:800 20px Poppins,sans-serif;cursor:pointer}
.eblb{position:fixed;inset:0;background:rgba(10,24,16,.94);z-index:10000;display:none;overflow:auto;-webkit-overflow-scrolling:touch;touch-action:pinch-zoom pan-x pan-y}
.eblb.on{display:block}
.eblb img{display:block;width:min(1100px,96vw);height:auto;margin:64px auto 40px;border-radius:6px}
.eblb button{position:fixed;top:14px;right:14px;background:#e3a21a;color:#14301f;border:0;border-radius:999px;font:800 16px Poppins,sans-serif;padding:12px 18px;cursor:pointer;z-index:2}
.ebpages img{width:100%;border-radius:8px;box-shadow:0 10px 26px rgba(0,0,0,.22);display:block}
.ebtoc{columns:2;column-gap:36px;list-style:none;padding:0;margin:18px 0 0}
.ebtoc li{break-inside:avoid;display:grid;grid-template-columns:46px 1fr;padding:7px 0;border-bottom:1px dotted #cdbf9c;font-family:Poppins,sans-serif;font-size:15px}
.ebtoc .y{color:#c4502a;font-weight:700;grid-row:span 2}
.ebtoc b{color:#1c4630} .ebtoc i{font-style:normal;color:#6b6b5b;font-size:13px}
.ebquiz{background:#1e5a3c;color:#f3e6c8;border-radius:24px;padding:30px 34px;display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center}
.ebquiz h2{color:#e3a21a;margin:0 0 .3em}
.ebquiz a{color:#e3a21a}
.ebfaq details{background:#fffaf0;border:2px solid #efe3c4;border-radius:14px;padding:14px 18px;margin:10px 0}
.ebfaq summary{font:700 16px Poppins,sans-serif;cursor:pointer;color:#1c4630}
.ebfaq p{margin:.6em 0 0}
.ebfinal{text-align:center;background:#f3e6c8;border:2px solid #e3a21a;border-radius:24px;padding:34px 24px}
.ebfinal h2{margin-top:0}
@media(max-width:760px){.ebgrid{grid-template-columns:1fr;gap:28px}.ebcov{max-width:300px;margin:0 auto}.ebtoc{columns:1}.ebquiz{grid-template-columns:1fr}.ebprice{font-size:34px}}
</style>"""

SOON = BUY_FR.startswith("#")
if SOON:
    BTN = (f'<div class="ebbtns"><span class="ebbtn soon">{b("Bientôt disponible","Coming soon")} 🐆</span></div>')
else:
  BTN = (f'<div class="ebbtns"><a class="ebbtn" href="{BUY_FR}" data-buy="fr">{b("Acheter le livre","Buy the French edition")} 🇫🇷</a>'
         + (f'<span class="ebbtn alt soon">{b("Édition anglaise : bientôt","English edition: coming soon")} 🇬🇧</span></div>' if BUY_EN.startswith("#") else f'<a class="ebbtn alt" href="{BUY_EN}" data-buy="en">{b("Édition anglaise","Buy the English edition")} 🇬🇧</a></div>'))

body = f"""<body>
<header class="hero st-hero kmhero eb"><div class="wrap"><div class="top"><a class="back" href="/">← cheetah vinyl</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>
<div class="ebgrid">
<div class="ebcov"><img class="fr" src="ebook-cover-fr.jpg" alt="Couverture du livre Tu connais la chanson. Pas l’histoire." width="700" height="991"><img class="en" src="ebook-cover-en.jpg" alt="Cover of the book You know the song. Not the story." width="700" height="991"><div class="ebbadge">{b("Le livre","The book")}</div></div>
<div>
<div class="kicker">{b("Le livre cheetah vinyl","The cheetah vinyl book")}</div>
<h1>{b("Tu connais la chanson. <em>Pas l’histoire.</em>","You know the song. <em>Not the story.</em>")}</h1>
<p class="read">{b("<strong>Tu te souviens de ces soirées ?</strong><br>Les copains, les fêtes, les premiers slows, les pistes de danse et ces chansons qu’on connaissait par cœur…<br>Aujourd’hui, tu peux retrouver leurs histoires et replonger dans cette époque.","<strong>Remember those nights?</strong><br>Friends, parties, first slow dances, dance floors and those songs we knew by heart…<br>Today, you can rediscover their stories and dive back into that era.")}</p>
<div class="ebwhy">{b("<strong>Ces 30 chansons ne sont pas choisies au hasard.</strong>Ce sont des tubes qui t’ont fait réagir sur notre compte TikTok. Tu les as aimés, tu as partagé tes souvenirs. Nous avons voulu leur rendre hommage.","<strong>These 30 songs weren’t picked at random.</strong>They are hits that got you talking on our TikTok account. You loved them, you shared your memories. We wanted to pay tribute to them.")}</div>
<a class="ebfree" href="extrait.html">{b("📖 LIRE L’EXTRAIT GRATUIT","📖 READ THE FREE PREVIEW")}<small>{b("1 histoire complète · 0 €","1 full story · €0")}</small></a>
<div class="ebprice">{b(PRICE,PRICE_EN)}<small>{b("Reçu par e-mail tout de suite","Sent by email instantly")}</small></div>
{BTN}
<div class="ebsafe">{b("Bientôt en vente · le livre arrivera par e-mail juste après l’achat","On sale soon · the book will arrive by email right after purchase") if SOON else b("Paiement sécurisé · le livre arrive par e-mail juste après l’achat","Secure payment · the book arrives by email right after purchase")}</div>
<ul class="ebchips"><li>{b("108 pages","108 pages")}</li><li>{b("30 histoires vérifiées","30 fact-checked stories")}</li><li>{b("30 photos et illustrations","30 photos & illustrations")}</li><li>{b("Blind test + playlist Spotify","Music quiz + Spotify playlist")}</li><li>{b("Français ou anglais","French or English")}</li></ul>
</div></div></div></header>
<main class="wrap km">

<section class="ebsec">
<h2>{b("Ce que tu vas découvrir","What you’ll discover")}</h2>
<div class="ebteas">
<div><b>Le Freak · Chic</b><p>{b("Refoulés à l’entrée du Studio 54 un soir de Nouvel An, ils rentrent furieux… et écrivent leur plus gros tube.","Turned away at Studio 54 on New Year’s Eve, they went home furious… and wrote their biggest hit.")}</p></div>
<div><b>Juicy Fruit · Mtume</b><p>{b("Un beat bouclé seul, vers 2 heures du matin, sur une boîte à rythmes. Huit semaines n°1 R&B.","A beat finished alone around 2 a.m. on a drum machine. Eight weeks at No. 1 R&B.")}</p></div>
<div><b>September · Earth, Wind & Fire</b><p>{b("Le mot le plus célèbre du disco ne veut rien dire. La parolière voulait le changer.","The most famous word in disco means nothing. The lyricist wanted to change it.")}</p></div>
<div><b>Daddy Cool · Boney M.</b><p>{b("Un flop au départ, un passage télé, et une intro jouée… avec un crayon sur les dents.","A flop at first, one TV spot, and an intro played… with a pencil against the teeth.")}</p></div>
</div>
</section>

<section class="ebsec">
<h2>{b("Feuillette quelques pages","Flip through a few pages")}</h2>
<div class="ebpages" id="ebpages"><figure data-k="1"><img data-l="fr" src="ebook-page-1.jpg" alt="Le chapitre « Daddy Cool »" loading="lazy" width="1100" height="1558"><img data-l="en" src="ebook-page-en-1.jpg" alt="The “Daddy Cool” chapter" loading="lazy" width="1100" height="1558"><figcaption>{b("Le chapitre « Daddy Cool »","The “Daddy Cool” chapter")}</figcaption></figure><figure data-k="2"><img data-l="fr" src="ebook-page-2.jpg" alt="Le chapitre « Juicy Fruit »" loading="lazy" width="1100" height="1558"><img data-l="en" src="ebook-page-en-2.jpg" alt="The “Juicy Fruit” chapter" loading="lazy" width="1100" height="1558"><figcaption>{b("Le chapitre « Juicy Fruit »","The “Juicy Fruit” chapter")}</figcaption></figure><figure data-k="3"><img data-l="fr" src="ebook-page-3.jpg" alt="Le sommaire" loading="lazy" width="1100" height="1558"><img data-l="en" src="ebook-page-en-3.jpg" alt="The contents" loading="lazy" width="1100" height="1558"><figcaption>{b("Le sommaire","The contents")}</figcaption></figure><figure data-k="4"><img data-l="fr" src="ebook-page-4.jpg" alt="Le blind test" loading="lazy" width="1100" height="1558"><img data-l="en" src="ebook-page-en-4.jpg" alt="The music quiz" loading="lazy" width="1100" height="1558"><figcaption>{b("Le blind test","The music quiz")}</figcaption></figure></div>
<div class="ebnav"><button type="button" id="ebprev" aria-label="Page précédente">←</button><button type="button" id="ebnext" aria-label="Page suivante">→</button></div>
<div class="eblb" id="eblb" role="dialog" aria-modal="true"><button type="button" id="eblbx">{b("Fermer ✕","Close ✕")}</button><img id="eblbimg" alt=""></div>
<p class="knote">{b("Fais glisser pour feuilleter, et touche une page pour la lire en grand.","Swipe to flip through, and tap a page to read it full size.")}</p>
</section>

<section class="ebsec">
<h2>{b("Les 30 tubes du livre","The 30 hits in the book")}</h2>
<ol class="ebtoc">{toc}</ol>
</section>

<section class="ebsec ebquiz">
<div><h2>{b("Le blind test du Cheetah Club","The Cheetah Club music quiz")}</h2>
<p>{b("30 questions pour ta prochaine soirée, avec les réponses. La playlist Spotify du jeu est prête : les 30 titres dans l’ordre du livre, en un clic depuis le livre.","30 questions for your next party, with the answers. The quiz’s Spotify playlist is ready: all 30 tracks in book order, one tap away from the book.")}</p></div>
<div style="font-size:64px">🎧</div>
</section>

<section class="ebsec ebfaq">
<h2>{b("Questions fréquentes","FAQ")}</h2>
<details><summary>{b("Comment je reçois le livre ?","How do I get the book?")}</summary><p>{b("Juste après le paiement, tu reçois un lien de téléchargement par e-mail. Il se lit sur téléphone, tablette ou ordinateur.","Right after payment you receive a download link by email. You can read it on your phone, tablet or computer.")}</p></details>
<details><summary>{b("Je peux le lire sur mon téléphone ?","Can I read it on my phone?")}</summary><p>{b("Oui : téléphone, tablette ou ordinateur. Le format est pensé pour l’écran, et tu peux aussi l’imprimer.","Yes: phone, tablet or computer. It’s designed for screens, and you can print it too.")}</p></details>
<details><summary>{b("Il existe en anglais ?","Is it available in English?")}</summary><p>{b("Oui, il y a deux éditions : française et anglaise. Le contenu est le même.","Yes, there are two editions: French and English, with the same content.")}</p></details>
<details><summary>{b("C’est une bonne idée de cadeau ?","Does it make a good gift?")}</summary><p>{b("Pour quelqu’un qui a dansé sur ces disques, oui. Et le blind test fait une animation toute prête pour un anniversaire.","For anyone who danced to these records, yes. And the music quiz is a ready-made game for a birthday party.")}</p></details>
<details><summary>{b("D’où viennent les histoires ?","Where do the stories come from?")}</summary><p>{b("Chaque histoire est vérifiée, et les sources sont listées à la fin du livre. Les photos sont libres de droits (Wikimedia Commons) et créditées.","Every story is fact-checked, and the sources are listed at the end of the book. The photos are freely licensed (Wikimedia Commons) and credited.")}</p></details>
</section>

<section class="ebsec ebfinal">
<h2>{b("Mets le disque. Monte le son.","Put the record on. Turn it up.")}</h2>
<p>{b("Et découvre ce qu’on ne t’a jamais dit.","And discover what nobody ever told you.")}</p>
{BTN}
</section>
</main>
"""
JSX = """<script>(function(){var p=document.getElementById('ebpages'),lb=document.getElementById('eblb'),li=document.getElementById('eblbimg');if(!p)return;
function step(d){var f=p.querySelector('figure');p.scrollBy({left:d*(f.offsetWidth+22),behavior:'smooth'})}
document.getElementById('ebprev').onclick=function(){step(-1)};document.getElementById('ebnext').onclick=function(){step(1)};
p.addEventListener('click',function(e){var im=e.target.closest('img');if(!im)return;li.src=im.currentSrc||im.src;li.alt=im.alt;lb.classList.add('on');lb.scrollTop=0;document.body.style.overflow='hidden'});
function close(){lb.classList.remove('on');document.body.style.overflow=''}
document.getElementById('eblbx').onclick=close;lb.addEventListener('click',function(e){if(e.target===lb)close()});document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});})();</script>"""
LD = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
BUYJS = """<script>document.addEventListener('click',function(e){var a=e.target.closest('[data-buy]');if(a&&window.gtag)gtag('event','clic_acheter',{langue:a.getAttribute('data-buy'),transport_type:'beacon'})});</script>"""
out = head + CSS + LD + "</head>\n" + body + JSX + BUYJS + tail
out = out.replace('<script async src="https://talk.hyvor.com/embed/embed.js" type="module"></script>', "")
out = re.sub(r'<script id="ht-init">.*?</script>', "", out, flags=re.S)
open(os.path.join(ROOT, "ebook.html"), "w").write(out)
print("ok", len(out))

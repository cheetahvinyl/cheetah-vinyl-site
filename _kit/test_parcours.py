#!/usr/bin/env python3
"""Test des parcours cheetahvinyl.com : 100 visiteurs simulés sur une copie LOCALE du site
(aucune visite sur le vrai site, donc aucune pollution des statistiques).

1. Carte du site : liens internes, liens cassés, pages sans boutons d'achat, sans barre des rayons.
2. Contrôle navigateur (Playwright) sur un échantillon de pages, mobile et ordinateur, FR et EN :
   barre des rayons visible, bouton d'achat visible dans la bonne langue, bouton Livre mobile, débordement.
3. Simulation : N visiteurs (profils variés, portes d'entrée variées) qui naviguent au hasard selon
   leurs goûts. On mesure s'ils croisent un vrai bouton d'achat, après combien de pages, et où ils sortent.
Sortie : rapport JSON + résumé texte.  Usage : python3 _kit/test_parcours.py [N] [graine]
"""
import os, re, sys, json, random, glob, threading, http.server, socketserver, functools, statistics
from collections import Counter, defaultdict
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(ROOT)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7
rnd = random.Random(SEED)
SKIP = {"google806e049b8af76b61.html"}

# ---------- 1. carte du site ----------
pages = {}
for f in sorted(glob.glob("*.html")):
    if f in SKIP: continue
    t = open(f, encoding="utf-8").read()
    hrefs = re.findall(r'href="([^"]+)"', t)
    internal = set()
    broken = []
    for h in hrefs:
        u = urlparse(h.replace("&amp;", "&"))
        if u.scheme in ("http", "https", "mailto", "tel") or h.startswith("#") or "'+" in h or "${" in h:
            continue
        p = u.path.lstrip("/") or "index.html"
        if p.endswith("/"): p += "index.html"
        if not p.endswith(".html"):
            if not os.path.exists(p): broken.append(h)
            continue
        if os.path.exists(p): internal.add(p)
        else: broken.append(h)
    pages[f] = dict(
        links=sorted(internal - {f}), broken=broken,
        buy=("cheetah-vinyl.systeme.io/" in t), nav=("<!--CVSNAV-->" in t) or f == "index.html",
        shop=("<!--CVSHOP-->" in t), mid=("<!--CVMID-->" in t), story=('<section id="recit">' in t),
        book_link=bool(re.search(r'href="/?(ebook|extrait)\.html', t)))

idx = open("index.html", encoding="utf-8").read()
def section_links(sid):
    i = idx.find(f'<section id="{sid}"'); s = idx[i:idx.find("</section>", i)] if i >= 0 else ""
    return {h.lstrip("/") for h in re.findall(r'href="([^"#?]+\.html)', s)}
AFR, REG = section_links("africa"), section_links("reggae")
def cat(p):
    if p == "index.html": return "accueil"
    if p in ("ebook.html", "extrait.html"): return "livre"
    if p in ("africa100.html", "reggae100.html"): return "guide"
    if p.startswith("africa-") or p in AFR: return "africa"
    if p in REG: return "reggae"
    if pages[p]["story"]: return "soul"
    return "autre"
for p in pages: pages[p]["cat"] = cat(p)
TOP_BUY = {"index.html", "ebook.html", "extrait.html"}   # bouton d'achat visible sans descendre

# ---------- 2. contrôle navigateur ----------
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=ROOT))
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}/"

by_cat = defaultdict(list)
for p, d in pages.items(): by_cat[d["cat"]].append(p)
sample = ["index.html", "ebook.html", "extrait.html", "africa100.html", "reggae100.html", "news.html", "404.html", "samples.html", "partenariats.html"]
for c, k in (("soul", 6), ("africa", 6), ("reggae", 4)):
    sample += rnd.sample(by_cat[c], min(k, len(by_cat[c])))
sample = [s for s in dict.fromkeys(sample) if s in pages]

JS = r"""(lang)=>{
 document.documentElement.lang=lang; try{localStorage.setItem('cv-lang',lang)}catch(e){}
 const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect();const s=getComputedStyle(e);
   return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'&&e.offsetParent!==null||s.position==='fixed'&&r.width>0};
 const buys=[...document.querySelectorAll('a[href*="cheetah-vinyl.systeme.io/"]')].filter(vis);
 const nav=document.querySelector('.cvs-top, nav.explore');
 const navTop=nav?nav.getBoundingClientRect().top:null;
 const mb=[...document.querySelectorAll('.mbar a')].filter(vis).map(a=>a.textContent.trim());
 return {buyVisible:buys.length, buyLangOk:buys.some(a=>{const s=a.closest('[data-l]');return !s||s.getAttribute('data-l')===lang||a.querySelector('[data-l="'+lang+'"]')}),
   navVisible:!!nav&&vis(nav), navAboveFold:navTop!==null&&navTop<innerHeight, mbar:mb,
   overflow:document.documentElement.scrollWidth>innerWidth+2}}"""
browser = {}
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for vp, (w, h) in (("mobile", (390, 844)), ("ordinateur", (1280, 900))):
            ctx = b.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page()
            pg.route(re.compile(r"^(?!http://127\.0\.0\.1).*"), lambda r: r.abort())  # rien vers l'extérieur
            for p in sample:
                for lang in ("fr", "en"):
                    pg.goto(BASE + p + f"?lang={lang}", wait_until="domcontentloaded")
                    pg.wait_for_timeout(150)
                    browser[f"{p}|{vp}|{lang}"] = pg.evaluate(JS, lang)
            ctx.close()
        b.close()
except Exception as e:
    browser["_erreur"] = str(e)

# ---------- 3. simulation ----------
PROFILS = {  # goûts (poids par rayon), attention (pages max), porte d'entrée
 "fan soul/funk":      dict(fin=.6, w=dict(soul=5, livre=3, africa=1, reggae=1, guide=1, accueil=1, autre=.3), att=(2, 7), entree="soul"),
 "fan musique africaine": dict(fin=.6, w=dict(africa=5, guide=3, soul=2, livre=1.5, reggae=1.5, accueil=1, autre=.3), att=(2, 7), entree="africa"),
 "fan reggae":         dict(fin=.6, w=dict(reggae=5, guide=3, soul=2, africa=1.5, livre=1.5, accueil=1, autre=.3), att=(2, 6), entree="reggae"),
 "chercheur de guide": dict(fin=.7, w=dict(guide=5, africa=2, reggae=2, livre=1.5, soul=1, accueil=1, autre=.3), att=(1, 5), entree="guide"),
 "veut le livre":      dict(fin=.8, w=dict(livre=6, soul=1, accueil=1, africa=.5, reggae=.5, guide=.5, autre=.2), att=(1, 4), entree="livre"),
 "curieux (accueil)":  dict(fin=.5, w=dict(soul=2, africa=2, reggae=2, guide=2, livre=2, accueil=1, autre=.5), att=(2, 8), entree="accueil"),
 "lien partagé, pressé": dict(fin=.3, debut=.7, w=dict(soul=1, africa=1, reggae=1, guide=1, livre=1, accueil=1, autre=.5), att=(1, 2), entree="story"),
 "arrive sur une page rare": dict(fin=.5, w=dict(soul=1, africa=1, reggae=1, guide=1, livre=1, accueil=2, autre=.5), att=(1, 4), entree="autre"),
}
MIX = [("fan soul/funk", 22), ("fan musique africaine", 22), ("fan reggae", 10), ("chercheur de guide", 10),
       ("veut le livre", 8), ("curieux (accueil)", 12), ("lien partagé, pressé", 11), ("arrive sur une page rare", 5)]
pool = [p for p, k in MIX for _ in range(k)]
stories = [p for p in pages if pages[p]["story"]]
def entree(kind):
    if kind in ("soul", "africa", "reggae", "guide", "livre", "autre"):
        c = [p for p in pages if pages[p]["cat"] == kind] or ["index.html"]
        return rnd.choice(c)
    if kind == "accueil": return "index.html"
    return rnd.choice(stories)

visits = []
for i in range(N):
    prof = pool[i % len(pool)] if N >= len(pool) else rnd.choice(pool)
    P = PROFILS[prof]; cur = entree(P["entree"]); att = rnd.randint(*P["att"])
    path, first_buy, first_offer = [], None, None
    for step in range(att):
        path.append(cur)
        if pages[cur]["nav"] and first_offer is None: first_offer = step + 1      # bouton « Livre 9,99 € » en haut
        if pages[cur]["buy"] and first_buy is None:
            # en haut de page : vu tout de suite ; en fin d'histoire ou de guide : seulement s'il lit jusqu'au bout
            # encart au milieu du récit : vu si le visiteur lit le début (hypothèse « debut »)
            if cur in TOP_BUY or (pages[cur]["mid"] and rnd.random() < P.get("debut", .9)) or rnd.random() < P["fin"]:
                first_buy = step + 1
        links = pages[cur]["links"]
        if not links: break
        wts = [P["w"].get(pages[l]["cat"], .3) for l in links]
        cur = rnd.choices(links, weights=wts)[0]
    visits.append(dict(profil=prof, chemin=path, pages=len(path), premier_achat=first_buy, vu_offre=first_offer is not None,
                       sortie=path[-1], vu_achat=first_buy is not None, vu_rayons=all(pages[p]["nav"] for p in path)))

# ---------- rapport ----------
no_buy = sorted(p for p, d in pages.items() if not d["buy"])
no_nav = sorted(p for p, d in pages.items() if not d["nav"])
dead = sorted(p for p, d in pages.items() if not d["links"])
broken = {p: d["broken"] for p, d in pages.items() if d["broken"]}
missed = [v for v in visits if not v["vu_achat"]]
per = defaultdict(list)
for v in visits: per[v["profil"]].append(v)
bp = [k for k, v in browser.items() if k != "_erreur" and (not v["buyVisible"] or not v["navVisible"] or v["overflow"])]
report = dict(
  pages=len(pages), categories=Counter(d["cat"] for d in pages.values()),
  pages_sans_achat=[(p, pages[p]["cat"]) for p in no_buy], pages_sans_rayons=no_nav,
  impasses=dead, liens_casses=broken,
  visiteurs=N, vu_offre=sum(v["vu_offre"] for v in visits), vu_achat=sum(v["vu_achat"] for v in visits),
  hypothese_lecture_jusqu_au_bout={k: v["fin"] for k, v in PROFILS.items()}, hypothese_lecture_du_debut={k: v.get("debut", .9) for k, v in PROFILS.items()},
  pages_avant_achat_mediane=statistics.median([v["premier_achat"] for v in visits if v["premier_achat"]] or [0]),
  par_profil={k: dict(n=len(v), vu_achat=sum(x["vu_achat"] for x in v), pages_moy=round(sum(x["pages"] for x in v)/len(v), 1)) for k, v in per.items()},
  visiteurs_sans_achat=[dict(profil=v["profil"], chemin=v["chemin"]) for v in missed],
  sorties=Counter(pages[v["sortie"]]["cat"] for v in visits),
  navigateur_pages_testees=len(sample), navigateur_problemes=[(k, browser[k]) for k in bp],
  navigateur_erreur=browser.get("_erreur"))
json.dump(report, open("/tmp/test_parcours.json", "w"), ensure_ascii=False, indent=1, default=list)
print(json.dumps(report, ensure_ascii=False, indent=1, default=list))
srv.shutdown()

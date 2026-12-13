#!/usr/bin/env python3
"""Gabarit des pages Créateurs (canevas « Luther Vandross », validé le 13 déc. 2026).

Usage : dans _kit/createurs/<slug>.py, définir CFG (voir louis-johnson.py) puis
    from createur_lib import build; build(CFG)
Ensuite : carte d'accueil + CREATORS dans creator_links.py + sitemap (voir la compétence).
"""
import re, json, os

NB = " "
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def g(t):
    """Guillemets français avec espaces insécables."""
    return f"«{NB}{t}{NB}»"


def frq(t):
    return t.replace("« ", "«" + NB).replace(" »", NB + "»")


def b(fr, en):
    return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'


def _recit(cfg):
    out = []
    for it in cfg["recit"]:
        k = it[0]
        if k == "drop":
            out.append(f'<p class="drop">{b(it[1], it[2])}</p>')
        elif k == "nut":
            out.append(f'<p class="nut">{b(it[1], it[2])}</p>')
        elif k == "h3":
            out.append(f"<h3>{b(it[1], it[2])}</h3>")
        elif k == "p":
            out.append(f"<p>{b(it[1], it[2])}</p>")
        elif k == "quote":
            out.append('<blockquote class="q">' + b(it[1], it[2]) + "<cite>" + b(it[3], it[4]) + "</cite></blockquote>")
        elif k == "more":
            out.append(f'<p class="more">{b(it[1], it[2])}</p>')
    return ('<section id="recit"><h2>' + b(*cfg["h2"]) + '</h2><div class="read feature">' + "".join(out) + "</div></section>")


def build(cfg):
    os.chdir(ROOT)
    T = open("babyface.html", encoding="utf-8").read()
    slug, img = cfg["slug"], cfg["img"]
    title, desc = cfg["title"], cfg["desc"]
    s = T
    s = s.replace(s[s.find("<title>"):s.find("</title>") + 8], f"<title>{title} | cheetah vinyl</title>")
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = s.replace("https://cheetahvinyl.com/babyface.html", f"https://cheetahvinyl.com/{slug}.html")
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', s, count=1)
    s = s.replace("https://cheetahvinyl.com/img-babyface.jpg", f"https://cheetahvinyl.com/{img}")
    ld0 = s.find('<script type="application/ld+json">'); ld1 = s.find("</script>", ld0) + 9
    person = {"@type": "Person", "name": cfg["person"]["name"], "birthDate": cfg["person"]["birth"]}
    if cfg["person"].get("death"):
        person["deathDate"] = cfg["person"]["death"]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": f"{title} | cheetah vinyl", "description": desc,
          "inLanguage": ["fr", "en"], "image": f"https://cheetahvinyl.com/{img}", "url": f"https://cheetahvinyl.com/{slug}.html",
          "author": {"@type": "Organization", "name": "cheetah vinyl", "url": "https://cheetahvinyl.com/"},
          "publisher": {"@type": "Organization", "name": "cheetah vinyl", "logo": {"@type": "ImageObject", "url": "https://cheetahvinyl.com/img-logo.png"}},
          "about": person, "citation": [u for _, u in cfg["sources"]]}
    s = s[:ld0] + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>" + s[ld1:]
    s = s.replace("p.drop:first-letter{", ".feature p.nut{font-size:19px;line-height:1.6;font-weight:500;border-left:4px solid var(--rust);padding:4px 0 4px 16px;margin:4px 0 22px}.feature p.more{font-size:15px;color:var(--muted)}p.drop:first-letter{", 1)

    chips = "".join(f'<span class="chip{" hot" if i == 0 else ""}">{b(fr, en)}</span>' for i, (fr, en) in enumerate(cfg["chips"]))
    hero = ('<header class="hero st-hero"><div class="wrap">\n'
            '<div class="top"><a class="back" href="/">← cheetah vinyl</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>\n'
            '<div><div class="kicker">' + b(*cfg["kicker"]) + "</div>\n"
            f'<h1>{cfg["h1"]}</h1>\n'
            '<p class="lede">' + b(*cfg["lede"]) + "</p>\n"
            f'<div class="chips">{chips}</div>\n'
            '<nav class="toc" aria-label="Sommaire"><a href="#recit">' + b("Le récit", "The story") + '</a><a href="#reperes">' + b("Repères", "Timeline") + '</a><a href="#disques">' + b(*cfg.get("records_title", ("Ses disques", "His records"))) + '</a><a href="#fiche">' + b("Fiche", "Fact file") + "</a></nav></div>\n"
            f'<div class="cover"><img fetchpriority="high" width="600" height="600" src="{img}" alt="{cfg["img_alt"]}"></div>\n'
            "</div></header>\n")
    h0 = s.find('<header class="hero st-hero">'); m0 = s.find('<main class="wrap">')
    s = s[:h0] + hero + s[m0:]

    facts = ('<section aria-label="En chiffres"><h2>' + b("En chiffres", "By the numbers") + '</h2><div class="facts">' +
             "".join(f'<div class="fact"><b>{n}</b><span>{b(frq(fr), en)}</span></div>' for n, fr, en in cfg["facts"]) + "</div></section>")
    tl = ('<section id="reperes"><h2>' + b("Repères", "Timeline") + '</h2><ul class="time read">' +
          "".join(f'<li><span class="when">{b(y, y)}</span>{b(frq(fr), en)}</li>' for y, fr, en in cfg["timeline"]) + "</ul></section>")
    rec = ('<section id="disques"><h2>' + b(*cfg.get("records_title", ("Ses disques", "His records"))) + '</h2><div class="read"><h3>' + b("Une sélection", "A selection") +
           '</h3><div class="tw"><table class="spec"><thead><tr><th>' + b("Artiste", "Artist") + "</th><th>" + b("Disque", "Record") + "</th><th>" +
           b("Son rôle", "Role") + "</th></tr></thead><tbody>" +
           "".join(f"<tr><td>{a}</td><td>{d}</td><td>{b(frq(fr), en)}</td></tr>" for a, d, fr, en in cfg["records"]) + "</tbody></table></div></div></section>")
    fiche = ('<section id="fiche"><h2>' + b("Fiche", "Fact file") + '</h2><dl class="credits">' +
             "".join(f"<div><dt>{b(a, c)}</dt><dd>{b(frq(fr), en)}</dd></div>" for a, c, fr, en in cfg["fiche"]) + "</dl></section>")
    src = ('<p class="src">Sources : ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in cfg["sources"]) + "</p>"
           '<p class="src">' + b(*cfg["img_credit"]) + "</p>")

    cve0 = s.find("<!--CVEND-->"); cve1 = s.find("</aside>", cve0) + 8
    cve = s[cve0:cve1].replace("utm_content=babyface", f"utm_content={slug}")
    m0 = s.find('<main class="wrap">') + len('<main class="wrap">')
    net0 = s.find('<section><h2><span data-l="fr">Sur nos réseaux')
    net1 = s.find("</main>")
    net = s[net0:net1]
    net = net[:net.find('<p class="src">')] + src + "</section>\n"
    s = s[:m0] + "\n" + _recit(cfg) + "\n" + cve + "\n" + facts + "\n" + tl + "\n" + rec + "\n" + fiche + "\n" + net + s[net1:]
    open(f"{slug}.html", "w", encoding="utf-8").write(s)
    print("ok", slug, len(s))

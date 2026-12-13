#!/usr/bin/env python3
"""Liens « à la Wikipédia » vers les pages Créateurs.

1. Dans chaque histoire (page avec <section id="recit">), la 1re mention d'un
   créateur dans le texte devient un lien vers sa page : une fois en FR, une
   fois en EN (spans data-l). Jamais dans les titres, les liens existants,
   les sources, les scripts.
2. Sur chaque page créateur, une section « Cité dans ces histoires » liste
   toutes les histoires qui le mentionnent (reconstruite à chaque passage).

Idempotent : on peut le relancer après chaque nouvelle histoire.
Usage : python3 _kit/creator_links.py [--dry]
"""
import re, sys, glob, os, html

CREATORS = {
    "quincy-jones": [r"Quincy Jones"],
    "rod-temperton": [r"Rod Temperton"],
    "bruce-swedien": [r"Bruce Swedien"],
    "nile-rodgers-bernard-edwards": [r"Nile Rodgers", r"Bernard Edwards"],
    "giorgio-moroder": [r"Giorgio Moroder"],
    "jimmy-jam-terry-lewis": [r"Jimmy Jam (?:&amp;|&|et|and) Terry Lewis", r"Jimmy Jam", r"Terry Lewis"],
    "babyface": [r"Babyface"],
    "marcus-miller": [r"Marcus Miller"],
    "kashif": [r"Kashif"],
    "eumir-deodato": [r"Eumir Deodato", r"Deodato"],
    "clyde-stubblefield": [r"Clyde Stubblefield"],
    "ndugu-chancler": [r"Ndugu Chancler"],
    "burt-bacharach": [r"Burt Bacharach"],
    "luther-vandross": [r"Luther Vandross"],
    "louis-johnson": [r"Louis Johnson"],
    "martha-wash": [r"Martha Wash"],
    "herbie-hancock": [r"Herbie Hancock"],
    "arif-mardin": [r"Arif Mardin"],
    "george-duke": [r"George Duke"],
    "james-gadson": [r"James Gadson"],
    "greg-phillinganes": [r"Greg Phillinganes"],
    "john-robinson": [r"John « JR » Robinson", r"John \"JR\" Robinson", r"John Robinson", r"JR Robinson"],
    "ronald-bell-george-brown": [r"Ronald Bell", r"Ronald « Khalis » Bell", r"George Brown", r"George « Funky » Brown"],
}
SP = r"(?:\s|&nbsp;|&#160;| )+"

def rx(p):
    p = p.replace(" ", SP)
    return re.compile(r"(?<![\w-])(" + p + r")(?![\w-])")

PATS = {s: [rx(p) for p in ps] for s, ps in CREATORS.items()}

VOID = {"br", "img", "meta", "link", "input", "hr", "source", "wbr", "col", "area", "base", "track", "embed", "param"}
OK_CTX = {"p", "li", "td", "dd", "blockquote"}
BAD_CTX = {"a", "h1", "h2", "h3", "h4", "title", "head", "button", "nav", "script", "style", "svg", "figcaption", "th", "dt", "label", "summary"}
TAG = re.compile(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", re.S)

STYLE = ('<style id="cl-style">a.cl{color:inherit;text-decoration:underline;'
         'text-decoration-color:var(--ochre,#e3a21a);text-decoration-thickness:2px;'
         'text-underline-offset:3px}a.cl:hover{color:var(--ochre,#e3a21a)}'
         '.cl-list{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:8px}'
         '.cl-list a{color:inherit;text-decoration:underline;text-decoration-color:var(--ochre,#e3a21a);'
         'text-underline-offset:3px}</style>')


def link_page(src, self_slug):
    """Retourne (html modifié, set des slugs mentionnés)."""
    out, stack, i = [], [], 0
    done = set()          # (slug, lang)
    mentioned = set()
    for s in CREATORS:    # liens déjà présents à la main
        if re.search(r'href="(?:/)?' + re.escape(s) + r'\.html"', src):
            done.add((s, "fr")); done.add((s, "en")); mentioned.add(s)
    n = len(src)
    while i < n:
        if src.startswith("<!--", i):
            j = src.find("-->", i); j = n if j < 0 else j + 3
            out.append(src[i:j]); i = j; continue
        if src[i] == "<":
            m = TAG.match(src, i)
            if not m:
                out.append(src[i]); i += 1; continue
            close, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
            out.append(m.group(0)); i = m.end()
            if name in ("script", "style") and not close:
                j = src.lower().find("</" + name, i); j = n if j < 0 else j
                out.append(src[i:j]); i = j; continue
            if close:
                for k in range(len(stack) - 1, -1, -1):
                    if stack[k][0] == name:
                        del stack[k:]; break
            elif name not in VOID and not attrs.rstrip().endswith("/"):
                stack.append((name, attrs))
            continue
        j = src.find("<", i); j = n if j < 0 else j
        text = src[i:j]; i = j
        names = [t for t, _ in stack]
        lang = None
        for t, a in reversed(stack):
            mm = re.search(r'data-l="(fr|en)"', a)
            if mm: lang = mm.group(1); break
        ok = (any(t in OK_CTX for t in names) and not any(t in BAD_CTX for t in names)
              and not any('class="src' in a or "class='src" in a for _, a in stack)
              and "body" in names)
        if ok and text.strip():
            for slug, pats in PATS.items():
                if slug == self_slug:
                    continue
                for pat in pats:
                    if not pat.search(text):
                        continue
                    mentioned.add(slug)
                    langs = [lang] if lang else ["fr", "en"]
                    if all((slug, l) in done for l in langs):
                        break
                    text = pat.sub(lambda m: f'<a class="cl" href="{slug}.html">{m.group(1)}</a>', text, count=1)
                    for l in langs: done.add((slug, l))
                    break
        out.append(text)
    return "".join(out), mentioned


def title_of(src):
    m = re.search(r"<title>(.*?)</title>", src, re.S)
    t = html.unescape(m.group(1)) if m else ""
    return re.sub(r"\s*\|\s*cheetah(?: vinyl)?(?: africa| reggae)?\s*$", "", t, flags=re.I).strip()


def main(dry=False):
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    pages = sorted(p for p in glob.glob("*.html") if p != "index.html")
    stories = {}
    changed = 0
    for p in pages:
        src = open(p, encoding="utf-8").read()
        if 'id="recit"' not in src:
            continue
        slug = p[:-5]
        new, mentioned = link_page(src, slug if slug in CREATORS else None)
        if slug not in CREATORS:
            for s in mentioned:
                stories.setdefault(s, []).append((title_of(src), p))
        if new != src:
            if 'id="cl-style"' not in new:
                new = new.replace("</head>", STYLE + "</head>", 1)
            changed += 1
            if not dry:
                open(p, "w", encoding="utf-8").write(new)
    # sections « Cité dans ces histoires »
    for slug in CREATORS:
        p = slug + ".html"
        if not os.path.exists(p):
            continue
        src = open(p, encoding="utf-8").read()
        src = re.sub(r"<!--cl-start-->.*?<!--cl-end-->", "", src, flags=re.S)
        items = sorted(set(stories.get(slug, [])), key=lambda x: x[0].lower())
        if items:
            lis = "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for t, h in items)
            sec = ('<!--cl-start--><section id="sur-le-site"><h2><span data-l="fr">Cité dans ces histoires</span>'
                   '<span data-l="en">Mentioned in these stories</span></h2><div class="read"><p>'
                   f'<span data-l="fr">{len(items)} histoire{"s" if len(items) > 1 else ""} du site</span>'
                   f'<span data-l="en">{len(items)} stor{"ies" if len(items) > 1 else "y"} on the site</span></p>'
                   f'<ul class="cl-list">{lis}</ul></div></section><!--cl-end-->')
            anchor = re.search(r'<section><h2><span data-l="fr">Sur nos réseaux', src)
            pos = anchor.start() if anchor else src.find("</main>")
            src = src[:pos] + sec + src[pos:]
        if 'id="cl-style"' not in src:
            src = src.replace("</head>", STYLE + "</head>", 1)
        if not dry:
            open(p, "w", encoding="utf-8").write(src)
        print(f"{slug}: {len(items)} histoires")
    print(f"pages modifiées : {changed}")


if __name__ == "__main__":
    main(dry="--dry" in sys.argv)

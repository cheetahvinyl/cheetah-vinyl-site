"""Les commentaires Hyvor Talk ont été retirés du site (6 déc. 2026).
Ce script enlève (idempotent) la section commentaires, le script Hyvor et son initialisation de toutes les pages.
Usage : python3 _kit/comments.py  (depuis la racine du site)"""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
n = 0
for f in sorted(glob.glob(ROOT + "*.html")):
    s = open(f, encoding="utf-8").read(); o = s
    s = re.sub(r'\n?<section id="commentaires">.*?</section>\n?', "\n", s, flags=re.S)
    s = re.sub(r'<hyvor-talk-comments[^>]*>\s*</hyvor-talk-comments>', "", s)
    s = re.sub(r'<script async src="https://talk\.hyvor\.com/embed/embed\.js" type="module"></script>\n?', "", s)
    s = re.sub(r'<script id="ht-init">.*?</script>\n?', "", s, flags=re.S)
    s = re.sub(r'<li><span data-l="fr"><b>Commentaires</b>.*?Hyvor Talk.*?</li>', "", s, flags=re.S)
    if s != o:
        open(f, "w", encoding="utf-8").write(s); n += 1
print("pages modifiées :", n)

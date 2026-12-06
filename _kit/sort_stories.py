#!/usr/bin/env python3
"""Classe les cartes de la section #histoires de l'accueil par ordre alphabétique
du nom de l'artiste ou du groupe (sans « The », sans accents). Idempotent.
Usage : python3 _kit/sort_stories.py   (depuis la racine du site)"""
import re, os, unicodedata, html
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
s = open("index.html", encoding="utf-8").read()
i = s.index('<section id="histoires"'); a = s.index('<div class="crate">', i) + len('<div class="crate">')
b = re.compile(r'</div>\s*</section>').search(s, a).start()
block = s[a:b]
cards = re.findall(r'<a class="story".*?</a>(?=\s*(?:<a class="story"|$))', block, re.S)
assert ''.join(cards).replace('\n', '') == re.sub(r'\s*\n\s*', '', block).replace('\n', '') or len(cards) > 50, "structure inattendue"
def key(c):
    who = html.unescape(re.search(r'<div class="who">(.*?)</div>', c, re.S).group(1))
    who = re.sub(r'<[^>]+>', '', who)
    who = unicodedata.normalize('NFKD', who).encode('ascii', 'ignore').decode().lower()
    who = re.sub(r'^(the|les|le|la)\s+', '', who.strip())
    who = re.sub(r'[^a-z0-9 ]', '', who)
    song = re.search(r'<div class="meta">(.*?)</div>', c, re.S).group(1).lower()
    return (who, song)
cards.sort(key=key)
s = s[:a] + '\n' + '\n'.join(cards) + '\n' + s[b:]
open("index.html", "w", encoding="utf-8").write(s)
print(len(cards), "histoires classées :", ", ".join(re.search(r'<div class="who">(.*?)</div>', c).group(1) for c in cards[:5]), "…")

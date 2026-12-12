#!/usr/bin/env python3
"""Classe les cartes des sections #histoires, #africa et #reggae de l'accueil par ordre alphabétique
du nom de l'artiste ou du groupe (sans « The », sans accents). Idempotent.
Usage : python3 _kit/sort_stories.py   (depuis la racine du site)"""
import re, os, unicodedata, html
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
s = open("index.html", encoding="utf-8").read()
def key(c):
    who = html.unescape(re.search(r'<div class="who">(.*?)</div>', c, re.S).group(1))
    who = re.sub(r'<[^>]+>', '', who)
    who = unicodedata.normalize('NFKD', who).encode('ascii', 'ignore').decode().lower()
    who = re.sub(r'^(the|les|le|la)\s+', '', who.strip())
    who = re.sub(r'[^a-z0-9 ]', '', who)
    song = re.search(r'<div class="meta">(.*?)</div>', c, re.S).group(1).lower()
    return (who, song)
for sid in ("histoires", "africa", "reggae"):
    i = s.index(f'id="{sid}"'); a = s.index('<div class="crate">', i) + len('<div class="crate">')
    b = re.compile(r'</div>\s*</section>').search(s, a).start()
    cards = re.findall(r'<a class="story.*?</a>', s[a:b], re.S)
    cards.sort(key=key)
    s = s[:a] + '\n' + '\n'.join(cards) + '\n' + s[b:]
    print(sid, len(cards), "cartes :", ", ".join(re.search(r'<div class="who">(.*?)</div>', c).group(1) for c in cards[:4]), "…")
open("index.html", "w", encoding="utf-8").write(s)

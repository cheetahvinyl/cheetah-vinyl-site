"""Génère feed.xml (RSS 2.0) à partir des cartes Histoires + Cheetah Africa de l'accueil.
Usage : python3 _kit/feed.py  (depuis la racine du site). Ajoute aussi le lien <link rel=alternate> dans index.html."""
import re,os,html,subprocess,datetime,email.utils
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; os.chdir(ROOT)
s=open("index.html",encoding="utf-8").read()
def strip(x): return html.unescape(re.sub(r"<[^>]+>","",x)).strip()
def fr(x):
    m=re.search(r'<span data-l="fr">(.*?)</span>',x,re.S); return strip(m.group(1)) if m else strip(x)
items=[]
for sec in ("histoires","africa"):
    part=s[s.index(f'id="{sec}"'):]; part=part[:part.index("</section>")]
    for href,body in re.findall(r'<a class="story[^"]*" href="([^"]+)">(.*?)</a>',part,re.S):
        if href.startswith("http") or not os.path.exists(href): continue
        who=strip(re.search(r'<div class="who">(.*?)</div>',body,re.S).group(1))
        meta=re.search(r'<div class="meta">(.*?)</div>',body,re.S); meta=fr(meta.group(1)) if meta else ""
        hook=re.search(r'<p class="hook">(.*?)</p>',body,re.S); hook=fr(hook.group(1)) if hook else ""
        img=re.search(r'<img [^>]*?src="([^"]+)"',body)
        d=subprocess.run(["git","log","--diff-filter=A","--format=%cI","--",href],capture_output=True,text=True).stdout.strip().splitlines()
        dt=datetime.datetime.fromisoformat(d[-1]) if d else datetime.datetime.now(datetime.timezone.utc)
        items.append((dt,href,f"{who} – {meta.split(' · ')[0]}",hook,img.group(1) if img else None,"Cheetah Africa" if sec=="africa" else "Histoires"))
items.sort(key=lambda x:x[0],reverse=True)
E=html.escape; out=['<?xml version="1.0" encoding="UTF-8"?>','<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/"><channel>',
 '<title>cheetah vinyl · Un disque, une histoire</title><link>https://cheetahvinyl.com/</link>',
 '<atom:link href="https://cheetahvinyl.com/feed.xml" rel="self" type="application/rss+xml"/>',
 '<description>Les histoires cachées derrière les disques soul, funk, disco, boogie et africains.</description><language>fr</language>']
for dt,href,t,h,img,cat in items[:60]:
    u="https://cheetahvinyl.com/"+href
    out.append(f'<item><title>{E(t)}</title><link>{u}</link><guid>{u}</guid><category>{cat}</category><pubDate>{email.utils.format_datetime(dt)}</pubDate><description>{E(h)}</description>'+(f'<media:content url="https://cheetahvinyl.com/{img}" medium="image"/>' if img else '')+'</item>')
out.append('</channel></rss>'); open("feed.xml","w",encoding="utf-8").write("\n".join(out))

# Flipboard : un flux par langue (flipboard-fr.xml / flipboard-en.xml), liens avec UTM, images avec dimensions
def en(x):
    m=re.search(r'<span data-l="en">(.*?)</span>',x,re.S); return strip(m.group(1)) if m else strip(x)
fb=[]
for sec in ("histoires","africa"):
    part=s[s.index(f'id="{sec}"'):]; part=part[:part.index("</section>")]
    for href,body in re.findall(r'<a class="story[^"]*" href="([^"]+)">(.*?)</a>',part,re.S):
        if href.startswith("http") or not os.path.exists(href): continue
        dt=next((x[0] for x in items if x[1]==href),None)
        if dt is None: continue
        hk=re.search(r'<p class="hook">(.*?)</p>',body,re.S)
        alt=re.search(r'<img [^>]*?alt="([^"]*)"',body)
        fb.append((dt,href,next(x[2] for x in items if x[1]==href),fr(hk.group(1)) if hk else "",en(hk.group(1)) if hk else "",
                   re.search(r'<img [^>]*?src="([^"]+)"',body).group(1),"Cheetah Africa" if sec=="africa" else "Stories"))
fb.sort(key=lambda x:x[0],reverse=True)
for lang in ("fr","en"):
    T={"fr":("cheetah vinyl · Un disque, une histoire","Les histoires cachées derrière les disques soul, funk, disco, boogie et africains."),
       "en":("cheetah vinyl · One record, one story","The hidden stories behind soul, funk, disco, boogie and African records.")}[lang]
    o=['<?xml version="1.0" encoding="UTF-8"?>','<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>',
       f'<title>{E(T[0])}</title><link>https://cheetahvinyl.com/</link>',
       f'<atom:link href="https://cheetahvinyl.com/flipboard-{lang}.xml" rel="self" type="application/rss+xml"/>',
       f'<description>{E(T[1])}</description><language>{lang}</language>',
       '<image><url>https://cheetahvinyl.com/img-logo.png</url><title>cheetah vinyl</title><link>https://cheetahvinyl.com/</link></image>']
    for dt,href,t,hfr,hen,img,cat in fb[:60]:
        slug=href[:-5]; u=f"https://cheetahvinyl.com/{href}?utm_source=flipboard&amp;utm_medium=rss&amp;utm_campaign=article&amp;utm_content={slug}-{lang}"
        h=hfr if lang=="fr" else hen; c=cat if lang=="en" else ("Histoires" if cat=="Stories" else cat)
        im=f"https://cheetahvinyl.com/{img}"
        o.append(f'<item><title>{E(t)}</title><link>{u}</link><guid isPermaLink="false">https://cheetahvinyl.com/{href}#{lang}</guid><dc:creator>cheetah vinyl</dc:creator><category>{c}</category><pubDate>{email.utils.format_datetime(dt)}</pubDate>'
                 f'<description>{E(h)}</description><enclosure url="{im}" type="image/jpeg" length="0"/><media:content url="{im}" medium="image" type="image/jpeg" width="600" height="600"/></item>')
    o.append('</channel></rss>'); open(f"flipboard-{lang}.xml","w",encoding="utf-8").write("\n".join(o))
print("flipboard-fr.xml / flipboard-en.xml :",len(fb[:60]),"articles")
tag='<link rel="alternate" type="application/rss+xml" title="cheetah vinyl" href="https://cheetahvinyl.com/feed.xml">'
if tag not in s: s=s.replace("</head>",tag+"\n</head>",1); open("index.html","w",encoding="utf-8").write(s)
print("feed.xml :",len(items),"histoires")

# met à jour la recherche du site (search.json)
import subprocess as _sp, os as _os
_sp.run(["python3", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "search.py")])

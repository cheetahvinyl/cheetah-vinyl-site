#!/usr/bin/env python3
# Page histoire : Bananarama – Cruel Summer (1983). Modèle : page Oliver Cheatham.
import re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/../..")
SLUG="bananarama-cruel-summer"; IMG="img-bananarama-cs.jpg"
s=open("oliver-cheatham-get-down-saturday-night.html",encoding="utf-8").read()
def e(t): return t.replace("&","&amp;")
def B(fr,en=None): 
    en=fr if en is None else en
    return f'<span data-l="fr">{e(fr)}</span><span data-l="en">{e(en)}</span>'
TITLE="Bananarama – Cruel Summer (1983), vinyl & story"
DESC="Cruel Summer (1983, London Records) : écrite par Bananarama avec Jolley & Swain, n°8 au Royaume-Uni, puis n°9 aux États-Unis en 1984 grâce à Karate Kid."
URL=f"https://cheetahvinyl.com/{SLUG}.html"
SRC=[("https://en.wikipedia.org/wiki/Cruel_Summer_(Bananarama_song)","Wikipedia, Cruel Summer"),
("https://en.wikipedia.org/wiki/Bananarama_(album)","Wikipedia, Bananarama (album)"),
("https://en.wikipedia.org/wiki/Bananarama","Wikipedia, Bananarama"),
("https://www.songfacts.com/facts/bananarama/cruel-summer","Songfacts"),
("https://uk.news.yahoo.com/why-cruel-summer-singers-bananarama-001000949.html","People, via Yahoo"),
("https://www.popmatters.com/bananarama-2019-interview-2639808267.html","PopMatters"),
("https://officialcharts.com/songs/bananarama-cruel-summer","Official Charts"),
("https://mail.45worlds.com/12single/record/nanx5","45worlds, London NANX 5"),
("https://musicbrainz.org/release/80a9ee74-9ac4-4501-9897-dd6e1882f324","MusicBrainz"),
("https://au.rarevinyl.com/products/bananarama-cruel-summer-inj-uk-7-inch-vinyl-single-nana5-45339","RareVinyl, NANA 5")]
s=s.replace("oliver-cheatham-get-down-saturday-night",SLUG).replace("img-che.jpg",IMG)
s=re.sub(r"<title>.*?</title>",f"<title>{e(TITLE)}</title>",s,count=1,flags=re.S)
s=re.sub(r'(<meta name="description" content=")[^"]*"',lambda m:m.group(1)+e(DESC)+'"',s,count=1)
s=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+e(TITLE)+'"',s,count=1)
s=re.sub(r'(<meta property="og:description" content=")[^"]*"',lambda m:m.group(1)+e(DESC)+'"',s,count=1)
art={"@context":"https://schema.org","@type":"Article","headline":"Bananarama – Cruel Summer (1983) : l’histoire du disque | cheetah vinyl","description":"Une chanson née d’un été sans vacances, n°8 au Royaume-Uni en 1983, puis n°9 aux États-Unis un an plus tard grâce au film Karate Kid.","inLanguage":["fr","en"],"image":f"https://cheetahvinyl.com/{IMG}","url":URL,"datePublished":"2026-12-26","author":{"@type":"Organization","name":"cheetah vinyl","url":"https://cheetahvinyl.com/"},"publisher":{"@type":"Organization","name":"cheetah vinyl","logo":{"@type":"ImageObject","url":"https://cheetahvinyl.com/img-logo.png"}},"about":{"@type":"MusicRecording","name":"Cruel Summer","byArtist":{"@type":"MusicGroup","name":"Bananarama"},"datePublished":"1983"},"citation":[u for u,_ in SRC]}
q=lambda n,a:{"@type":"Question","name":n,"acceptedAnswer":{"@type":"Answer","text":a}}
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
q("When was Cruel Summer by Bananarama released?","On 27 June 1983 in the UK, on London Records, as a stand-alone single. It was later included on the album Bananarama (1984)."),
q("Who wrote Cruel Summer?","Sara Dallin, Siobhan Fahey and Keren Woodward of Bananarama with Steve Jolley and Tony Swain, who also produced it."),
q("How high did Cruel Summer chart?","No. 8 in the UK in 1983 and No. 9 on the US Billboard Hot 100 in 1984, after the song appeared in the film The Karate Kid."),
q("Which vinyl versions of Cruel Summer exist?","A UK 7-inch single (London NANA 5) with the 3:35 version and Summer Dub, and a UK 12-inch (London NANX 5, 1 July 1983) with the 4:55 extended version, Summer Dub and Cairo."),
q("Where was the Cruel Summer video filmed?","In New York City in mid-1983, mainly in the Dumbo area of Brooklyn. It was directed by Brian Simmons.")]}
ld=re.findall(r'<script type="application/ld\+json">.*?</script>',s,flags=re.S)
assert len(ld)==2
s=s.replace(ld[0],'<script type="application/ld+json">'+json.dumps(art,ensure_ascii=False)+'</script>').replace(ld[1],'<script type="application/ld+json">'+json.dumps(faq,ensure_ascii=False)+'</script>')
hero=('<header class="hero st-hero"><div class="wrap">\n<div class="top"><a class="back" href="/">← cheetah vinyl</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>\n'
'<div><div class="kicker">'+B("Un disque, une histoire","One record, one story")+' · 1983</div>\n<h1>Cruel Summer<br><em>Bananarama</em></h1>\n'
'<p class="lede">'+B("Trois amies de Londres écrivent une chanson sur un été passé à travailler. Elle est n°8 au Royaume-Uni en 1983. Un an plus tard, un film en fait un tube américain.","Three friends from London write a song about a summer spent working. It reaches No. 8 in the UK in 1983. A year later, a film turns it into a US hit.")+'</p>'
'<div class="chips"><span class="chip hot">'+B("N°8 UK","No. 8 UK")+'</span><span class="chip">London · 1983</span><span class="chip">'+B("N°9 US · 1984","No. 9 US · 1984")+'</span></div></div>\n'
f'<div class="cover"><img fetchpriority="high" width="600" height="600" src="{IMG}" alt="Pochette de l’album Bananarama (1984)"></div>\n</div></header>')
s,n=re.subn(r'<header class="hero st-hero">.*?</header>',lambda m:hero,s,count=1,flags=re.S); assert n==1
def row(dt,dd,w=False): return f'<div{" class=\"w\"" if w else ""}><dt>{B(*dt)}</dt><dd>{B(*dd)}</dd></div>'
bref=('<section id="enbref" class="bref"><h2>'+B("En bref","Quick facts")+'</h2><div class="bref-card"><p class="bref-lead">'
+B("Un single de Bananarama sorti le 27 juin 1983 chez London Records, écrit avec les producteurs Jolley & Swain : n°8 au Royaume-Uni en 1983, n°9 aux États-Unis en 1984.","A Bananarama single released on 27 June 1983 on London Records, written with producers Jolley & Swain: No. 8 in the UK in 1983, No. 9 in the US in 1984.")
+'</p><div class="bref-stats"><div><b>1983</b><span>'+B("Sortie · London","Released · London")+'</span></div><div><b>'+B("N°8","No. 8")+'</b><span>'+B("Royaume-Uni · 1983","UK · 1983")+'</span></div><div><b>'+B("N°9","No. 9")+'</b><span>'+B("États-Unis · 1984","US · 1984")+'</span></div></div><dl class="bref-list">'
+row(("Artiste","Artist"),("Bananarama (Sara Dallin, Siobhan Fahey, Keren Woodward)",))
+row(("Album","Album"),("Bananarama (London, avril 1984)","Bananarama (London, April 1984)"))
+row(("Écrite par","Written by"),("Sara Dallin, Siobhan Fahey, Keren Woodward, Steve Jolley, Tony Swain",))
+row(("Production","Producers"),("Jolley & Swain",))
+row(("Genre","Genre"),("New wave, synth-pop, dance-pop",))
+row(("Classements","Charts"),("N°8 UK (1983) · N°9 Hot 100 US (1984)","No. 8 UK (1983) · No. 9 US Hot 100 (1984)"))
+row(("Deux durées","Two lengths"),("45 tours 3:35 · maxi 12 pouces 4:55 (version longue)","7-inch single 3:35 · 12-inch 4:55 (extended version)"),True)
+row(("Clip","Video"),("Brian Simmons, New York, 1983",))
+row(("Reprise","Cover"),("Ace of Base (1998) : n°8 UK, n°10 US","Ace of Base (1998): No. 8 UK, No. 10 US"))
+row(("Vinyle","Vinyl"),("45 tours britannique London NANA 5 (1983), avec « Summer Dub » · maxi 12 pouces London NANX 5 (1er juillet 1983) : version longue, « Summer Dub » et « Cairo »","UK 7-inch London NANA 5 (1983), with “Summer Dub” · UK 12-inch London NANX 5 (1 July 1983): extended version, “Summer Dub” and “Cairo”"),True)
+'</dl></div></section>')
s,n=re.subn(r'<section id="enbref" class="bref">.*?</section>',lambda m:bref,s,count=1,flags=re.S); assert n==1
P=lambda fr,en,c="": f'<p{" class=\"%s\""%c if c else ""}>{B(fr,en)}</p>'
def Praw(fr,en,c=""): return f'<p{" class=\"%s\""%c if c else ""}><span data-l="fr">{fr}</span><span data-l="en">{en}</span></p>'
H=lambda fr,en: f'<h3>{B(fr,en)}</h3>'
def tbl(head,rows):
    return '<table class="tbl"><thead><tr>'+''.join(f'<th>{B(*h)}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{B(*c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
R=[]
R.append(Praw("Le maxi britannique porte la référence London NANX 5. Il sort le 1er juillet 1983. Sur la face A, une version longue de presque cinq minutes. Sur la face B, deux titres : « Summer Dub » et « Cairo ». La chanson s’appelle <strong>« Cruel Summer »</strong>, et le groupe <strong>Bananarama</strong>. Ce mois-là, elle monte à la 8e place du classement britannique.",
"The UK 12-inch carries the catalog number London NANX 5. It comes out on 1 July 1983. Side A has an extended version of almost five minutes. Side B has two tracks: “Summer Dub” and “Cairo.” The song is called <strong>“Cruel Summer”</strong> and the group is <strong>Bananarama</strong>. That month, it climbs to No. 8 on the UK chart.","drop"))
R.append(P("Au Royaume-Uni, c’est un succès tout de suite. Aux États-Unis, il faut attendre un an, et un film. Cette page raconte comment trois amies ont écrit une chanson d’été qui ne parle pas de vacances, pourquoi le clip se passe à New York, et comment la chanson est revenue plusieurs fois dans les classements.",
"In the UK, it is a hit right away. In the US, it takes a year, and a film. This page tells how three friends wrote a summer song that is not about holidays, why the video takes place in New York, and how the song came back to the charts several times.","nut"))
R.append(H("Trois amies de Londres","Three friends from London"))
R.append(P("Bananarama se forme à Londres en 1980. Le trio réunit Sara Dallin, Siobhan Fahey et Keren Woodward. En 1982 et 1983, le groupe place déjà quatre titres dans les dix premiers du classement britannique, dont « Really Saying Something » et « Shy Boy ». Son premier album, Deep Sea Skiving, sort en 1983.",
"Bananarama forms in London in 1980. The trio is Sara Dallin, Siobhan Fahey and Keren Woodward. In 1982 and 1983, the group already puts four songs in the UK top ten, including “Really Saying Something” and “Shy Boy.” Its first album, Deep Sea Skiving, comes out in 1983."))
R.append(H("Avec Jolley et Swain","With Jolley and Swain"))
R.append(P("Steve Jolley et Tony Swain sont deux producteurs anglais. Ils ont déjà produit trois titres du premier album de Bananarama. Sara Dallin a raconté au magazine People comment la chanson est née : les deux producteurs arrivent avec une première piste instrumentale, puis les trois chanteuses écrivent la mélodie et les paroles par-dessus.",
"Steve Jolley and Tony Swain are two English producers. They have already produced three tracks on Bananarama’s first album. Sara Dallin told People magazine how the song was born: the two producers arrive with a rough backing track, then the three singers write the melody and the lyrics over it."))
R.append('<blockquote class="q">'+B("« Nous adorions leur travail avec Imagination. »","“We loved their work with Imagination.”")+'<cite>'+B("Sara Dallin, à propos de Jolley et Swain, magazine People","Sara Dallin, on Jolley and Swain, People magazine")+'</cite></blockquote>')
R.append(P("Les cinq signent donc la chanson ensemble. Le groupe y tenait : selon Wikipedia, les chanteuses n’aimaient pas qu’on croie que leurs producteurs écrivaient tout à leur place. D’après MusicBrainz, l’enregistrement date d’avril 1983. Nous n’avons pas trouvé le nom du studio.",
"So all five share the writing credit. The group cared about that: according to Wikipedia, the singers disliked the idea that their producers wrote everything for them. According to MusicBrainz, the recording dates from April 1983. We did not find the name of the studio."))
R.append(H("Un été sans vacances","A summer with no holiday"))
R.append(P("La chanson parle d’une ville écrasée par la chaleur et d’une personne qui reste seule pendant que les autres sont partis. Sara Dallin dit qu’elle montre le côté sombre des chansons d’été. L’idée vient de leur propre vie : cet été-là, leurs amis partent en vacances, et elles restent pour faire la promotion de leurs disques.",
"The song is about a city crushed by the heat and a person left alone while the others have gone. Sara Dallin says it shows the darker side of summer songs. The idea comes from their own lives: that summer, their friends go on holiday, and they stay behind to promote their records."))
R.append(H("L’été 1983","The summer of 1983"))
R.append(Praw("Le single sort le 27 juin 1983 chez London Records. Il ne figure alors sur aucun album. En juillet, il atteint la <strong>8e place au Royaume-Uni</strong>. Il se classe aussi dans plusieurs autres pays.",
"The single comes out on 27 June 1983 on London Records. At that point it is not on any album. In July, it reaches <strong>No. 8 in the UK</strong>. It also charts in several other countries."))
R.append(tbl([("Pays","Country"),("Place","Peak")],[
[("Afrique du Sud","South Africa"),("N°3","No. 3")],
[("Irlande","Ireland"),("N°7","No. 7")],
[("Royaume-Uni","United Kingdom"),("N°8","No. 8")],
[("États-Unis (Hot 100, 1984)","United States (Hot 100, 1984)"),("N°9","No. 9")],
[("Allemagne de l’Ouest","West Germany"),("N°24","No. 24")],
[("Australie","Australia"),("N°32","No. 32")],
[("Canada","Canada"),("N°33","No. 33")],
[("Belgique","Belgium"),("N°40","No. 40")]]))
R.append(P("Wikipedia cite aussi une 1re place au Luxembourg et une 6e en Israël. Nous n’avons trouvé aucun classement en France pour la version de 1983. En Suisse, c’est la version de 1989 qui se classe, à la 22e place.",
"Wikipedia also lists a No. 1 in Luxembourg and a No. 6 in Israel. We found no French chart position for the 1983 version. In Switzerland, it is the 1989 version that charts, at No. 22."))
R.append(H("New York, pour la première fois","New York, for the first time"))
R.append(P("Le clip est réalisé par Brian Simmons. Il est tourné à New York à l’été 1983, surtout dans le quartier de Dumbo, à Brooklyn. Pourquoi New York ? Siobhan Fahey a dit que le clip était un bon prétexte pour que le groupe y aille pour la première fois. Sara Dallin ajoute qu’il fallait surtout trouver un réalisateur capable de les y emmener avec le budget prévu.",
"The video is directed by Brian Simmons. It is shot in New York in the summer of 1983, mostly in the Dumbo area of Brooklyn. Why New York? Siobhan Fahey said the video was a good excuse to get the group there for the first time. Sara Dallin adds that the main thing was to find a director who could take them there within the budget."))
R.append(P("Le tournage a lieu en pleine vague de chaleur. Dans le clip, les trois chanteuses travaillent dans une station-service, puis partent en camion, poursuivies par deux policiers maladroits.",
"The shoot takes place in the middle of a heatwave. In the video, the three singers work at a gas station, then leave in a truck, chased by two clumsy policemen."))
R.append(H("Un an plus tard, Karate Kid","A year later, The Karate Kid"))
R.append(Praw("En 1984, la chanson est dans le film <em>Karate Kid</em>. Le public américain la découvre. Elle monte à la <strong>9e place du Hot 100</strong> : c’est le premier titre de Bananarama dans les dix premiers aux États-Unis. Le groupe n’était même pas sur place pour en faire la promotion, a raconté le trio à PopMatters.",
"In 1984, the song is in the film <em>The Karate Kid</em>. American audiences discover it. It climbs to <strong>No. 9 on the Hot 100</strong>: it is Bananarama’s first US top ten hit. The group was not even there to promote it, the trio told PopMatters."))
R.append(P("Un détail surprend : selon Wikipedia, le groupe n’a pas voulu que la chanson figure sur le disque de la bande originale du film. Entre-temps, en avril 1984, elle a trouvé sa place sur le deuxième album du trio, simplement intitulé Bananarama.",
"One detail is surprising: according to Wikipedia, the group did not want the song on the film’s soundtrack album. In the meantime, in April 1984, it found a home on the trio’s second album, simply titled Bananarama."))
R.append(H("Le disque en vinyle","The record on vinyl"))
R.append(P("Au Royaume-Uni, le 45 tours porte la référence London NANA 5. Il contient la version de 3:35 et « Summer Dub », une version dub. Le maxi 12 pouces, London NANX 5, sort le 1er juillet 1983. On y trouve la version longue, « Summer Dub » et « Cairo ». Aux États-Unis, le maxi porte la référence London 810 291-1.",
"In the UK, the 7-inch single carries the catalog number London NANA 5. It holds the 3:35 version and “Summer Dub,” a dub version. The 12-inch, London NANX 5, comes out on 1 July 1983. It has the extended version, “Summer Dub” and “Cairo.” In the US, the 12-inch carries the number London 810 291-1."))
R.append(tbl([("Format","Format"),("Titre","Track"),("Durée","Length")],[
[("45 tours","7-inch single"),("Cruel Summer",),("3:35",)],
[("45 tours, face B","7-inch, B-side"),("Summer Dub (version courte)","Summer Dub (edited)"),("3:30",)],
[("Maxi 12 pouces","12-inch"),("Cruel Summer (version longue)","Cruel Summer (extended version)"),("4:55",)],
[("Maxi 12 pouces, face B","12-inch, B-side"),("Summer Dub",),("5:15",)]]))
R.append(P("Les sources ne disent pas toutes la même chose sur la face B du 45 tours : Wikipedia indique « Cairo », alors que les pressages britannique et néerlandais que nous avons trouvés portent « Summer Dub ». Cela dépend sans doute du pays. Nous n’avons pas vérifié les prix actuels d’un pressage original.",
"Sources do not all agree on the B-side of the 7-inch: Wikipedia lists “Cairo,” while the UK and Dutch pressings we found carry “Summer Dub.” It probably depends on the country. We did not check current prices for an original pressing."))
R.append(H("Ce qui reste","What remains"))
R.append(Praw("La chanson est revenue souvent. En 1989, le groupe en sort une nouvelle version, « Cruel Summer ’89 », qui atteint la 19e place au Royaume-Uni. En 1998, le groupe suédois Ace of Base la reprend : n°8 au Royaume-Uni, n°10 aux États-Unis. En 2023, pour les 40 ans du titre, Bananarama enregistre « Cruel Summer 3AM ». On l’entend aussi, chantée par Kari Kimmel, dans la série <em>Cobra Kai</em>, la suite de <em>Karate Kid</em>.",
"The song has come back often. In 1989, the group releases a new version, “Cruel Summer ’89,” which reaches No. 19 in the UK. In 1998, the Swedish group Ace of Base covers it: No. 8 in the UK, No. 10 in the US. In 2023, for the song’s 40th anniversary, Bananarama records “Cruel Summer 3AM.” You also hear it, sung by Kari Kimmel, in the series <em>Cobra Kai</em>, the sequel to <em>The Karate Kid</em>."))
R.append(Praw("Attention à ne pas confondre : le « Cruel Summer » de Taylor Swift, n°1 aux États-Unis en 2023, est une autre chanson qui porte le même titre. Celle de Bananarama est née d’un été sans vacances. <strong>Plus de quarante ans après, on la réentend chaque été.</strong>",
"Do not mix them up: Taylor Swift’s “Cruel Summer,” a US No. 1 in 2023, is a different song with the same title. Bananarama’s was born from a summer with no holiday. <strong>More than forty years later, it comes back every summer.</strong>"))
R.append('<p class="more"><span data-l="fr"><a href="lionel-richie-all-night-long.html" style="color:var(--rust);font-weight:700">Un autre tube de 1983 : All Night Long →</a></span><span data-l="en"><a href="lionel-richie-all-night-long.html" style="color:var(--rust);font-weight:700">Another 1983 hit: All Night Long →</a></span></p>')
recit='<section id="recit"><h2>'+B("La chanson d’été qui ne parle pas de vacances","The summer song that is not about holidays")+'</h2><div class="read feature">'+''.join(R)+'</div></section>'
s,n=re.subn(r'<section id="recit">.*?</div></section>',lambda m:recit,s,count=1,flags=re.S); assert n==1
s,n=re.subn(r'<section class="vtop".*?</section>\s*','',s,count=1,flags=re.S)
T=[("1980","Bananarama se forme à Londres.","Bananarama forms in London."),
("1982","Premiers titres dans les dix premiers au Royaume-Uni.","First UK top ten hits."),
("1983","Premier album, <em>Deep Sea Skiving</em>.","First album, <em>Deep Sea Skiving</em>."),
("Avril 1983","Enregistrement de « Cruel Summer », selon MusicBrainz.","“Cruel Summer” is recorded, according to MusicBrainz."),
("27 juin 1983","Sortie du single chez London Records.","The single is released on London Records."),
("1er juil. 1983","Sortie du maxi 12 pouces britannique (NANX 5).","The UK 12-inch (NANX 5) is released."),
("Été 1983","Tournage du clip à New York, surtout à Brooklyn.","The video is shot in New York, mostly in Brooklyn."),
("Juillet 1983","N°8 au Royaume-Uni.","No. 8 in the UK."),
("Avril 1984","La chanson figure sur l’album <em>Bananarama</em>.","The song appears on the album <em>Bananarama</em>."),
("1984","Le film <em>Karate Kid</em> ; n°9 du Hot 100 américain.","The film <em>The Karate Kid</em>; No. 9 on the US Hot 100."),
("1989","« Cruel Summer ’89 » : n°19 au Royaume-Uni.","“Cruel Summer ’89”: No. 19 in the UK."),
("1998","Reprise d’Ace of Base : n°8 UK, n°10 US.","Ace of Base cover: No. 8 UK, No. 10 US."),
("2023","« Cruel Summer 3AM », pour les 40 ans de la chanson.","“Cruel Summer 3AM,” for the song’s 40th anniversary.")]
rep='<section id="reperes"><h2>'+B("Repères","Timeline")+'</h2><ul class="time read">'+''.join(f'<li><span class="when">{w}</span><span data-l="fr">{f}</span><span data-l="en">{g}</span></li>' for w,f,g in T)+'</ul></section>'
s,n=re.subn(r'<section id="reperes">.*?</section>',lambda m:rep,s,count=1,flags=re.S); assert n==1
F=[(("N°8","No. 8"),("Royaume-Uni, juillet 1983","UK, July 1983")),(("N°9","No. 9"),("Hot 100 américain, 1984","US Hot 100, 1984")),(("1 an","1 year"),("entre le succès anglais et le succès américain","between the UK hit and the US hit")),(("5",),("auteurs : le trio et ses deux producteurs","writers: the trio and its two producers")),(("3:35",),("la durée du 45 tours","length of the 7-inch")),(("40 ans","40 years"),("fêtés avec une nouvelle version en 2023","marked with a new version in 2023"))]
facts='<section><h2>'+B("En chiffres","By the numbers")+'</h2><div class="facts">\n'+'\n'.join(f'<div class="fact"><b>{B(*k)}</b><span>{B(*v)}</span></div>' for k,v in F)+'</div></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">En chiffres.*?</section>',lambda m:facts,s,count=1,flags=re.S); assert n==1
C=[(("Chant","Vocals"),"Sara Dallin, Siobhan Fahey, Keren Woodward"),(("Écrite par","Written by"),"Sara Dallin, Siobhan Fahey, Keren Woodward, Steve Jolley, Tony Swain"),(("Produite par","Produced by"),"Jolley &amp; Swain"),(("Label","Label"),"London Records"),(("Album","Album"),"Bananarama (1984)"),(("Clip","Video"),"Brian Simmons")]
cred='<section><h2>'+B("Crédits","Credits")+'</h2><dl class="credits">\n'+'\n'.join(f'<div><dt>{B(*k)}</dt><dd>{v}</dd></div>' for k,v in C)+'</dl></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">Crédits.*?</section>',lambda m:cred,s,count=1,flags=re.S); assert n==1
vid=('<section><h2>'+B("La vidéo","The video")+'</h2><p class="read">'+B("La version courte de cette histoire est sur notre TikTok.","The short version of this story is on our TikTok.")+'</p>\n'
'<div class="watch"><a href="https://www.tiktok.com/@cheetah_vinyl" target="_blank" rel="noopener">'+B("Voir sur TikTok","Watch on TikTok")+'</a></div>\n'
'<p class="src">Sources : '+' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>' for u,t in SRC)+'</p></section>')
s,n=re.subn(r'<section><h2><span data-l="fr">La vidéo.*?</section>',lambda m:vid,s,count=1,flags=re.S); assert n==1
open(SLUG+".html","w",encoding="utf-8").write(s)
import subprocess; print(subprocess.run("grep -o -i 'cheatham\\|saturday night\\|MCAT\\|Make Luv' %s.html | sort | uniq -c"%SLUG,shell=True,capture_output=True,text=True).stdout)

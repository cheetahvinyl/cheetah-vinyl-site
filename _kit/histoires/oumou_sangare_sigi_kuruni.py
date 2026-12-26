#!/usr/bin/env python3
# Page histoire Africa : Oumou Sangaré – Sigi Kuruni (1993). Modèle : oumou-sangare-diaraby-nene.html
import re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/../..")
SLUG="oumou-sangare-sigi-kuruni"; IMG="img-oumou-kosira.jpg"; OLD="oumou-sangare-diaraby-nene"
s=open(OLD+".html",encoding="utf-8").read()
def e(t): return t.replace("&","&amp;")
def B(fr,en=None):
    en=fr if en is None else en
    return f'<span data-l="fr">{e(fr)}</span><span data-l="en">{e(en)}</span>'
TITLE="Oumou Sangaré – Sigi Kuruni (1993), vinyl & story"
DESC="Sigi Kuruni (1993, World Circuit) : écrite par Oumou Sangaré, enregistrée à Berlin en décembre 1992 pour l’album Ko Sira, sorti au Mali sous le titre Bi Furu."
URL=f"https://cheetahvinyl.com/{SLUG}.html"
SRC=[("https://en.wikipedia.org/wiki/Ko_Sira","Wikipedia, Ko Sira"),
("https://www.allmusic.com/album/mw0000623814","AllMusic, Ko Sira"),
("https://mb.videolan.org/track/4199bcc7-d765-4969-b1be-8dd81ebbc0d5","MusicBrainz, crédits"),
("https://www.hollywoodbowl.com/musicdb/artists/4669/oumou-sangare","Hollywood Bowl, Oumou Sangaré"),
("https://www.encyclopedia.com/people/literature-and-arts/music-popular-and-jazz-biographies/oumou-sangare","Encyclopedia.com"),
("https://worldmusiccentral.org/oumou-sangares-ko-sira-brought-wassulu-power-to-the-world-stage/","World Music Central"),
("https://www.prestomusic.com/jazz/products/8680085--ko-sira","Presto Music, WCD36"),
("https://en.wikipedia.org/wiki/Oumou_Sangar%C3%A9","Wikipedia, Oumou Sangaré")]
s=s.replace(OLD,SLUG).replace("img-oumou.jpg",IMG)
s=re.sub(r"<title>.*?</title>",f"<title>{e(TITLE)}</title>",s,count=1,flags=re.S)
for prop in ['name="description"','property="og:title"','property="og:description"']:
    val=TITLE if 'title' in prop else DESC
    s,n=re.subn(r'(<meta '+re.escape(prop)+r' content=")[^"]*"',lambda m:m.group(1)+e(val)+'"',s,count=1); assert n==1,prop
art={"@context":"https://schema.org","@type":"Article","headline":"Oumou Sangaré – Sigi Kuruni (1993) : l’histoire du disque | cheetah vinyl","description":"Une chanson sur le mariage, écrite par Oumou Sangaré et enregistrée à Berlin en décembre 1992 pour l’album Ko Sira.","inLanguage":["fr","en"],"image":f"https://cheetahvinyl.com/{IMG}","url":URL,"datePublished":"2026-12-26","author":{"@type":"Organization","name":"cheetah vinyl","url":"https://cheetahvinyl.com/"},"publisher":{"@type":"Organization","name":"cheetah vinyl","logo":{"@type":"ImageObject","url":"https://cheetahvinyl.com/img-logo.png"}},"about":{"@type":"MusicRecording","name":"Sigi Kuruni","byArtist":{"@type":"Person","name":"Oumou Sangaré"},"datePublished":"1993"},"citation":[u for u,_ in SRC]}
q=lambda n,a:{"@type":"Question","name":n,"acceptedAnswer":{"@type":"Answer","text":a}}
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
q("Which album is Sigi Kuruni by Oumou Sangaré on?","It is the second track on Ko Sira, released in 1993 on World Circuit. In Mali the album first came out as Bi Furu."),
q("Who wrote Sigi Kuruni?","Oumou Sangaré wrote it, like every track on Ko Sira. The album was produced by Nick Gold and Massambou Welle Diallo."),
q("Where was Sigi Kuruni recorded?","In Berlin, Germany, in December 1992. AllMusic gives the studio as Lunar Park Studios."),
q("What is Sigi Kuruni about?","According to Wikipedia, the song is about the possibility that a new bride is mistreated in her marriage. The album title Ko Sira means “Marriage Today”."),
q("Is there a vinyl edition of Ko Sira?","We found the 1993 World Circuit CD (catalogue number WCD36) but no sourced original vinyl pressing of Ko Sira.")]}
ld=re.findall(r'<script type="application/ld\+json">.*?</script>',s,flags=re.S); assert len(ld)==2,len(ld)
s=s.replace(ld[0],'<script type="application/ld+json">'+json.dumps(art,ensure_ascii=False)+'</script>').replace(ld[1],'<script type="application/ld+json">'+json.dumps(faq,ensure_ascii=False)+'</script>')
hero=('<header class="hero st-hero"><div class="wrap">\n<div class="top"><a class="back" href="/#africa">← cheetah africa</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>\n'
'<div><div class="kicker">cheetah africa · Mali</div>\n<h1>Sigi Kuruni<br><em>Oumou Sangaré</em></h1>\n<div class="life"><p>Wassoulou, Mali</p></div>\n'
'<p class="lede">'+B("Elle a 24 ans. Elle écrit une chanson sur le mariage et part l’enregistrer à Berlin, en plein mois de décembre. L’album sortira sous deux noms.","She is 24. She writes a song about marriage and goes to record it in Berlin, in the middle of December. The album will come out under two names.")+'</p>'
'<div class="chips"><span class="chip hot">Berlin, 1992</span><span class="chip">Wassoulou</span><span class="chip">World Circuit · 1993</span></div></div>\n'
f'<div class="cover"><img fetchpriority="high" width="600" height="600" src="{IMG}" alt="Pochette de l’album Ko Sira d’Oumou Sangaré (1993)"></div>\n</div></header>')
s,n=re.subn(r'<header class="hero st-hero">.*?</header>',lambda m:hero,s,count=1,flags=re.S); assert n==1
def row(dt,dd,w=False): return f'<div{" class=\"w\"" if w else ""}><dt>{B(*dt)}</dt><dd>{B(*dd)}</dd></div>'
bref=('<section id="enbref" class="bref"><h2>'+B("En bref","Quick facts")+'</h2><div class="bref-card"><p class="bref-lead">'
+B("« Sigi Kuruni » est le deuxième titre de Ko Sira, l’album qu’Oumou Sangaré enregistre à Berlin en décembre 1992 et que World Circuit publie en 1993.","“Sigi Kuruni” is the second track on Ko Sira, the album Oumou Sangaré records in Berlin in December 1992 and World Circuit releases in 1993.")
+'</p><div class="bref-stats"><div><b>1993</b><span>'+B("Sortie · World Circuit","Released · World Circuit")+'</span></div><div><b>'+B("24 ans","24")+'</b><span>'+B("Son âge au studio","Her age in the studio")+'</span></div><div><b>8</b><span>'+B("Titres, tous écrits par elle","Tracks, all written by her")+'</span></div></div><dl class="bref-list">'
+row(("Artiste","Artist"),("Oumou Sangaré (Bamako, née en 1968)","Oumou Sangaré (Bamako, born 1968)"))
+row(("Album","Album"),("Ko Sira (au Mali : Bi Furu)","Ko Sira (in Mali: Bi Furu)"))
+row(("Écrite par","Written by"),("Oumou Sangaré",))
+row(("Production","Producers"),("Nick Gold, Massambou Welle Diallo",))
+row(("Enregistrée","Recorded"),("Berlin, décembre 1992 (Lunar Park Studios selon AllMusic)","Berlin, December 1992 (Lunar Park Studios per AllMusic)"))
+row(("Genre","Genre"),("Wassoulou",))
+row(("Durée","Length"),("Environ 6:08","About 6:08"))
+row(("Récompense","Award"),("Ko Sira, album world music européen de l’année 1993","Ko Sira, European World Music Album of the Year 1993"))
+row(("Disque","Record"),("CD World Circuit WCD36 (mai 1993, selon Presto Music) · nous n’avons trouvé aucun pressage vinyle d’origine","World Circuit CD WCD36 (May 1993, per Presto Music) · we found no original vinyl pressing"),True)
+'</dl></div></section>')
s,n=re.subn(r'<section id="enbref"[^>]*>.*?</section>',lambda m:bref,s,count=1,flags=re.S); assert n==1
P=lambda fr,en,c="": f'<p{" class=\"%s\""%c if c else ""}>{B(fr,en)}</p>'
def Praw(fr,en,c=""): return f'<p{" class=\"%s\""%c if c else ""}><span data-l="fr">{fr}</span><span data-l="en">{en}</span></p>'
H=lambda fr,en: f'<h3>{B(fr,en)}</h3>'
def tbl(head,rows):
    return '<table class="tbl"><thead><tr>'+''.join(f'<th>{B(*h)}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{B(*c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
R=[]
R.append(Praw("Berlin, décembre 1992. Le Mali est à plus de 4 000 kilomètres. Dans un studio de la ville, une chanteuse de 24 ans enregistre huit chansons qu’elle a toutes écrites. Elle s’appelle <strong>Oumou Sangaré</strong>. La deuxième s’intitule <strong>« Sigi Kuruni »</strong>.",
"Berlin, December 1992. Mali is more than 4,000 kilometres away. In a studio in the city, a 24-year-old singer records eight songs, all written by her. Her name is <strong>Oumou Sangaré</strong>. The second one is called <strong>“Sigi Kuruni.”</strong>","drop"))
R.append(P("Trois ans plus tôt, sa première cassette a fait d’elle une vedette en Afrique de l’Ouest. Avec ce deuxième album, elle doit montrer que ce succès n’était pas un hasard, et elle le fait en chantant le mariage du point de vue des femmes. Cette page raconte où et avec qui la chanson a été enregistrée, ce qu’elle dit, et pourquoi le même disque porte deux titres.",
"Three years earlier, her first cassette made her a star in West Africa. With this second album, she has to show that this success was no accident, and she does it by singing about marriage from the women’s point of view. This page tells where and with whom the song was recorded, what it says, and why the same record has two titles.","nut"))
R.append(H("Après Moussolou","After Moussolou"))
R.append(Praw("Oumou Sangaré naît à Bamako le 25 février 1968. Ses parents viennent du Wassoulou, une région du sud du Mali. En 1989, elle enregistre à Abidjan sa première cassette, <em>Moussolou</em>, qui se vend à plus de 200 000 exemplaires. Le label anglais World Circuit la publie ensuite hors d’Afrique. <a href=\"oumou-sangare-diaraby-nene.html\">Nous racontons cette histoire ici.</a>",
"Oumou Sangaré is born in Bamako on February 25, 1968. Her parents come from Wassoulou, a region in southern Mali. In 1989, she records her first cassette, <em>Moussolou</em>, in Abidjan; it sells more than 200,000 copies. The English label World Circuit then releases it outside Africa. <a href=\"oumou-sangare-diaraby-nene.html\">We tell that story here.</a>"))
R.append(P("Sa musique porte le nom de sa région : le wassoulou. On y entend le djembé et le kamalengoni, une harpe dont le nom veut dire « harpe des jeunes ».",
"Her music carries the name of her region: wassoulou. You hear the djembe and the kamalengoni, a harp whose name means “young man’s harp.”"))
R.append(H("Berlin, décembre 1992","Berlin, December 1992"))
R.append(P("Pour le deuxième album, tout le groupe part à Berlin. AllMusic donne le nom du studio, Lunar Park Studios, et la date, décembre 1992. Deux hommes produisent le disque : Nick Gold, de World Circuit, et Massambou Welle Diallo, qui écrit aussi les arrangements et joue des percussions. L’ingénieur du son est John Hadden.",
"For the second album, the whole band travels to Berlin. AllMusic gives the name of the studio, Lunar Park Studios, and the date, December 1992. Two men produce the record: Nick Gold, of World Circuit, and Massambou Welle Diallo, who also writes the arrangements and plays percussion. The recording engineer is John Hadden."))
R.append(P("Nous ne savons pas pourquoi Berlin a été choisi : les sources consultées ne le disent pas.",
"We do not know why Berlin was chosen: the sources we read do not say."))
R.append(H("Un groupe plus grand","A bigger band"))
R.append(P("Sur ce disque, Oumou Sangaré est entourée de plus de musiciens que sur le premier. Voici ceux que les crédits de MusicBrainz donnent pour « Sigi Kuruni ».",
"On this record, Oumou Sangaré has more musicians around her than on the first one. Here are the players listed in the MusicBrainz credits for “Sigi Kuruni.”"))
R.append(tbl([("Musicien","Musician"),("Rôle","Role")],[
[("Oumou Sangaré",),("Chant","Lead vocals")],
[("Nabintou Diakité, Alima Touré",),("Chœurs","Backing vocals")],
[("Boubacar Diallo",),("Guitare","Guitar")],
[("Aliou Traoré",),("Violon","Violin")],
[("Brehima Diakité",),("Kora (selon les crédits)","Kora (as credited)")],
[("Alou Ouattara",),("Basse","Bass")],
[("Ibrahima Sarr",),("Djembé","Djembe")],
[("Massambou Welle Diallo",),("Percussions, arrangements","Percussion, arrangements")],
[("Colin Bass, Eddie Parker, Nana Tsiboe",),("Invités : basse, flûte, percussions","Guests: bass, flute, percussion")]]))
R.append(H("Ce que dit la chanson","What the song says"))
R.append(Praw("Le titre de l’album, <em>Ko Sira</em>, veut dire « le mariage aujourd’hui ». C’est le sujet du disque. Selon Wikipedia, « Sigi Kuruni » parle de ce qu’une jeune mariée peut subir quand elle arrive dans son nouveau foyer. Oumou Sangaré chante depuis ses débuts la vie des femmes de son pays, et elle l’explique simplement :",
"The album title, <em>Ko Sira</em>, means “marriage today.” That is the subject of the record. According to Wikipedia, “Sigi Kuruni” is about what a new bride may endure when she arrives in her new home. Since her beginnings, Oumou Sangaré has sung about the lives of women in her country, and she explains it simply:"))
R.append('<blockquote class="q">'+B("« Alors je chante sa cause. »","“So I sing her cause.”")+'<cite>'+B("Oumou Sangaré, citée par Encyclopedia.com","Oumou Sangaré, quoted by Encyclopedia.com")+'</cite></blockquote>')
R.append(P("Nous n’avons pas trouvé de traduction fiable du titre ni des paroles. Nous ne les inventons pas.",
"We did not find a reliable translation of the title or the lyrics. We do not make one up."))
R.append(H("Un album, deux titres","One album, two titles"))
R.append(Praw("Au Mali, le disque sort d’abord sous le titre <em>Bi Furu</em>, le nom de sa sixième chanson. Dans le reste du monde, World Circuit le publie en 1993 sous le titre <em>Ko Sira</em>. « Sigi Kuruni » y occupe la deuxième place et dure un peu plus de six minutes.",
"In Mali, the record first comes out as <em>Bi Furu</em>, the name of its sixth song. In the rest of the world, World Circuit releases it in 1993 as <em>Ko Sira</em>. “Sigi Kuruni” is the second track and runs a little over six minutes."))
R.append(P("L’album contient aussi « Saa Magni ». Oumou Sangaré y rend hommage à Amadou Ba Guindo, l’arrangeur de sa première cassette, disparu.",
"The album also includes “Saa Magni.” In it, Oumou Sangaré pays tribute to Amadou Ba Guindo, the late arranger of her first cassette."))
R.append(H("L’accueil","The reception"))
R.append(Praw("En Europe, <em>Ko Sira</em> reste plusieurs mois dans les classements de musiques du monde. Il est élu <strong>album world music européen de l’année 1993</strong>. Le critique américain Robert Christgau lui donne la note B+. En 1994, Oumou Sangaré part en tournée aux États-Unis avec le plateau Africa Fête et chante à Central Park, à New York.",
"In Europe, <em>Ko Sira</em> stays on the world music charts for several months. It is voted <strong>European World Music Album of the Year for 1993</strong>. The American critic Robert Christgau gives it a B+. In 1994, Oumou Sangaré tours the United States with the Africa Fête package and sings in Central Park, New York."))
R.append(H("Le disque en vinyle","The record on vinyl"))
R.append(Praw("Nous avons trouvé le CD de 1993 : World Circuit, référence WCD36, daté du 7 mai 1993 par Presto Music. Nous n’avons trouvé aucune source sûre pour un pressage vinyle d’origine de <em>Ko Sira</em>, donc nous n’en donnons pas. Le premier album, <em>Moussolou</em>, existe lui en vinyle chez World Circuit depuis 2016 (WCV021).",
"We found the 1993 CD: World Circuit, catalogue number WCD36, dated 7 May 1993 by Presto Music. We found no reliable source for an original vinyl pressing of <em>Ko Sira</em>, so we do not list one. The first album, <em>Moussolou</em>, has been available on vinyl from World Circuit since 2016 (WCV021)."))
R.append(H("Ce qui reste","What remains"))
R.append(Praw("Trois ans plus tard, en 1996, Oumou Sangaré publie <em>Worotan</em>. Elle continue depuis : son album <em>Timbuktu</em> date de 2022. « Sigi Kuruni » appartient au disque qui a confirmé sa place. <strong>Elle avait 24 ans, et elle chantait déjà pour celles qu’on n’écoutait pas.</strong>",
"Three years later, in 1996, Oumou Sangaré releases <em>Worotan</em>. She has kept going ever since: her album <em>Timbuktu</em> dates from 2022. “Sigi Kuruni” belongs to the record that confirmed her place. <strong>She was 24, and she was already singing for the women nobody listened to.</strong>"))
R.append('<p class="more"><span data-l="fr"><a href="oumou-sangare-yayoroba.html" style="color:var(--rust);font-weight:700">Oumou Sangaré avant sa première cassette : Yayoroba →</a></span><span data-l="en"><a href="oumou-sangare-yayoroba.html" style="color:var(--rust);font-weight:700">Oumou Sangaré before her first cassette: Yayoroba →</a></span></p>')
recit='<section id="recit"><h2>'+B("Une chanson du Wassoulou enregistrée à Berlin","A Wassoulou song recorded in Berlin")+'</h2><div class="read feature">'+''.join(R)+'</div></section>'
s,n=re.subn(r'<section id="recit">.*?</div></section>',lambda m:recit,s,count=1,flags=re.S); assert n==1
s,n=re.subn(r'<section class="vtop".*?</section>\s*','',s,count=1,flags=re.S)
T=[("1968","Naissance d’Oumou Sangaré à Bamako (25 février).","Oumou Sangaré is born in Bamako (February 25)."),
("1989","Elle enregistre <em>Moussolou</em> à Abidjan.","She records <em>Moussolou</em> in Abidjan."),
("1991","World Circuit publie <em>Moussolou</em> hors d’Afrique.","World Circuit releases <em>Moussolou</em> outside Africa."),
("Déc. 1992","Enregistrement de <em>Ko Sira</em> à Berlin.","<em>Ko Sira</em> is recorded in Berlin."),
("1993","Sortie de l’album : <em>Bi Furu</em> au Mali, <em>Ko Sira</em> chez World Circuit.","The album is released: <em>Bi Furu</em> in Mali, <em>Ko Sira</em> on World Circuit."),
("1993","<em>Ko Sira</em> est élu album world music européen de l’année.","<em>Ko Sira</em> is voted European World Music Album of the Year."),
("1994","Tournée américaine avec Africa Fête ; concert à Central Park.","US tour with Africa Fête; concert in Central Park."),
("1996","Troisième album, <em>Worotan</em>.","Third album, <em>Worotan</em>."),
("2022","Album <em>Timbuktu</em>.","Album <em>Timbuktu</em>.")]
rep='<section id="reperes"><h2>'+B("Repères","Timeline")+'</h2><ul class="time read">'+''.join(f'<li><span class="when">{w}</span><span data-l="fr">{f}</span><span data-l="en">{g}</span></li>' for w,f,g in T)+'</ul></section>'
s,n=re.subn(r'<section id="reperes">.*?</section>',lambda m:rep,s,count=1,flags=re.S); assert n==1
F=[(("1993",),("sortie de l’album","album release")),(("24 ans","24"),("son âge à l’enregistrement","her age at the recording")),(("8",),("titres, tous écrits par elle","tracks, all written by her")),(("6:08",),("la durée de la chanson","length of the song")),(("2",),("titres pour un même album","titles for the same album")),(("N°2","No. 2"),("sa place sur le disque","its place on the record"))]
facts='<section><h2>'+B("En chiffres","By the numbers")+'</h2><div class="facts">\n'+'\n'.join(f'<div class="fact"><b>{B(*k)}</b><span>{B(*v)}</span></div>' for k,v in F)+'</div></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">En chiffres.*?</section>',lambda m:facts,s,count=1,flags=re.S); assert n==1
C=[(("Chant","Lead vocals"),"Oumou Sangaré"),(("Chœurs","Backing vocals"),"Nabintou Diakité, Alima Touré"),(("Écrite par","Written by"),"Oumou Sangaré"),(("Arrangements","Arrangements"),"Massambou Welle Diallo"),(("Produite par","Produced by"),"Nick Gold, Massambou Welle Diallo"),(("Prise de son","Recording engineer"),"John Hadden"),(("Label","Label"),"World Circuit (1993)"),(("Album","Album"),"Ko Sira / Bi Furu")]
cred='<section><h2>'+B("Crédits","Credits")+'</h2><dl class="credits">\n'+'\n'.join(f'<div><dt>{B(*k)}</dt><dd>{v}</dd></div>' for k,v in C)+'</dl></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">Crédits.*?</section>',lambda m:cred,s,count=1,flags=re.S); assert n==1
vid=('<section><h2>'+B("La vidéo","The video")+'</h2><p class="read">'+B("La version courte de cette histoire est sur notre TikTok.","The short version of this story is on our TikTok.")+'</p>\n'
'<div class="watch"><a href="https://www.tiktok.com/@cheetah_vinyl_africa" target="_blank" rel="noopener">'+B("Voir sur TikTok","Watch on TikTok")+'</a></div>\n'
'<p class="src">Sources : '+' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>' for u,t in SRC)+'</p></section>')
s,n=re.subn(r'<section><h2><span data-l="fr">La vidéo</span>.*?</section>',lambda m:vid,s,count=1,flags=re.S); assert n==1
if 'id="tbl-css"' not in s:
    css=re.search(r'<style id="tbl-css">.*?</style>',open("oliver-cheatham-get-down-saturday-night.html",encoding="utf-8").read(),flags=re.S).group(0)
    s=s.replace('<section id="enbref"',css+'<section id="enbref"',1)
open(SLUG+".html","w",encoding="utf-8").write(s)
import subprocess; print(subprocess.run("grep -o -i 'diaraby\\|JBZ\\|Beyonc[ée]\\|boîte à rythmes\\|drum machine\\|WCV021' %s.html | sort | uniq -c"%SLUG,shell=True,capture_output=True,text=True).stdout)

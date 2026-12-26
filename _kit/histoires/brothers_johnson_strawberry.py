#!/usr/bin/env python3
# Page histoire : The Brothers Johnson – Strawberry Letter 23 (1977). Modèle : page Oliver Cheatham.
import re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/../..")
SLUG="brothers-johnson-strawberry-letter-23"; IMG="img-bj-sl23.jpg"
s=open("oliver-cheatham-get-down-saturday-night.html",encoding="utf-8").read()
def e(t): return t.replace("&","&amp;")
def B(fr,en=None): 
    en=fr if en is None else en
    return f'<span data-l="fr">{e(fr)}</span><span data-l="en">{e(en)}</span>'
TITLE="The Brothers Johnson – Strawberry Letter 23 (1977), vinyl & story"
DESC="Strawberry Letter 23 (1977, A&M) : écrite par Shuggie Otis à 17 ans, produite par Quincy Jones, n°1 R&B, et un maxi vinyle rouge parfumé à la fraise."
URL=f"https://cheetahvinyl.com/{SLUG}.html"
SRC=[("https://en.wikipedia.org/wiki/Strawberry_Letter_23","Wikipedia, Strawberry Letter 23"),
("https://en.wikipedia.org/wiki/Right_on_Time_(Brothers_Johnson_album)","Wikipedia, Right on Time"),
("https://en.wikipedia.org/wiki/The_Brothers_Johnson","Wikipedia, The Brothers Johnson"),
("https://www.udiscovermusic.com/stories/brothers-johnson-strawberry-letter-23-song/","uDiscover Music"),
("https://www.songfacts.com/facts/the-brothers-johnson/strawberry-letter-23","Songfacts"),
("https://soultracks.com/strawberry_letter_23-htm/","SoulTracks"),
("https://mail.45worlds.com/12single/record/sp12003","45worlds, A&M SP-12003"),
("https://www.classic45s.com/products/strawberry-letter-26","Classic 45s, A&M 1949"),
("https://onamrecords.com/artists/brothers-johnson/discography/united-states/a-m-records/sp-4644","On A&M Records, SP 4644"),
("https://www.allmusic.com/album/release/right-on-time-mr0000274847","AllMusic, Right on Time")]
# ---------- head
s=s.replace("oliver-cheatham-get-down-saturday-night",SLUG).replace("img-che.jpg",IMG)
s=re.sub(r"<title>.*?</title>",f"<title>{e(TITLE)}</title>",s,count=1,flags=re.S)
s=re.sub(r'(<meta name="description" content=")[^"]*"',lambda m:m.group(1)+e(DESC)+'"',s,count=1)
s=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+e(TITLE)+'"',s,count=1)
s=re.sub(r'(<meta property="og:description" content=")[^"]*"',lambda m:m.group(1)+e(DESC)+'"',s,count=1)
art={"@context":"https://schema.org","@type":"Article","headline":"The Brothers Johnson – Strawberry Letter 23 (1977) : l’histoire du disque | cheetah vinyl","description":"Une chanson écrite par Shuggie Otis à 17 ans, reprise par deux frères de Los Angeles et produite par Quincy Jones : n°1 R&B en 1977.","inLanguage":["fr","en"],"image":f"https://cheetahvinyl.com/{IMG}","url":URL,"datePublished":"2026-12-26","author":{"@type":"Organization","name":"cheetah vinyl","url":"https://cheetahvinyl.com/"},"publisher":{"@type":"Organization","name":"cheetah vinyl","logo":{"@type":"ImageObject","url":"https://cheetahvinyl.com/img-logo.png"}},"about":{"@type":"MusicRecording","name":"Strawberry Letter 23","byArtist":{"@type":"MusicGroup","name":"The Brothers Johnson"},"datePublished":"1977"},"citation":[u for u,_ in SRC]}
q=lambda n,a:{"@type":"Question","name":n,"acceptedAnswer":{"@type":"Answer","text":a}}
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
q("When was Strawberry Letter 23 by the Brothers Johnson released?","In 1977 on A&M Records, on the album Right on Time (released May 10, 1977) and then as a single."),
q("Who wrote Strawberry Letter 23?","Shuggie Otis wrote it and first released it on his 1971 album Freedom Flight. The Brothers Johnson version was produced by Quincy Jones."),
q("Who plays the guitar solo on the Brothers Johnson version?","Studio guitarist Lee Ritenour, who recreated the solo from Shuggie Otis's original."),
q("Which vinyl versions of Strawberry Letter 23 exist?","A 7-inch single with a 3:39 edit, the 4:58 album version on Right on Time (A&M SP 4644) and a US 12-inch “Disco Version” on red vinyl (A&M SP-12003) of about five minutes."),
q("How high did Strawberry Letter 23 chart?","No. 1 on the US R&B chart and No. 5 on the Billboard Hot 100 in 1977, No. 2 in New Zealand, No. 8 in Canada and No. 35 in the UK.")]}
ld=re.findall(r'<script type="application/ld\+json">.*?</script>',s,flags=re.S)
assert len(ld)==2
s=s.replace(ld[0],'<script type="application/ld+json">'+json.dumps(art,ensure_ascii=False)+'</script>').replace(ld[1],'<script type="application/ld+json">'+json.dumps(faq,ensure_ascii=False)+'</script>')
# ---------- hero
hero=('<header class="hero st-hero"><div class="wrap">\n<div class="top"><a class="back" href="/">← cheetah vinyl</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>\n'
'<div><div class="kicker">'+B("Un disque, une histoire","One record, one story")+' · 1977</div>\n<h1>Strawberry Letter 23<br><em>The Brothers Johnson</em></h1>\n'
'<p class="lede">'+B("Un garçon de 17 ans écrit une chanson d’amour en forme de lettre. Six ans plus tard, deux frères de Los Angeles et Quincy Jones en font un n°1 R&B.","A 17-year-old writes a love song shaped like a letter. Six years later, two brothers from Los Angeles and Quincy Jones turn it into an R&B No. 1.")+'</p>'
'<div class="chips"><span class="chip hot">'+B("N°1 R&B US","No. 1 US R&B")+'</span><span class="chip">A&amp;M · 1977</span><span class="chip">'+B("N°5 Hot 100","No. 5 Hot 100")+'</span></div></div>\n'
f'<div class="cover"><img fetchpriority="high" width="600" height="600" src="{IMG}" alt="Pochette de l’album Right on Time des Brothers Johnson (1977)"></div>\n</div></header>')
s,n=re.subn(r'<header class="hero st-hero">.*?</header>',lambda m:hero,s,count=1,flags=re.S); assert n==1
# ---------- en bref
def row(dt,dd,w=False): return f'<div{" class=\"w\"" if w else ""}><dt>{B(*dt)}</dt><dd>{B(*dd)}</dd></div>'
bref=('<section id="enbref" class="bref"><h2>'+B("En bref","Quick facts")+'</h2><div class="bref-card"><p class="bref-lead">'
+B("Une chanson de Shuggie Otis (1971) reprise en 1977 par les Brothers Johnson chez A&M, produite par Quincy Jones : n°1 R&B et n°5 du Hot 100 aux États-Unis.","A Shuggie Otis song (1971) covered in 1977 by the Brothers Johnson on A&M, produced by Quincy Jones: No. 1 R&B and No. 5 on the Hot 100 in the US.")
+'</p><div class="bref-stats"><div><b>1977</b><span>'+B("Sortie · A&M","Released · A&M")+'</span></div><div><b>N°1</b><span>'+B("R&B US · août 1977","US R&B · August 1977")+'</span></div><div><b>17</b><span>'+B("L’âge de l’auteur","The writer’s age")+'</span></div></div><dl class="bref-list">'
+row(("Artiste","Artist"),("The Brothers Johnson (George et Louis Johnson, Los Angeles)","The Brothers Johnson (George and Louis Johnson, Los Angeles)"))
+row(("Album","Album"),("Right on Time (A&M SP 4644, 10 mai 1977)","Right on Time (A&M SP 4644, May 10, 1977)"))
+row(("Écrite par","Written by"),("Shuggie Otis (version d’origine : Freedom Flight, 1971)","Shuggie Otis (original version: Freedom Flight, 1971)"))
+row(("Production","Producer"),("Quincy Jones",))
+row(("Studio","Studio"),("A&M, Studio B, Hollywood (album : 1er février – 21 mars 1977)","A&M, Studio B, Hollywood (album: February 1 – March 21, 1977)"))
+row(("Classements 1977","1977 charts"),("N°1 R&B US · N°5 Hot 100 · N°35 UK","No. 1 US R&B · No. 5 Hot 100 · No. 35 UK"))
+row(("Trois durées","Three lengths"),("45 tours 3:39 · album 4:58 · maxi 12 pouces environ 5 minutes","7-inch single 3:39 · album 4:58 · 12-inch about five minutes"),True)
+row(("Solo de guitare","Guitar solo"),("Lee Ritenour",))
+row(("Certification","Certification"),("Disque d’or aux États-Unis (19 octobre 1977)","Gold in the US (October 19, 1977)"))
+row(("Vinyle","Vinyl"),("Maxi 12 pouces américain, A&M SP-12003, 1977, « Disco Version », vinyle rouge, face B « Get the Funk Out Ma Face » (selon 45worlds) · 45 tours A&M 1949, 3:39 (selon Classic 45s)","US 12-inch, A&M SP-12003, 1977, “Disco Version”, red vinyl, B-side “Get the Funk Out Ma Face” (per 45worlds) · 7-inch A&M 1949, 3:39 (per Classic 45s)"),True)
+'</dl></div></section>')
s,n=re.subn(r'<section id="enbref" class="bref">.*?</section>',lambda m:bref,s,count=1,flags=re.S); assert n==1
# ---------- récit
P=lambda fr,en,c="": f'<p{" class=\"%s\""%c if c else ""}>{B(fr,en)}</p>'
def Praw(fr,en,c=""): return f'<p{" class=\"%s\""%c if c else ""}><span data-l="fr">{fr}</span><span data-l="en">{en}</span></p>'
H=lambda fr,en: f'<h3>{B(fr,en)}</h3>'
def tbl(head,rows):
    return '<table class="tbl"><thead><tr>'+''.join(f'<th>{B(*h)}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{B(*c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
R=[]
R.append(Praw("Le maxi américain porte la référence A&amp;M SP-12003. Sur l’étiquette, on lit « Disco Version ». Quand on le sort de sa pochette, le vinyle est rouge. À sa sortie, il sentait la fraise. C’est <strong>« Strawberry Letter 23 »</strong>, par les <strong>Brothers Johnson</strong>, en 1977. Cet été-là, la chanson est n°1 du classement R&amp;B américain.",
"The US 12-inch carries the catalog number A&amp;M SP-12003. The label says “Disco Version.” When you slide it out of its sleeve, the vinyl is red. When it came out, it smelled of strawberry. This is <strong>“Strawberry Letter 23”</strong> by the <strong>Brothers Johnson</strong>, in 1977. That summer, the song is No. 1 on the US R&amp;B chart.","drop"))
R.append(P("Beaucoup de gens pensent que c’est une chanson des Brothers Johnson. Elle a pourtant été écrite six ans plus tôt par un garçon de 17 ans, Shuggie Otis, et presque personne ne l’avait remarquée. Cette page raconte comment un disque passé de main en main dans une famille est arrivé jusqu’à Quincy Jones. Elle explique aussi pourquoi le titre dit 23 alors que le refrain dit 22.",
"Many people think this is a Brothers Johnson song. Yet it was written six years earlier by a 17-year-old, Shuggie Otis, and almost nobody had noticed it. This page tells how a record passed from hand to hand in one family reached Quincy Jones. It also explains why the title says 23 when the chorus says 22.","nut"))
R.append(H("Un garçon de 17 ans","A 17-year-old"))
R.append(Praw("Shuggie Otis naît à Los Angeles le 30 novembre 1953. Son vrai nom est Johnny Otis Jr. Son père, Johnny Otis, dirige un orchestre de rhythm and blues, et Shuggie y joue de la guitare dès le début de son adolescence. Il enregistre son premier album à 15 ans, en 1969.",
"Shuggie Otis is born in Los Angeles on November 30, 1953. His real name is Johnny Otis Jr. His father, Johnny Otis, leads a rhythm and blues band, and Shuggie plays guitar in it from his early teens. He records his first album at 15, in 1969."))
R.append(Praw("Selon Songfacts, il écrit « Strawberry Letter 23 » à 17 ans. La chanson sort en 1971 sur son album <em>Freedom Flight</em>, chez Epic. C’est son père qui produit le disque. La version de Shuggie est plus lente et plus douce que celle que tout le monde connaît.",
"According to Songfacts, he writes “Strawberry Letter 23” at 17. The song comes out in 1971 on his album <em>Freedom Flight</em>, on Epic. His father produces the record. Shuggie’s version is slower and gentler than the one everybody knows."))
R.append(H("Pourquoi 23, et pourquoi le refrain dit 22","Why 23, and why the chorus says 22"))
R.append(P("L’idée de la chanson est simple. Deux amoureux s’écrivent des lettres en musique. Le chanteur vient de recevoir la lettre numéro 22. La chanson qu’on écoute est sa réponse : c’est donc la lettre 23. Voilà pourquoi le refrain parle de la lettre 22 et jamais de la 23.",
"The idea of the song is simple. Two lovers write each other letters in music. The singer has just received letter number 22. The song we are hearing is his reply, so it is letter 23. That is why the chorus mentions letter 22 and never letter 23."))
R.append(P("Et la fraise ? Plusieurs sites racontent que la petite amie de Shuggie Otis lui écrivait sur du papier parfumé à la fraise. Lui dit le contraire. Dans une interview de 2013 citée par Songfacts, il explique que la chanson n’a rien à voir avec un parfum et qu’il imaginait une enveloppe rose. D’après lui, la légende vient du disque des Brothers Johnson, qui était rouge et sentait la fraise.",
"And the strawberry? Several sites say Shuggie Otis’s girlfriend wrote to him on strawberry-scented paper. He says otherwise. In a 2013 interview quoted by Songfacts, he explains that the song has nothing to do with a scent and that he pictured a pink envelope. In his view, the legend comes from the Brothers Johnson record, which was red and smelled of strawberry."))
R.append(H("Deux frères de Los Angeles","Two brothers from Los Angeles"))
R.append(P("George Johnson joue de la guitare et chante. Louis, son petit frère, joue de la basse. Encore à l’école, ils montent un groupe avec leur grand frère Tommy et leur cousin Alex Weir : Johnson Three Plus One. Le groupe accompagne Bobby Womack et les Supremes. Puis George et Louis rejoignent l’orchestre de Billy Preston, qu’ils quittent en 1973.",
"George Johnson plays guitar and sings. Louis, his younger brother, plays bass. While still at school, they form a band with their older brother Tommy and their cousin Alex Weir: Johnson Three Plus One. The band backs Bobby Womack and the Supremes. Then George and Louis join Billy Preston’s band, which they leave in 1973."))
R.append(Praw("Quincy Jones les engage pour son album <em>Mellow Madness</em>, en 1975, et y enregistre quatre de leurs chansons. L’année suivante, il produit leur premier album, <em>Look Out for #1</em>, qui devient disque de platine.",
"Quincy Jones hires them for his 1975 album <em>Mellow Madness</em> and records four of their songs on it. The following year he produces their first album, <em>Look Out for #1</em>, which goes platinum."))
R.append(H("Un disque passé de main en main","A record passed from hand to hand"))
R.append(Praw("Comment les deux frères découvrent-ils la chanson ? Trois sources racontent la même chose : George reçoit l’album <em>Freedom Flight</em> des mains d’une cousine de Shuggie Otis. Songfacts dit seulement que les frères connaissaient Otis. Les sources ne sont pas d’accord non plus sur celui qui propose la reprise : pour SoulTracks, c’est Louis.",
"How do the two brothers discover the song? Three sources tell the same story: George is given the album <em>Freedom Flight</em> by a cousin of Shuggie Otis. Songfacts only says the brothers knew Otis. The sources also disagree on who suggests the cover: for SoulTracks, it is Louis."))
R.append(Praw("Ce qui est sûr, c’est que les frères aiment cette chanson. Selon le <em>Billboard Book of No. 1 Rhythm &amp; Blues Hits</em>, Louis fait jouer la version de Shuggie Otis le jour de son mariage. Pendant la préparation du deuxième album, ils la font écouter à Quincy Jones. Il l’adore. Ce sera la seule reprise du disque.",
"What is certain is that the brothers love this song. According to <em>The Billboard Book of No. 1 Rhythm &amp; Blues Hits</em>, Louis has the Shuggie Otis version played on his wedding day. While preparing their second album, they play it for Quincy Jones. He loves it. It will be the only cover on the record."))
R.append(H("Studio B, Hollywood","Studio B, Hollywood"))
R.append(Praw("L’album <em>Right on Time</em> est enregistré du 1er février au 21 mars 1977 aux studios A&amp;M, à Hollywood, dans le Studio B. Quincy Jones produit. George chante. Le solo de guitare est confié à un musicien de studio, <strong>Lee Ritenour</strong>, qui rejoue le solo de la version d’origine.",
"The album <em>Right on Time</em> is recorded from February 1 to March 21, 1977 at A&amp;M Studios in Hollywood, in Studio B. Quincy Jones produces. George sings. The guitar solo goes to a session player, <strong>Lee Ritenour</strong>, who replays the solo from the original version."))
R.append(P("Nous n’avons pas trouvé la liste complète des musiciens de ce titre précis, ni le jour exact de son enregistrement. Les crédits de l’album citent entre autres le batteur Harvey Mason et le percussionniste Ralph MacDonald, sans dire sur quels morceaux ils jouent.",
"We did not find the full list of musicians for this particular track, or the exact day it was recorded. The album credits name, among others, drummer Harvey Mason and percussionist Ralph MacDonald, without saying which tracks they play on."))
R.append(H("L’été 1977","The summer of 1977"))
R.append(Praw("L’album sort le 10 mai 1977. Le single suit en juin. En août, « Strawberry Letter 23 » passe une semaine à la <strong>première place du classement R&amp;B</strong> américain. Elle monte aussi à la 5e place du Hot 100, le classement général.",
"The album comes out on May 10, 1977. The single follows in June. In August, “Strawberry Letter 23” spends one week at <strong>No. 1 on the US R&amp;B chart</strong>. It also climbs to No. 5 on the Hot 100, the main chart."))
R.append(tbl([("Pays","Country"),("Classement","Chart"),("Place","Peak")],[
[("États-Unis","United States"),("R&B","R&B"),("N°1","No. 1")],
[("États-Unis","United States"),("Hot 100","Hot 100"),("N°5","No. 5")],
[("Nouvelle-Zélande","New Zealand"),("Singles","Singles"),("N°2","No. 2")],
[("Canada","Canada"),("RPM","RPM"),("N°8","No. 8")],
[("Australie","Australia"),("Kent Music Report","Kent Music Report"),("N°25","No. 25")],
[("Pays-Bas","Netherlands"),("Single Top 100","Single Top 100"),("N°25","No. 25")],
[("Royaume-Uni","United Kingdom"),("Singles","Singles"),("N°35","No. 35")]]))
R.append(Praw("Le 19 octobre 1977, le single est certifié disque d’or aux États-Unis. L’album, lui, est disque de platine dès le mois d’août. Nous n’avons trouvé aucun classement pour la France ni pour la Suisse.",
"On October 19, 1977, the single is certified gold in the US. The album had gone platinum back in August. We found no chart position for France or Switzerland."))
R.append('<blockquote class="q">'+B("« Une chanson d’amour façon Star Wars. »","“A Star Wars love song.”")+'<cite>'+B("Louis Johnson, dans Blues & Soul, cité par Songfacts","Louis Johnson, in Blues & Soul, quoted by Songfacts")+'</cite></blockquote>')
R.append(P("Louis Johnson disait aussi que chacun pouvait comprendre la chanson comme il voulait.","Louis Johnson also said that listeners could take the song to mean whatever they wanted."))
R.append(H("Le disque en vinyle","The record on vinyl"))
R.append(Praw("La chanson existe en trois longueurs. Le 45 tours américain (A&amp;M 1949, selon Classic 45s) contient un montage de 3:39 ; d’après Wikipedia, sa face B est « Dancin’ and Prancin’ ». L’album <em>Right on Time</em> (A&amp;M SP 4644) donne la version complète de 4:58. Le maxi 12 pouces américain (A&amp;M SP-12003, 1977) porte la mention « Disco Version » et il est pressé en <strong>vinyle rouge</strong>, avec « Get the Funk Out Ma Face » en face B.",
"The song exists in three lengths. The US 7-inch single (A&amp;M 1949, per Classic 45s) holds a 3:39 edit; according to Wikipedia, its B-side is “Dancin’ and Prancin’.” The album <em>Right on Time</em> (A&amp;M SP 4644) has the full 4:58 version. The US 12-inch (A&amp;M SP-12003, 1977) is labeled “Disco Version” and pressed on <strong>red vinyl</strong>, with “Get the Funk Out Ma Face” on the B-side."))
R.append(tbl([("Format","Format"),("Durée","Length"),("Référence","Catalog number")],[
[("45 tours","7-inch single"),("3:39",),("A&M 1949",)],
[("Album","Album"),("4:58",),("A&M SP 4644",)],
[("Maxi 12 pouces","12-inch"),("5:04 ou 5:08","5:04 or 5:08"),("A&M SP-12003",)]]))
R.append(P("Pour le maxi, les sources ne donnent pas la même durée : 5:04 pour Wikipedia, 5:08 pour 45worlds. Le vinyle rouge est confirmé par 45worlds. Le parfum de fraise est rapporté par Wikipedia et par Shuggie Otis lui-même. Au Royaume-Uni, le 45 tours porte la référence A&M AMS 7297. Nous n’avons pas vérifié les prix actuels d’un pressage original.",
"For the 12-inch, sources give different lengths: 5:04 on Wikipedia, 5:08 on 45worlds. The red vinyl is confirmed by 45worlds. The strawberry scent is reported by Wikipedia and by Shuggie Otis himself. In the UK, the 7-inch carries the catalog number A&M AMS 7297. We did not check current prices for an original pressing."))
R.append(H("Ce qui reste","What remains"))
R.append(Praw("Quincy Jones est revenu à cette chanson. En 1991, il la produit de nouveau pour le jeune chanteur Tevin Campbell ; cette version monte à la 53e place aux États-Unis. Plus tard, Akon la reprend sur <em>Q: Soul Bossa Nostra</em>, un album d’hommage à Quincy Jones. En 1997, Quentin Tarantino place la version des Brothers Johnson dans son film <em>Jackie Brown</em>. Le site Pitchfork la classe 134e de sa liste des meilleures chansons des années 70.",
"Quincy Jones came back to this song. In 1991, he produces it again for the young singer Tevin Campbell; that version reaches No. 53 in the US. Later, Akon covers it on <em>Q: Soul Bossa Nostra</em>, a tribute album to Quincy Jones. In 1997, Quentin Tarantino uses the Brothers Johnson version in his film <em>Jackie Brown</em>. Pitchfork ranks it 134th on its list of the best songs of the 1970s."))
R.append(Praw("Le succès des deux frères a aussi ramené des auditeurs vers Shuggie Otis. Sa propre version est ressortie en 2001, avec la réédition de son album <em>Inspiration Information</em>. On lit parfois que des tubes plus récents ont samplé la chanson. Nous n’avons pas pu le vérifier, donc nous ne le reprenons pas ici. <strong>Shuggie Otis avait 17 ans quand il l’a écrite. On la chante encore.</strong>",
"The brothers’ hit also sent listeners back to Shuggie Otis. His own version came out again in 2001, with the reissue of his album <em>Inspiration Information</em>. You sometimes read that more recent hits sampled the song. We could not verify it, so we leave it out here. <strong>Shuggie Otis was 17 when he wrote it. People still sing it.</strong>"))
R.append('<p class="more"><span data-l="fr"><a href="brothers-johnson-stomp.html" style="color:var(--rust);font-weight:700">Les mêmes frères, trois ans plus tard : Stomp! →</a></span><span data-l="en"><a href="brothers-johnson-stomp.html" style="color:var(--rust);font-weight:700">The same brothers, three years later: Stomp! →</a></span></p>')
recit='<section id="recit"><h2>'+B("La lettre que tout le monde a lue","The letter everybody read")+'</h2><div class="read feature">'+''.join(R)+'</div></section>'
s,n=re.subn(r'<section id="recit">.*?</div></section>',lambda m:recit,s,count=1,flags=re.S); assert n==1
s,n=re.subn(r'<section class="vtop".*?</section>\s*','',s,count=1,flags=re.S)
# ---------- repères
T=[("1953","Naissance de Shuggie Otis à Los Angeles (30 novembre).","Shuggie Otis is born in Los Angeles (November 30)."),
("1969","Shuggie Otis enregistre son premier album à 15 ans.","Shuggie Otis records his first album at 15."),
("1971","« Strawberry Letter 23 » sort sur son album <em>Freedom Flight</em> (Epic).","“Strawberry Letter 23” comes out on his album <em>Freedom Flight</em> (Epic)."),
("1973","George et Louis Johnson quittent l’orchestre de Billy Preston.","George and Louis Johnson leave Billy Preston’s band."),
("1975","Quincy Jones les engage pour son album <em>Mellow Madness</em>.","Quincy Jones hires them for his album <em>Mellow Madness</em>."),
("1976","Premier album, <em>Look Out for #1</em>, disque de platine.","First album, <em>Look Out for #1</em>, goes platinum."),
("Févr.–mars 1977","Enregistrement de <em>Right on Time</em> aux studios A&amp;M, Hollywood.","<em>Right on Time</em> is recorded at A&amp;M Studios, Hollywood."),
("10 mai 1977","Sortie de l’album <em>Right on Time</em>.","The album <em>Right on Time</em> is released."),
("Juin 1977","Sortie du single « Strawberry Letter 23 ».","The single “Strawberry Letter 23” is released."),
("Août 1977","N°1 R&amp;B aux États-Unis pendant une semaine ; n°5 du Hot 100.","No. 1 on the US R&amp;B chart for one week; No. 5 on the Hot 100."),
("19 oct. 1977","Le single est certifié disque d’or aux États-Unis.","The single is certified gold in the US."),
("1991","Reprise par Tevin Campbell, produite par Quincy Jones.","Cover by Tevin Campbell, produced by Quincy Jones."),
("1997","La chanson est dans le film <em>Jackie Brown</em>.","The song is in the film <em>Jackie Brown</em>."),
("2001","La version de Shuggie Otis ressort avec <em>Inspiration Information</em>.","Shuggie Otis’s version comes out again with <em>Inspiration Information</em>.")]
rep='<section id="reperes"><h2>'+B("Repères","Timeline")+'</h2><ul class="time read">'+''.join(f'<li><span class="when">{w}</span><span data-l="fr">{f}</span><span data-l="en">{g}</span></li>' for w,f,g in T)+'</ul></section>'
s,n=re.subn(r'<section id="reperes">.*?</section>',lambda m:rep,s,count=1,flags=re.S); assert n==1
F=[("N°1",("R&B US, août 1977","US R&B, August 1977")),("N°5",("Hot 100 américain","US Hot 100")),("17 ans",("l’âge de Shuggie Otis quand il l’écrit","Shuggie Otis’s age when he wrote it")),("6 ans",("entre l’original et la reprise","between the original and the cover")),("3:39",("la durée du 45 tours","length of the 7-inch edit")),("Or",("le single, 19 octobre 1977","the single, October 19, 1977"))]
if True:
    Fen={"17 ans":"17","6 ans":"6 years","Or":"Gold","N°1":"No. 1","N°5":"No. 5"}
    facts='<section><h2>'+B("En chiffres","By the numbers")+'</h2><div class="facts">\n'+'\n'.join(f'<div class="fact"><b>{B(k,Fen.get(k,k))}</b><span>{B(*v)}</span></div>' for k,v in F)+'</div></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">En chiffres.*?</section>',lambda m:facts,s,count=1,flags=re.S); assert n==1
C=[(("Chant","Lead vocals"),"George Johnson"),(("Basse","Bass"),"Louis Johnson"),(("Solo de guitare","Guitar solo"),"Lee Ritenour"),(("Écrite par","Written by"),"Shuggie Otis"),(("Produite par","Produced by"),"Quincy Jones"),(("Label","Label"),"A&amp;M Records"),(("Album","Album"),"Right on Time (1977)"),(("Studio","Studio"),"A&amp;M Studios, Studio B, Hollywood")]
cred='<section><h2>'+B("Crédits","Credits")+'</h2><dl class="credits">\n'+'\n'.join(f'<div><dt>{B(*k)}</dt><dd>{v}</dd></div>' for k,v in C)+'</dl></section>'
s,n=re.subn(r'<section><h2><span data-l="fr">Crédits.*?</section>',lambda m:cred,s,count=1,flags=re.S); assert n==1
vid=('<section><h2>'+B("La vidéo","The video")+'</h2><p class="read">'+B("La version courte de cette histoire est sur notre TikTok.","The short version of this story is on our TikTok.")+'</p>\n'
'<div class="watch"><a href="https://www.tiktok.com/@cheetah_vinyl" target="_blank" rel="noopener">'+B("Voir sur TikTok","Watch on TikTok")+'</a></div>\n'
'<p class="src">Sources : '+' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>' for u,t in SRC)+'</p></section>')
s,n=re.subn(r'<section><h2><span data-l="fr">La vidéo.*?</section>',lambda m:vid,s,count=1,flags=re.S); assert n==1
open(SLUG+".html","w",encoding="utf-8").write(s)
import subprocess; print(subprocess.run("grep -o -i 'cheatham\\|saturday\\|MCAT\\|Make Luv' %s.html | sort | uniq -c"%SLUG,shell=True,capture_output=True,text=True).stdout)

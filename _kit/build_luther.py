#!/usr/bin/env python3
"""Construit luther-vandross.html (page Créateur) sur le gabarit de babyface.html."""
import re, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
T = open("babyface.html", encoding="utf-8").read()
NB = " "

def g(t):  # guillemets français avec espaces insécables
    return f"«{NB}{t}{NB}»"

def b(fr, en):
    return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'

SLUG = "luther-vandross"
TITLE_FR = "Luther Vandross : la voix derrière les voix"
DESC = ("Portrait de Luther Vandross : dix ans de chœurs pour Bowie, Chic et la pub, "
        "Never Too Much produit lui-même, Aretha et Dionne, puis Dance with My Father.")
IMG = "img-lvn.jpg"

SOURCES = [
    ("Wikipedia, Luther Vandross", "https://en.wikipedia.org/wiki/Luther_Vandross"),
    ("Wikipedia, Never Too Much (album)", "https://en.wikipedia.org/wiki/Never_Too_Much_(album)"),
    ("Encyclopedia.com", "https://encyclopedia.com/education/news-wires-white-papers-and-books/vandross-luthur"),
    ("NPR, 50 Great Voices (2010)", "https://www.npr.org/2010/11/29/131665902/luther-vandross-the-velvet-voice"),
    ("NPR, Dawn Porter (2024)", "https://www.npr.org/transcripts/nx-s1-4768109"),
    ("Rolling Stone, Luther: Never Too Much", "https://www.rollingstone.com/tv-movies/tv-movie-features/luther-vandross-doc-review-1235152797"),
    ("Rolling Stone, A House Is Not a Home", "https://www.rollingstone.com/music/music-news/luther-vandross-house-is-not-a-home-dionne-warwick-naacp-image-awards-715970/"),
    ("Far Out, Bowie et Vandross", "https://faroutmagazine.co.uk/luther-vandross-david-bowie-young-americans/"),
    ("American Songwriter", "https://americansongwriter.com/luther-vandross-first-pop-hit-in-1981-brought-him-out-of-the-background-for-good/"),
    ("The Saturday Evening Post", "https://www.saturdayeveningpost.com/2021/07/40-years-ago-luther-vandross-makes-his-solo-debut/"),
    ("The Katz Tapes (entretien, 1995)", "https://thekatztapes.library.northeastern.edu/luther-vandross"),
    ("Songfacts, Dance with My Father", "https://www.songfacts.com/facts/luther-vandross/dance-with-my-father"),
    ("NPR, 2 juillet 2005", "https://npr.org/2005/07/02/4727455/luther-vandross-r-b-legend-dies-at-54"),
    ("@luthervandross, Soul Train (Instagram)", "https://www.instagram.com/reel/DPj3YB1EnlB/"),
    ("Interview filmée (Instagram)", "https://www.instagram.com/reel/DUlGgVDiGLg/"),
]

# ---------------------------------------------------------------- récit
P = []
def h3(fr, en): P.append(f"<h3>{b(fr, en)}</h3>")
def p(fr, en, cls=""):
    c = f' class="{cls}"' if cls else ""
    P.append(f"<p{c}>{b(fr, en)}</p>")

p(f"Philadelphie, été 1974. Au studio Sigma Sound, David Bowie enregistre l’album qui deviendra <em>Young Americans</em>. Un jeune New-Yorkais de 23 ans n’est même pas prévu sur la feuille de séance. Il accompagne une amie choriste, Robin Clark, la femme du guitariste Carlos Alomar. Entre deux prises, il se met à chanter des idées de chœurs. Bowie tend l’oreille, et l’engage. Bientôt, le jeune homme arrange les voix de l’album. Il s’appelle <strong>Luther Vandross</strong>.",
  f"Philadelphia, summer 1974. At Sigma Sound, David Bowie is recording the album that will become <em>Young Americans</em>. A 23-year-old New Yorker isn’t even on the session sheet. He has come along with a singer friend, Robin Clark, the wife of guitarist Carlos Alomar. Between takes he starts singing ideas for the backing vocals. Bowie listens, and hires him. Soon the young man is arranging the album’s voices. His name is <strong>Luther Vandross</strong>.", "drop")
# nut graph
P.append('<p class="nut">' + b(
  f"Pendant près de dix ans, Luther Vandross a été la voix qu’on entend sans la voir : derrière Bowie, derrière Chic, dans les publicités de la radio américaine. Quand il passe enfin devant, à trente ans, il impose une idée qui fera son style : un chanteur doit aussi être l’architecte de sa chanson. Il écrit, il arrange, il produit, il choisit chaque voix. C’est cette exigence, plus encore que son timbre de velours, qui fait de lui l’une des grandes voix de la soul.",
  f"For almost ten years Luther Vandross was the voice you hear without seeing: behind Bowie, behind Chic, in American radio commercials. When he finally steps out front, at thirty, he imposes the idea that will define him: a singer must also be the architect of his song. He writes, arranges, produces and chooses every voice. That standard, even more than his velvet tone, is what makes him one of the great voices of soul.") + "</p>")

h3("Le garçon qui écoutait les chœurs", "The boy who listened to the backing vocals")
p(f"Il naît le 20 avril 1951 à Manhattan et grandit dans les tours des Alfred E. Smith Houses, dans le Lower East Side. Vers trois ans, il joue déjà du piano d’oreille. Ses sœurs l’emmènent à l’Apollo et dans les théâtres de Brooklyn voir Dionne Warwick et Aretha Franklin. La voix de Dionne le décide : il sera chanteur. Au lycée, il fonde même le premier fan-club de Patti LaBelle, dont il est le président.",
  f"He is born on 20 April 1951 in Manhattan and grows up in the Alfred E. Smith Houses on the Lower East Side. Around the age of three he is already playing piano by ear. His sisters take him to the Apollo and to Brooklyn theatres to see Dionne Warwick and Aretha Franklin. Dionne’s voice settles it: he will be a singer. In high school he even founds Patti LaBelle’s first fan club and becomes its president.")
p(f"Mais ce qui le fascine, ce sont les voix d’à côté. Il achète des disques pour les chœurs. Il aime ceux d’Aretha autant pour les Sweet Inspirations, ses choristes, que pour elle. Le bassiste Marcus Miller dira plus tard de lui qu’il était un connaisseur des choristes, capable d’expliquer la technique de chaque chanteur qu’il admirait. Avec la troupe Listen My Brother, il chante à l’Apollo et apparaît dans la toute première saison de <em>Sesame Street</em>, en 1969.",
  f"But what fascinates him are the voices beside the star. He buys records for the backing vocals. He loves Aretha’s as much for the Sweet Inspirations, her backing singers, as for her. Bassist Marcus Miller would later call him a connoisseur of background singers, able to explain the technique of every singer he admired. With the theatre group Listen My Brother he sings at the Apollo and appears in the very first season of <em>Sesame Street</em>, in 1969.")

h3("L’homme de l’ombre", "The man in the shadows")
p(f"Chez Bowie, il ne fait pas qu’arranger. Bowie entend une de ses chansons, {g('Funky Music (Is a Part of Me)')}, en réécrit les paroles : elle devient {g('Fascination')}, sur <em>Young Americans</em>. Vandross part ensuite en tournée avec lui, sa première fois hors de New York. Le 2 novembre 1974, on le voit parmi les choristes de Bowie au <em>Dick Cavett Show</em>. Plus tard, il le dira sans détour : c’est Bowie qui a lancé sa carrière.",
  f"With Bowie he doesn’t only arrange. Bowie hears one of his songs, “Funky Music (Is a Part of Me)”, and rewrites the lyrics: it becomes “Fascination”, on <em>Young Americans</em>. Vandross then goes on tour with him, his first time outside New York. On 2 November 1974 he is among Bowie’s backing singers on <em>The Dick Cavett Show</em>. Later he would say it plainly: Bowie started his career.")
p(f"Commence alors une décennie dans les studios de New York. Il chante derrière Roberta Flack, Bette Midler, Chaka Khan, Diana Ross, Barbra Streisand, Donna Summer, Sister Sledge. Pour {g('Everybody Dance')} de Chic, c’est lui, selon Nile Rodgers, qui arrange les voix, avec ce qu’il appelle le {g('gang vocal sound')}, le son de bande. En 1975, il écrit {g('Everybody Rejoice')} pour la comédie musicale <em>The Wiz</em> à Broadway. En 1978, il chante en tête sur {g('Hot Butterfly')} de Bionic Boogie et participe à l’album <em>Sounds… and Stuff Like That!!</em> de Quincy Jones.",
  f"A decade in New York’s studios begins. He sings behind Roberta Flack, Bette Midler, Chaka Khan, Diana Ross, Barbra Streisand, Donna Summer, Sister Sledge. On Chic’s “Everybody Dance”, according to Nile Rodgers, he is the one who arranges the voices, with what he calls the “gang vocal sound”. In 1975 he writes “Everybody Rejoice” for the Broadway musical <em>The Wiz</em>. In 1978 he sings lead on Bionic Boogie’s “Hot Butterfly” and takes part in Quincy Jones’s <em>Sounds… and Stuff Like That!!</em>")
p(f"Et puis il y a la publicité. De la fin des années 70 au début des années 80, sa voix vend NBC, Kentucky Fried Chicken, Burger King, Mountain Dew, le chewing-gum Juicy Fruit. Un petit cercle de chanteurs fait tous les jingles de New York, et il en fait partie. C’est bien payé, et c’est confortable. Peut-être trop.",
  f"And then there are the commercials. From the late ’70s to the early ’80s his voice sells NBC, Kentucky Fried Chicken, Burger King, Mountain Dew and Juicy Fruit gum. A small circle of singers does all of New York’s jingles, and he is one of them. It pays well, and it’s comfortable. Perhaps too comfortable.")

h3("Les faux départs", "The false starts")
p(f"Il essaie déjà de passer devant. En 1976 et 1977, son groupe Luther sort deux albums chez Cotillion. Aucun n’entre dans les classements. Il rachètera plus tard les droits de ces disques. En 1980, il est la voix principale de Change, le projet italo-américain de Jacques Fred Petrus, sur {g('The Glow of Love')} et {g('Searching')}. Mais quand on lui propose de revenir pour l’album suivant, le cachet est trop bas. Il refuse.",
  f"He is already trying to step out front. In 1976 and 1977 his group Luther releases two albums on Cotillion. Neither charts. He would later buy back the rights to those records. In 1980 he is the lead voice of Change, Jacques Fred Petrus’s Italian-American project, on “The Glow of Love” and “Searching”. But when he is asked back for the next album, the fee is too low. He says no.")
p(f"C’est Roberta Flack qui lui dit ce que personne n’osait lui dire : il devient trop à l’aise derrière les autres. Il faut faire son propre disque. Alors il paie lui-même sa démo, avec ses économies. Les maisons de disques reculent : il veut produire son album lui-même, et un chanteur de chœurs qui veut tout contrôler, ça ne se fait pas.",
  f"It is Roberta Flack who tells him what no one dared to: he’s getting too comfortable behind others. He needs to make his own record. So he pays for his demo himself, with his savings. The labels hesitate: he wants to produce his album himself, and a backing singer who wants full control just isn’t done.")

h3("Never Too Much", "Never Too Much")
p(f"Epic accepte, en 1981. L’album <em>Never Too Much</em> sort le 12 août. Produit par Luther Vandross lui-même, il réunit sa bande : Marcus Miller à la basse, Nat Adderley Jr. aux claviers, Paul Riser aux arrangements de cordes et de cuivres. Dans les chœurs, Cissy Houston, la mère de Whitney. Selon la réalisatrice Dawn Porter, elle chante gratuitement, pour lui. La chanson-titre passe deux semaines n°1 R&amp;B. L’album est n°1 R&amp;B et sera certifié double disque de platine.",
  f"Epic says yes, in 1981. The album <em>Never Too Much</em> comes out on 12 August. Produced by Luther Vandross himself, it gathers his crew: Marcus Miller on bass, Nat Adderley Jr. on keyboards, Paul Riser on string and horn arrangements. On backing vocals, Cissy Houston, Whitney’s mother. According to director Dawn Porter, she sings for free, for him. The title track spends two weeks at No. 1 R&amp;B. The album is No. 1 R&amp;B and will be certified double platinum.")
p(f"Sur la face B, une chanson qui n’est pas de lui : {g('A House Is Not a Home')}, de Burt Bacharach et Hal David, que Dionne Warwick avait chantée en 1964. Il l’étire sur plus de sept minutes, la ralentit, la laisse respirer. Réinterpréter les chansons qu’il aime deviendra une de ses signatures : sur le plateau de <em>Soul Train</em>, il expliquera pourquoi il aime tant chanter des chansons déjà célèbres. Des années plus tard, il chante cette version devant Dionne Warwick elle-même, lors d’une soirée des NAACP Image Awards. Elle écrira dans son autobiographie qu’elle en était restée sans voix.",
  f"On side B, a song that isn’t his: “A House Is Not a Home” by Burt Bacharach and Hal David, which Dionne Warwick had sung in 1964. He stretches it to over seven minutes, slows it down, lets it breathe. Reinterpreting the songs he loves becomes one of his signatures: on the set of <em>Soul Train</em> he would explain why he loves singing songs that are already famous. Years later he sings this version in front of Dionne Warwick herself, at an NAACP Image Awards night. She would write in her autobiography that she was left at a loss for words.")

P.append('<blockquote class="q">' + b("«" + NB + "Je n’étais pas le nouveau quelqu’un. J’étais Luther." + NB + "»", "“I wasn’t the new anybody. I was Luther.”") + '<cite><span data-l="fr">Luther Vandross, cité par NPR</span><span data-l="en">Luther Vandross, quoted by NPR</span></cite></blockquote>')
p(f"Dans une interview filmée, il le dira aux jeunes chanteurs qui rêvent de lui ressembler : bâtir une carrière en copiant quelqu’un d’autre est une erreur. On ne bat jamais l’original sur son propre terrain.",
  f"In a filmed interview he tells young singers who dream of sounding like him: building a career by copying someone else is a mistake. You never beat the original at their own game.")

h3("Au service de ses idoles", "Working for his idols")
p(f"Celui qui achetait des disques pour les chœurs devient le producteur de ses idoles. En 1982, Aretha Franklin lui confie son album <em>Jump to It</em>, qui la remet au sommet du classement R&amp;B. En 1983, il produit, écrit et chante avec Dionne Warwick sur <em>How Many Times Can We Say Goodbye</em>. Il écrit et produit pour Diana Ross, puis pour Whitney Houston, {g('Who Do You Love')}, en 1990, où il chante aussi dans les chœurs. Il venait au studio, disait-il, avec des idées de production : les producteurs aimaient ça.",
  f"The man who bought records for the backing vocals becomes the producer of his idols. In 1982 Aretha Franklin entrusts him with her album <em>Jump to It</em>, which puts her back at the top of the R&amp;B chart. In 1983 he produces, writes and sings with Dionne Warwick on <em>How Many Times Can We Say Goodbye</em>. He writes and produces for Diana Ross, then for Whitney Houston, “Who Do You Love”, in 1990, where he also sings backing vocals. He always came to the studio, he said, with production ideas: producers welcomed that.")

h3("Le n°1 qui se fait attendre", "The No. 1 that kept him waiting")
p(f"De 1981 à 1994, il place au moins un titre dans le top 10 R&amp;B chaque année. Ses albums s’enchaînent en disques de platine. Mais les grandes radios pop le boudent longtemps. Son premier top 10 pop n’arrive qu’en 1989, avec {g('Here and Now')}, qui lui vaut aussi son premier Grammy en 1991. Viennent les duos : {g('The Best Things in Life Are Free')} avec Janet Jackson en 1992, {g('Endless Love')} avec Mariah Carey en 1994. En 1995, il le dit encore : il a dix albums double platine d’affilée, mais il veut un n°1.",
  f"From 1981 to 1994 he places at least one song in the R&amp;B top 10 every year. His albums go platinum one after another. But mainstream pop radio ignores him for a long time. His first pop top 10 only comes in 1989 with “Here and Now”, which also earns him his first Grammy in 1991. Then come the duets: “The Best Things in Life Are Free” with Janet Jackson in 1992, “Endless Love” with Mariah Carey in 1994. In 1995 he still says it: he has ten double-platinum albums in a row, but he wants a No. 1.")

h3("Danser avec son père", "Dancing with his father")
p(f"Le n°1 arrive en 2003, avec la chanson la plus intime de sa vie. Avec Richard Marx, il écrit {g('Dance with My Father')}. Son père, disparu quand il avait huit ans, et son souvenir le plus vif : le voir danser dans la maison avec ses enfants. L’album <em>Dance with My Father</em> entre directement à la première place du Billboard 200, avec 442 000 exemplaires la première semaine. C’est le seul n°1 album de sa carrière. En février 2004, il remporte quatre Grammys, dont celui de la chanson de l’année.",
  f"The No. 1 comes in 2003, with the most personal song of his life. With Richard Marx he writes “Dance with My Father”. His father, who died when Luther was eight, and his most vivid memory: watching him dance around the house with his children. The album <em>Dance with My Father</em> debuts at No. 1 on the Billboard 200, with 442,000 copies in its first week. It is the only No. 1 album of his career. In February 2004 he wins four Grammys, including Song of the Year.")
p(f"Luther Vandross s’éteint le 1<sup>er</sup> juillet 2005 à Edison, dans le New Jersey, à 54 ans. Il laisse huit Grammys, plus de 35 millions de disques et une leçon pour tous les chanteurs : derrière une grande voix, il y a toujours quelqu’un qui a pensé chaque note, chaque silence, et chaque voix autour.",
  f"Luther Vandross died on 1 July 2005 in Edison, New Jersey, aged 54. He left eight Grammys, more than 35 million records and a lesson for every singer: behind a great voice there is always someone who thought through every note, every silence, and every voice around it.")

# liens internes
P.append('<p class="more">' + b(
  'Pour aller plus loin : <a href="luther-vandross-never-too-much.html">l’histoire de « Never Too Much »</a> · <a href="david-bowie-young-americans.html">David Bowie, Young Americans</a> · <a href="chic-everybody-dance.html">Chic, Everybody Dance</a> · <a href="change-paradise.html">Change, Paradise</a> · <a href="aretha-franklin-jump-to-it.html">Aretha Franklin, Jump to It</a>',
  'Read more: <a href="luther-vandross-never-too-much.html">the story of “Never Too Much”</a> · <a href="david-bowie-young-americans.html">David Bowie, Young Americans</a> · <a href="chic-everybody-dance.html">Chic, Everybody Dance</a> · <a href="change-paradise.html">Change, Paradise</a> · <a href="aretha-franklin-jump-to-it.html">Aretha Franklin, Jump to It</a>') + '</p>')

RECIT = ('<section id="recit"><h2>' + b("La voix derrière les voix", "The voice behind the voices") +
         '</h2><div class="read feature">' + "".join(P) + "</div></section>")

# ---------------------------------------------------------------- annexes
facts = [("8", "Grammys", "Grammys"), ("35 M+", "disques vendus", "records sold"),
         ("2×", "platine pour Never Too Much", "platinum for Never Too Much"),
         ("7 min", "pour « A House Is Not a Home »".replace("« ", "«" + NB).replace(" »", NB + "»"), "for “A House Is Not a Home”"),
         ("442 000", "albums la 1re semaine en 2003", "albums in the first week in 2003"),
         ("1969", "Sesame Street, 1re saison", "Sesame Street, first season")]
FACTS = ('<section aria-label="En chiffres"><h2>' + b("En chiffres", "By the numbers") + '</h2><div class="facts">' +
         "".join(f'<div class="fact"><b>{n.replace("442 000", "442" + NB + "000")}</b><span>{b(fr, en)}</span></div>' for n, fr, en in facts) + "</div></section>")

tl = [("1951", "Naissance le 20 avril à Manhattan.", "Born on 20 April in Manhattan."),
      ("1969", "Sesame Street avec Listen My Brother.", "Sesame Street with Listen My Brother."),
      ("1974", "Young Americans de Bowie : chœurs, arrangements, « Fascination ».", "Bowie’s Young Americans: backing vocals, arrangements, “Fascination”."),
      ("1975", "« Everybody Rejoice » pour The Wiz.", "“Everybody Rejoice” for The Wiz."),
      ("1976–1977", "Deux albums avec son groupe Luther.", "Two albums with his group Luther."),
      ("1977", "Les voix de « Everybody Dance » de Chic.", "The voices on Chic’s “Everybody Dance”."),
      ("1980", "Voix de Change sur The Glow of Love.", "Lead voice of Change on The Glow of Love."),
      ("1981", "Never Too Much, produit par lui-même.", "Never Too Much, self-produced."),
      ("1982", "Produit Jump to It d’Aretha Franklin.", "Produces Aretha Franklin’s Jump to It."),
      ("1989", "« Here and Now », premier top 10 pop.", "“Here and Now”, first pop top 10."),
      ("1991", "Premier Grammy.", "First Grammy."),
      ("2003", "Dance with My Father, n°1 au Billboard 200.", "Dance with My Father, No. 1 on the Billboard 200."),
      ("2004", "Quatre Grammys, dont la chanson de l’année.", "Four Grammys, including Song of the Year."),
      ("2005", "Disparu le 1er juillet à Edison (New Jersey), à 54 ans.", "Died on 1 July in Edison, New Jersey, aged 54.")]
def frq(t): return t.replace("« ", "«" + NB).replace(" »", NB + "»")
TL = ('<section id="reperes"><h2>' + b("Repères", "Timeline") + '</h2><ul class="time read">' +
      "".join(f'<li><span class="when">{b(y, y)}</span>{b(frq(fr), en)}</li>' for y, fr, en in tl) + "</ul></section>")

rec = [("David Bowie", "Young Americans (1975)", "Chœurs, arrangements vocaux, coécrit « Fascination ».", "Backing vocals, vocal arrangements, co-wrote “Fascination”."),
       ("Chic", "Everybody Dance (1977)", "Arrange les voix, selon Nile Rodgers.", "Arranges the voices, according to Nile Rodgers."),
       ("Change", "The Glow of Love (1980)", "Voix principale.", "Lead vocals."),
       ("Luther Vandross", "Never Too Much (1981)", "N°1 R&amp;B, double platine.", "No. 1 R&amp;B, double platinum."),
       ("Aretha Franklin", "Jump to It (1982)", "Producteur.", "Producer."),
       ("Dionne Warwick", "How Many Times Can We Say Goodbye (1983)", "Producteur, auteur, duo.", "Producer, writer, duet."),
       ("Luther Vandross", "Here and Now (1989)", "Premier top 10 pop, premier Grammy.", "First pop top 10, first Grammy."),
       ("Luther Vandross &amp; Janet Jackson", "The Best Things in Life Are Free (1992)", "Duo.", "Duet."),
       ("Luther Vandross &amp; Mariah Carey", "Endless Love (1994)", "Top 10.", "Top 10."),
       ("Luther Vandross", "Dance with My Father (2003)", "Seul n°1 album, Grammy de la chanson de l’année.", "Only No. 1 album, Song of the Year Grammy.")]
REC = ('<section id="disques"><h2>' + b("Ses disques", "His records") + '</h2><div class="read"><h3>' + b("Une sélection", "A selection") +
       '</h3><div class="tw"><table class="spec"><thead><tr><th>' + b("Artiste", "Artist") + "</th><th>" + b("Disque", "Record") + "</th><th>" +
       b("Son rôle", "His role") + "</th></tr></thead><tbody>" +
       "".join(f"<tr><td>{a}</td><td>{d}</td><td>{b(frq(fr), en)}</td></tr>" for a, d, fr, en in rec) + "</tbody></table></div></div></section>")

fiche = [("Nom", "Name", "Luther Ronzoni Vandross", "Luther Ronzoni Vandross"),
         ("Naissance", "Born", "20 avril 1951, Manhattan (New York)", "20 April 1951, Manhattan (New York)"),
         ("Disparition", "Died", "1er juillet 2005, Edison (New Jersey), 54 ans", "1 July 2005, Edison (New Jersey), aged 54"),
         ("Métiers", "Roles", "Chanteur, arrangeur vocal, auteur-compositeur, producteur", "Singer, vocal arranger, songwriter, producer"),
         ("Surnom", "Nickname", "« The Velvet Voice », la voix de velours", "“The Velvet Voice”"),
         ("Collaborateurs fidèles", "Long-time collaborators", "Marcus Miller, Nat Adderley Jr.", "Marcus Miller, Nat Adderley Jr.")]
FICHE = ('<section id="fiche"><h2>' + b("Fiche", "Fact file") + '</h2><dl class="credits">' +
         "".join(f"<div><dt>{b(a, c)}</dt><dd>{b(frq(fr), en)}</dd></div>" for a, c, fr, en in fiche) + "</dl></section>")

SRC = ('<p class="src">Sources : ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in SOURCES) + "</p>"
       '<p class="src">' + b("Image : pochette de Never Too Much (Epic, 1981) © ses ayants droit.", "Image: Never Too Much sleeve (Epic, 1981) © its rights holders.") + "</p>")

# ---------------------------------------------------------------- assemblage
s = T
s = s.replace(s[s.find("<title>"):s.find("</title>") + 8], f"<title>{TITLE_FR} | cheetah vinyl</title>")
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, 1)
s = s.replace("https://cheetahvinyl.com/babyface.html", f"https://cheetahvinyl.com/{SLUG}.html")
s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE_FR}">', s, 1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, 1)
s = s.replace("https://cheetahvinyl.com/img-babyface.jpg", f"https://cheetahvinyl.com/{IMG}")
ld0 = s.find('<script type="application/ld+json">'); ld1 = s.find("</script>", ld0) + 9
ld = {"@context": "https://schema.org", "@type": "Article", "headline": f"{TITLE_FR} | cheetah vinyl", "description": DESC,
      "inLanguage": ["fr", "en"], "image": f"https://cheetahvinyl.com/{IMG}", "url": f"https://cheetahvinyl.com/{SLUG}.html",
      "author": {"@type": "Organization", "name": "cheetah vinyl", "url": "https://cheetahvinyl.com/"},
      "publisher": {"@type": "Organization", "name": "cheetah vinyl", "logo": {"@type": "ImageObject", "url": "https://cheetahvinyl.com/img-logo.png"}},
      "about": {"@type": "Person", "name": "Luther Vandross", "birthDate": "1951-04-20", "deathDate": "2005-07-01"},
      "citation": [u for _, u in SOURCES]}
s = s[:ld0] + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>" + s[ld1:]
s = s.replace("p.drop:first-letter{", ".feature p.nut{font-size:19px;line-height:1.6;font-weight:500;border-left:4px solid var(--rust);padding:4px 0 4px 16px;margin:4px 0 22px}.feature p.more{font-size:15px;color:var(--muted)}p.drop:first-letter{", 1)

hero = ('<header class="hero st-hero"><div class="wrap">\n'
 '<div class="top"><a class="back" href="/">← cheetah vinyl</a><div class="lang" role="group" aria-label="Langue / Language"><button id="b-fr" type="button" aria-pressed="true">FR</button><button id="b-en" type="button" aria-pressed="false">EN</button></div></div>\n'
 '<div><div class="kicker">' + b("Créateurs · Chanteur, arrangeur, producteur", "Creators · Singer, arranger, producer") + '</div>\n'
 '<h1>Luther<br><em>Vandross</em></h1>\n'
 '<p class="lede">' + b("Dix ans à arranger les voix des autres, de Bowie à Chic. Puis une voix à lui, qui ne ressemblait à personne.",
                       "Ten years arranging other people’s voices, from Bowie to Chic. Then a voice of his own, like nobody else’s.") + '</p>\n'
 '<div class="chips"><span class="chip hot">' + b("La voix de velours", "The Velvet Voice") + '</span><span class="chip">Young Americans</span><span class="chip">Never Too Much</span><span class="chip">' + b("8 Grammys", "8 Grammys") + '</span></div>\n'
 '<nav class="toc" aria-label="Sommaire"><a href="#recit">' + b("Le récit", "The story") + '</a><a href="#reperes">' + b("Repères", "Timeline") + '</a><a href="#disques">' + b("Ses disques", "His records") + '</a><a href="#fiche">' + b("Fiche", "Fact file") + '</a></nav></div>\n'
 f'<div class="cover"><img fetchpriority="high" width="600" height="600" src="{IMG}" alt="Pochette de l’album Never Too Much de Luther Vandross (1981)"></div>\n'
 '</div></header>\n')
h0 = s.find('<header class="hero st-hero">'); m0 = s.find('<main class="wrap">')
s = s[:h0] + hero + s[m0:]

cve0 = s.find("<!--CVEND-->"); cve1 = s.find("</aside>", cve0) + 8
CVE = s[cve0:cve1].replace("utm_content=babyface", f"utm_content={SLUG}")
m0 = s.find('<main class="wrap">') + len('<main class="wrap">')
net0 = s.find('<section><h2><span data-l="fr">Sur nos réseaux')
net1 = s.find("</main>")
net = s[net0:net1]
net = net[:net.find('<p class="src">')] + SRC + "</section>\n"
s = s[:m0] + "\n" + RECIT + "\n" + CVE + "\n" + FACTS + "\n" + TL + "\n" + REC + "\n" + FICHE + "\n" + net + s[net1:]
open(f"{SLUG}.html", "w", encoding="utf-8").write(s)
print("ok", len(s))

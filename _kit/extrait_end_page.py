# Dernière page de l'extrait gratuit (FR/EN) : image JPG pour le site + page 8 du PDF avec lien suivi /acheter ou /buy
import os, sys, math
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F=lambda s,w="Bold": ImageFont.truetype(f"/usr/share/fonts/truetype/google-fonts/Poppins-{w}.ttf",s)
CREAM=(243,230,200); OCH=(227,162,26); RUST=(196,80,42); DARK=(20,48,31)
W,H=1000,1417
T={"fr":dict(tag="UN DISQUE, UNE HISTOIRE",t1="ET CE N’ÉTAIT QUE",t2="LE DÉBUT…",blk="29 autres chansons t’attendent.",
  body="Retrouve les artistes, les rencontres et les histoires qui ont façonné l’âge d’or du funk, de la soul et du disco.",
  chips=[["30 chansons cultes","108 pages illustrées"],["1976–1989","Playlist Spotify","Blind test à partager"]],
  btn="Acheter le livre complet — 9,90 €",url="cheetahvinyl.com/acheter",link="https://cheetahvinyl.com/acheter/?utm_source=pdf&utm_medium=pdf&utm_campaign=livre",
  pages=["ebook-page-2.jpg","ebook-page-3.jpg","ebook-page-4.jpg"],old="extrait-fr-08.jpg",pdf="extrait-livre-fr.pdf"),
 "en":dict(tag="ONE RECORD, ONE STORY",t1="AND THAT WAS JUST",t2="THE BEGINNING…",blk="29 more songs are waiting for you.",
  body="Meet the artists, the encounters and the stories that shaped the golden age of funk, soul and disco.",
  chips=[["30 iconic songs","106 illustrated pages"],["1976–1989","Spotify playlist","Music quiz to share"]],
  btn="Buy the full book — €9.90",url="cheetahvinyl.com/buy",link="https://cheetahvinyl.com/buy/?utm_source=pdf&utm_medium=pdf&utm_campaign=livre",
  pages=["ebook-page-en-2.jpg","ebook-page-en-3.jpg","ebook-page-en-4.jpg"],old="extrait-en-08.jpg",pdf="extrait-livre-en.pdf")}
def ctext(d,y,s,f,fill,sp=0):
    w=sum(d.textlength(c,font=f)+sp for c in s)-sp; x=(W-w)/2
    for c in s: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def wrap(d,s,f,mw):
    out,cur=[],""
    for w in s.split():
        if cur and d.textlength(cur+" "+w,font=f)>mw: out.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    return out+[cur]
def build(lang):
    c=T[lang]
    im=Image.new("RGB",(W,H),(27,81,54)); d=ImageDraw.Draw(im)
    for r in range(1500,0,-55):
        col=(30,90,60) if (r//55)%2 else (27,81,54); d.ellipse([500-r,640-r,500+r,640+r],fill=col)
    lg=Image.open(os.path.join(ROOT,"_kit","end_logo.png")).convert("RGB")
    m=Image.new("L",lg.size,0); ImageDraw.Draw(m).ellipse([0,0,lg.size[0]-1,lg.size[1]-1],fill=255)
    lg=lg.resize((160,153),Image.LANCZOS); m=m.resize((160,153),Image.LANCZOS)
    im.paste(lg,(420,70),m)
    ctext(d,240,c["tag"],F(22,"Medium"),CREAM,7)
    ctext(d,282,c["t1"],F(62,"Bold"),CREAM); ctext(d,352,c["t2"],F(62,"Bold"),CREAM)
    fb=F(32,"Bold"); bw=d.textlength(c["blk"],font=fb)+64
    d.rounded_rectangle([(W-bw)/2,442,(W+bw)/2,506],radius=16,fill=OCH); ctext(d,452,c["blk"],fb,DARK)
    fy=530
    for ln in wrap(d,c["body"],F(28,"Regular"),780): ctext(d,fy,ln,F(28,"Regular"),CREAM); fy+=40
    # 3 vraies pages
    th=290; tw=int(th*1100/1558); xs=[W/2-tw*1.5-30,W/2-tw/2,W/2+tw/2+30]; rots=[5,0,-5]
    for p,x,rot in zip(c["pages"],xs,rots):
        pg=Image.open(os.path.join(ROOT,p)).convert("RGB").resize((tw,th),Image.LANCZOS)
        fr=Image.new("RGBA",(tw+16,th+16),CREAM+(255,)); fr.paste(pg,(8,8))
        sh=Image.new("RGBA",fr.size,(0,0,0,90)); fr=fr.rotate(rot,expand=True,resample=Image.BICUBIC); sh=sh.rotate(rot,expand=True)
        y0=fy+26; im.paste((10,30,20),(int(x)+8,int(y0)+10),sh); im.paste(fr,(int(x),int(y0)),fr)
    cy=fy+26+th+60
    fc=F(25,"Medium")
    for row in c["chips"]:
        ws=[d.textlength(s,font=fc)+40 for s in row]; tot=sum(ws)+14*(len(ws)-1); x=(W-tot)/2
        for s,w in zip(row,ws):
            d.rounded_rectangle([x,cy,x+w,cy+46],radius=23,fill=(20,60,40),outline=CREAM,width=2); d.text((x+20,cy+7),s,font=fc,fill=CREAM); x+=w+14
        cy+=60
    by=cy+22; f2=F(36,"Bold"); bw=d.textlength(c["btn"],font=f2)+90
    d.rounded_rectangle([(W-bw)/2,by,(W+bw)/2,by+88],radius=44,fill=RUST,outline=CREAM,width=4); ctext(d,by+19,c["btn"],f2,CREAM)
    ctext(d,by+108,c["url"],F(28,"Bold"),OCH)
    tw2=d.textlength(c["url"],font=F(28,"Bold")); d.line([(W-tw2)/2,by+146,(W+tw2)/2,by+146],fill=OCH,width=2)
    return im,(int((W-bw)/2),by,int((W+bw)/2),by+150)
if __name__=="__main__":
    from reportlab.pdfgen import canvas
    from pypdf import PdfReader, PdfWriter
    import io
    for lang in ("fr","en"):
        c=T[lang]; im,box=build(lang)
        im.save(os.path.join(ROOT,c["old"]),quality=88,optimize=True)
        PW,PH=420,594.96; s=PW/W
        buf=io.BytesIO(); cv=canvas.Canvas(buf,pagesize=(PW,PH))
        tmp=f"/tmp/_end_{lang}.jpg"; im.save(tmp,quality=90)
        cv.drawImage(tmp,0,0,PW,PH); x0,y0,x1,y1=box
        cv.linkURL(c["link"],(x0*s,PH-y1*s,x1*s,PH-y0*s),relative=0); cv.showPage(); cv.save()
        r=PdfReader(os.path.join(ROOT,c["pdf"])); w=PdfWriter()
        for p in r.pages[:7]: w.add_page(p)
        w.add_page(PdfReader(io.BytesIO(buf.getvalue())).pages[0])
        w.write(os.path.join(ROOT,c["pdf"])); print(lang,"ok",box)

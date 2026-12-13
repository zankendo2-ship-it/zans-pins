import sys,string,io
sys.path.insert(0,'/tmp/gen')
from lib import *
from reportlab.lib.utils import ImageReader
from PIL import Image, ImageFilter
ANI=dict(A='Alligator',B='Bunny',C='Cat',D='Dog',E='Elephant',F='Fox',G='Giraffe',H='Hippo',I='Iguana',J='Jaguar',K='Koala',L='Lion',M='Monkey',N='Narwhal',O='Owl',P='Penguin',Q='Quokka',R='Raccoon',S='Seal',T='Turtle',U='Unicorn',V='Vole',W='Whale',X='X-ray Fish',Y='Yak',Z='Zebra')
def jpg(L):
    im=Image.open((f'/tmp/gen/abc_{L}_fixed.png' if L in 'IKX' else f'/tmp/ig/out/abc_{L}.png')).convert('RGB'); big=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)); b=io.BytesIO(); big.save(b,'JPEG',quality=82); b.seek(0)
    return im,ImageReader(b)
def outl(c,x,y,t,font,size,fill,stroke,lw):
    c.setFont(font,size); c.setLineWidth(lw); c.setStrokeColor(stroke); c.setFillColor(fill)
    to=c.beginText(x,y); to.setFont(font,size); to.setTextRenderMode(2); to.textOut(t); c.drawText(to)
def build(fmt,out):
    W,H=SIZES[fmt]; c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle('Chibi Animal Alphabet Posters'); c.setAuthor('ZANS Planners & Printables')
    # cover
    dark=HexColor('#5B3FA0'); c.setFillColor(dark); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setFillColor(white); c.setFont('J6',9); c.drawString(40,H-56,'ZANS · PRINTABLES · 2027')
    c.setFont('J7',44); c.drawString(40,H-120,'Chibi Animal'); c.drawString(40,H-120-52,'Alphabet Posters')
    c.setFont('J6',14); c.drawString(40,H-215,'26 cute posters, A to Z. Print one a week or make a wall frieze.')
    cols=6; gap=10; tw=(W-80-gap*(cols-1))/cols; th=tw*1.25
    for i,L in enumerate(string.ascii_uppercase[:18]):
        im,ir=jpg(L); x=40+(i%cols)*(tw+gap); y=H-250-th-(i//cols)*(th+gap)
        c.drawImage(ir,x,y,tw,th)
    c.setFont('J6',9); c.drawString(40,60,'Instant PDF download. Print at home on A4 or US Letter. Personal use only.')
    metal_strip(c,0,H-14,W,14,1); metal_strip(c,0,0,W,14,1); c.showPage()
    for L in string.ascii_uppercase:
        im,ir=jpg(L); ih=W*1152/928; ph=100
        px=im.resize((1,1),Image.LANCZOS).getpixel((0,0)); base=tuple(int(v*0.62) for v in px)
        c.setFillColor(HexColor('#%02x%02x%02x'%base)); c.rect(0,0,W,H,stroke=0,fill=1)
        c.drawImage(ir,0,ph,W,ih)
        # letter in sky
        t=f'{L}{L.lower()}'; fs=86; tw_=pdfmetrics.stringWidth(t,'J7',fs)
        c.saveState(); c.setFillColor(HexColor('#%02x%02x%02x'%tuple(int(v*0.4) for v in px))); c.setFillAlpha(0.35); c.roundRect((W-tw_)/2-22,H-fs-44,tw_+44,fs+36,22,stroke=0,fill=1); c.restoreState(); c.setFillColor(HexColor('#%02x%02x%02x'%tuple(int(v*0.4) for v in px))); c.setFont('J7',fs); c.drawString((W-tw_)/2+2.5,H-fs-28.5,t); c.setFillColor(white); c.drawString((W-tw_)/2,H-fs-26,t)
        # word panel
        w=f'{L} is for {ANI[L]}'; f2=fit(c,w,'J7',30,W-60); tw2=pdfmetrics.stringWidth(w,'J7',f2)
        c.setFillColor(white); c.roundRect(W/2-tw2/2-22,ph/2-f2*0.9,tw2+44,f2*1.8,f2*0.9,stroke=0,fill=1)
        c.setFillColor(HexColor('#%02x%02x%02x'%base)); c.setFont('J7',f2); c.drawString(W/2-tw2/2,ph/2-f2*0.3,w)
        metal_strip(c,0,H-14,W,14,L.__hash__()%3 if False else 1); metal_strip(c,0,0,W,14,1)
        c.showPage()
    c.save()
if __name__=='__main__':
    for f in ('A4','Letter'): build(f,f'/tmp/gen/out/chibi-alphabet-posters_{f}.pdf')

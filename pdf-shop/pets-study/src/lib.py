import math
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D='/mnt/attach/project-files/new-products/silks-mug/engine/server/fonts/'
pdfmetrics.registerFont(TTFont('J7',D+'Jost-700.ttf'))
pdfmetrics.registerFont(TTFont('J6',D+'Jost-600.ttf'))
import os
for w in ('400','500'):
    if os.path.exists(D+f'Jost-{w}.ttf'):
        pdfmetrics.registerFont(TTFont('J'+w[0],D+f'Jost-{w}.ttf'))
BODY='J6'
SIZES={'A4':(595.28,841.89),'Letter':(612,792)}
METALS=[('#A9713A','#E9C39A','#8A5726'),('#9AA0A6','#F2F4F5','#6E7378'),('#B8912A','#F7E08A','#8C6B14')]
def metal_strip(c,x,y,w,h,m):
    dark,light,_=METALS[m]
    n=40
    for i in range(n):
        t=i/(n-1); f=0.5-0.5*math.cos(t*2*math.pi*1.5)
        c.setFillColor(mix(dark,light,f)); c.rect(x+w*i/n,y,w/n+0.6,h,stroke=0,fill=1)
def mix(a,b,f):
    a=HexColor(a);b=HexColor(b)
    return HexColor('#%02x%02x%02x'%tuple(int(255*(a.rgb()[i]*(1-f)+b.rgb()[i]*f)) for i in range(3)))
def strips(c,W,H,m):
    metal_strip(c,0,H-14,W,14,m); metal_strip(c,0,0,W,14,m)
def paw(c,x,y,s,col):
    c.setFillColor(HexColor(col))
    c.ellipse(x-0.5*s,y-0.45*s,x+0.5*s,y+0.25*s,stroke=0,fill=1)
    for dx,dy in((-0.62,0.35),(-0.22,0.72),(0.22,0.72),(0.62,0.35)):
        c.ellipse(x+dx*s-0.2*s,y+dy*s-0.26*s,x+dx*s+0.2*s,y+dy*s+0.26*s,stroke=0,fill=1)
def icon(c,kind,x,y,s,col):
    c.saveState(); c.setFillColor(HexColor(col)); c.setStrokeColor(HexColor(col)); c.setLineWidth(s*0.12)
    if kind=='paw': paw(c,x,y-s*0.1,s*0.8,col)
    elif kind=='book':
        c.roundRect(x-s*0.6,y-s*0.45,s*0.55,s*0.9,s*0.06,stroke=0,fill=1); c.roundRect(x+s*0.05,y-s*0.45,s*0.55,s*0.9,s*0.06,stroke=0,fill=1)
    elif kind=='pencil':
        c.translate(x,y); c.rotate(45); c.rect(-s*0.12,-s*0.55,s*0.24,s*0.85,stroke=0,fill=1)
        p=c.beginPath(); p.moveTo(-s*0.12,s*0.3); p.lineTo(s*0.12,s*0.3); p.lineTo(0,s*0.6); p.close(); c.drawPath(p,stroke=0,fill=1)
    elif kind=='star':
        p=c.beginPath()
        for i in range(10):
            r=s*0.55 if i%2==0 else s*0.22; a=math.pi/2+i*math.pi/5
            (p.moveTo if i==0 else p.lineTo)(x+r*math.cos(a),y+r*math.sin(a))
        p.close(); c.drawPath(p,stroke=0,fill=1)
    elif kind=='heart':
        c.circle(x-s*0.2,y+s*0.15,s*0.27,stroke=0,fill=1); c.circle(x+s*0.2,y+s*0.15,s*0.27,stroke=0,fill=1)
        p=c.beginPath(); p.moveTo(x-s*0.44,y+s*0.02); p.lineTo(x+s*0.44,y+s*0.02); p.lineTo(x,y-s*0.5); p.close(); c.drawPath(p,stroke=0,fill=1)
    elif kind=='clock':
        c.setFillColor(white); c.circle(x,y,s*0.5,stroke=1,fill=0); c.line(x,y,x,y+s*0.32); c.line(x,y,x+s*0.24,y)
    c.restoreState()
def fit(c,txt,font,size,maxw):
    while pdfmetrics.stringWidth(txt,font,size)>maxw and size>6: size-=0.5
    return size
class Doc:
    def __init__(s,path,fmt,spec):
        s.fmt=fmt;s.W,s.H=SIZES[fmt];s.c=canvas.Canvas(path,pagesize=(s.W,s.H));s.sp=spec;s.n=0
        s.c.setTitle(spec['title']);s.c.setAuthor('ZANS Planners & Printables')
    def col(s,k): return HexColor(s.sp[k])
    def page(s,title,short,body,metal=None):
        c=s.c;W,H=s.W,s.H;sp=s.sp;s.n+=1
        c.setFillColor(HexColor(sp['paper'])); c.rect(0,0,W,H,stroke=0,fill=1)
        band=W*0.115; c.setFillColor(s.col('dark')); c.rect(0,14,band,H-28,stroke=0,fill=1)
        strips(c,W,H,sp['metal'] if metal is None else metal)
        # logo circle
        c.setFillColor(s.col('light')); c.circle(band/2,H-14-band*0.55,band*0.36,stroke=0,fill=1)
        icon(c,sp['icon'],band/2,H-14-band*0.55,band*0.4,sp['dark'])
        # rotated pill title at bottom
        c.saveState(); c.translate(band/2,50); c.rotate(90)
        fs=fit(c,short.upper(),'J7',20,H*0.55); tw=pdfmetrics.stringWidth(short.upper(),'J7',fs)
        c.setStrokeColor(white); c.setLineWidth(2); c.roundRect(-14,-band*0.26,tw+28,band*0.52,band*0.26,stroke=1,fill=0)
        c.setFillColor(white); c.setFont('J7',fs); c.drawString(0,-fs*0.33,short.upper()); c.restoreState()
        L=band+22; R=W-26; s.L,s.R=L,R
        c.setFillColor(s.col('dark')); c.setFont('J6',9)
        c.drawString(L,H-36,'Name: ____________________    Date: ____________')
        c.setFont('J7',13); c.drawRightString(R,H-37,title)
        y=body(s,H-52)
        c.setFillColor(HexColor('#6b6b6b')); c.setFont('J6',7); c.drawString(L,22,f"ZANS · {sp['title']}"); c.drawRightString(R,22,str(s.n+1))
        c.showPage()
    def label(s,x,y,txt):
        c=s.c; c.setFillColor(s.col('dark')); c.rect(x,y-1,3,9,stroke=0,fill=1); c.setFont('J7',8); c.drawString(x+8,y,txt.upper())
    def box(s,x,y,w,h,label=None,fill='#FFFFFF'):
        c=s.c; c.setFillColor(HexColor(fill)); c.setStrokeColor(s.col('line')); c.setLineWidth(0.8); c.roundRect(x,y-h,w,h,6,stroke=1,fill=1)
        if label: s.label(x+8,y-14,label)
    def lines(s,x,y,w,n,gap=20):
        s.c.setStrokeColor(s.col('line')); s.c.setLineWidth(0.6)
        for i in range(n): s.c.line(x,y-gap*(i+1),x+w,y-gap*(i+1))
    def check(s,x,y,sz=9):
        s.c.setStrokeColor(s.col('dark')); s.c.setLineWidth(0.9); s.c.roundRect(x,y,sz,sz,2,stroke=1,fill=0)
    def table(s,y,heads,rows,widths=None,rowh=24,top_label=None):
        c=s.c;L,R=s.L,s.R;w=R-L
        widths=widths or [1]*len(heads); tot=sum(widths); xs=[L]
        for k in widths: xs.append(xs[-1]+w*k/tot)
        c.setFillColor(s.col('dark')); c.rect(L,y-18,w,18,stroke=0,fill=1)
        c.setFillColor(white); c.setFont('J7',7.5)
        for i,h in enumerate(heads): c.drawString(xs[i]+5,y-12,fit(c,h,'J7',7.5,xs[i+1]-xs[i]-8) and h)
        y-=18
        for r in range(rows):
            c.setFillColor(white if r%2==0 else s.col('tint')); c.setStrokeColor(s.col('line')); c.setLineWidth(0.5)
            c.rect(L,y-rowh,w,rowh,stroke=1,fill=1); y-=rowh
        c.setStrokeColor(s.col('line'))
        for x in xs[1:-1]: c.line(x,y,x,y+rowh*rows)
        return y
    def notes(s,y,h=None):
        h=h or max(60,y-46); s.box(s.L,y,s.R-s.L,h,'Additional notes'); s.lines(s.L+8,y-14,s.R-s.L-16,int((h-20)//18),18); return y-h
    def cover(s,sub,pages_list,tagline):
        c=s.c;W,H=s.W,s.H;sp=s.sp
        c.setFillColor(s.col('dark')); c.rect(0,0,W,H,stroke=0,fill=1)
        pb=H*0.40
        c.setFillColor(s.col('paper')); c.rect(0,14,W,pb-14,stroke=0,fill=1); strips(c,W,H,sp['metal'])
        c.setFillColor(white); c.setFont('J6',8); c.drawString(40,H-60,'ZANS · PRINTABLES · 2027')
        words=sp['title'].split(); half=(len(words)+1)//2
        t1=' '.join(words[:half]);t2=' '.join(words[half:])
        fs=fit(c,t1,'J7',46,W-190); c.setFont('J7',fs); c.drawString(40,H-125,t1)
        fs2=fs
        if t2: fs2=fit(c,t2,'J7',46,W-190); c.setFont('J7',fs2); c.drawString(40,H-125-fs*1.15,t2)
        c.setFont('J6',13); c.drawString(40,H-125-fs*1.15-fs2*0.6-18,tagline)
        c.setFillColor(white); c.roundRect(W-124,H-150,80,80,14,stroke=0,fill=1); icon(c,sp['icon'],W-84,H-110,52,sp['dark'])
        th=s.sp.get('_thumbs')
        if th:
            from reportlab.lib.utils import ImageReader
            thh=H*0.29; tw=thh*W/H; gap=14; tot=3*tw+2*gap; x0=(W-tot)/2; ty=pb-thh*0.48
            c.setFillColor(white); c.roundRect(x0-12,ty-12,tot+24,thh+24,10,stroke=0,fill=1)
            for i,p in enumerate(th[:3]):
                x=x0+i*(tw+gap); c.drawImage(ImageReader(p),x,ty,tw,thh)
                c.setStrokeColor(s.col('line')); c.rect(x,ty,tw,thh,stroke=1,fill=0)
            top=ty-26
        else: top=pb-30
        c.setFillColor(s.col('dark')); c.setFont('J7',9); c.drawString(40,top,"WHAT'S INSIDE")
        c.setStrokeColor(s.col('dark')); c.line(40,top-6,W-40,top-6)
        c.setFont('J6',9.5); half=(len(pages_list)+1)//2
        for i,p in enumerate(pages_list):
            col=i//half; r=i%half; x=40+col*(W/2-20); yy=top-24-r*15
            c.drawString(x,yy,p); c.drawRightString(x+W/2-70,yy,str(i+2))
        c.setFont('J6',8.5); c.setFillColor(HexColor('#444444'))
        c.drawString(40,36,'Instant PDF download. Print at home or fill in on a tablet. Personal use only.'+(' '+s.sp['disc'] if s.sp.get('disc') else ''))
        c.showPage()
    def save(s): s.c.save()

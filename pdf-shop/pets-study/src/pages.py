from lib import *
# page spec -> body function. Each returns after drawing.
def P_boxes(items):
    # items: list of (label, weight) ; filled to page, last gets notes
    def body(s,y):
        top=y; bottom=44; avail=top-bottom-8*(len(items)-1); tot=sum(w for _,w in items); w=s.R-s.L
        for lab,wt in items:
            h=avail*wt/tot
            if lab=='NOTES': s.box(s.L,y,w,h,'Additional notes'); s.lines(s.L+8,y-14,w-16,int((h-20)//18),18)
            else:
                s.box(s.L,y,w,h,lab); s.lines(s.L+8,y-14,w-16,int((h-20)//20),20)
            y-=h+8
    return body
def P_table(heads,rows,widths=None,rowh=26,notes=True,intro=None):
    def body(s,y):
        if intro:
            s.c.setFillColor(s.col('dark')); s.c.setFont('J6',9); s.c.drawString(s.L,y-4,intro); y-=16
        avail=y-44-(70 if notes else 0)
        n=rows; rh=min((avail-18)/n,34) if n else rowh
        if rh<18: rh=18; n=int((avail-18)//rh)
        y2=s.table(y,heads,n,widths,rh)
        if notes: s.notes(y2-10,y2-10-44)
    return body
def P_check(label,items,extra=None):
    def body(s,y):
        w=s.R-s.L; s.label(s.L,y-8,label); y-=24
        for i in range(items):
            s.check(s.L,y-2); s.c.setStrokeColor(s.col('line')); s.c.line(s.L+16,y-4,s.R,y-4); y-=24
        y-=6
        if extra: s.notes(y,y-44)
    return body
def P_week(days,label='This week',cols=1):
    def body(s,y):
        w=s.R-s.L; n=len(days); gap=6; avail=y-44-70-gap*(n-1); h=avail/n
        for d in days:
            s.box(s.L,y,w,h,d); y-=h+gap
        s.notes(y-4,y-4-62)
    return body
def P_month(days=31):
    def body(s,y):
        w=s.R-s.L; cw=w/7; rows=6; avail=y-44-70; ch=(avail-18)/rows
        s.c.setFillColor(s.col('dark')); s.c.rect(s.L,y-18,w,18,stroke=0,fill=1); s.c.setFillColor(white); s.c.setFont('J7',8)
        for i,d in enumerate(['MON','TUE','WED','THU','FRI','SAT','SUN']): s.c.drawCentredString(s.L+cw*(i+.5),y-12,d)
        y-=18; s.c.setStrokeColor(s.col('line')); s.c.setLineWidth(.6)
        for r in range(rows):
            for k in range(7):
                s.c.setFillColor(white if (r+k)%2==0 else s.col('tint')); s.c.rect(s.L+cw*k,y-ch,cw,ch,stroke=1,fill=1)
            y-=ch
        s.c.setFillColor(s.col('dark')); s.c.setFont('J6',8); s.c.drawString(s.L,y-12,'Month: ____________________    Write the date in each box.')
        s.notes(y-18,y-18-52)
    return body
def P_cards(n,label_list,cols=2):
    def body(s,y):
        w=(s.R-s.L-8)/cols; rows=(n+cols-1)//cols; h=(y-44-(rows-1)*8)/rows
        for i in range(n):
            x=s.L+(i%cols)*(w+8); yy=y-(i//cols)*(h+8); s.box(x,yy,w,h,label_list[i%len(label_list)]); s.lines(x+8,yy-14,w-16,int((h-20)//20),20)
    return body
def build(sp,fmt,out):
    d=Doc(out,fmt,sp); names=[p['title'] for p in sp['pages']]
    d.cover(sp.get('sub',''),names,sp['tag'])
    for p in sp['pages']:
        d.page(p['title'],p.get('short',p['title']),p['body'])
    d.save()
def P_stars(rows,cols,label='Colour a star each time',rowlab='Goal'):
    def body(s,y):
        c=s.c; w=s.R-s.L; s.label(s.L,y-8,label); y-=26; rh=(y-60)/rows; lw=w*0.30; cw=(w-lw)/cols
        for r in range(rows):
            yy=y-r*rh
            c.setFillColor(white if r%2==0 else s.col('tint')); c.setStrokeColor(s.col('line')); c.rect(s.L,yy-rh,w,rh,stroke=1,fill=1)
            c.setFillColor(s.col('dark')); c.setFont('J6',8); c.drawString(s.L+6,yy-rh/2-3,f'{rowlab} {r+1}: ______')
            for k in range(cols):
                star_o(c,s.L+lw+cw*(k+.5),yy-rh/2,min(cw,rh)*0.36,s.sp['dark'])
                c.setStrokeColor(s.col('line')); c.setFillColor(white)
        s.notes(44+52,44+52-0) if False else None
    return body

def star_o(c,x,y,r,col):
    import math
    p=c.beginPath()
    for i in range(10):
        rr=r if i%2==0 else r*0.45; a=math.pi/2+i*math.pi/5
        (p.moveTo if i==0 else p.lineTo)(x+rr*math.cos(a),y+rr*math.sin(a))
    p.close(); c.setStrokeColor(HexColor(col)); c.setFillColor(white); c.setLineWidth(1.1); c.drawPath(p,stroke=1,fill=1)
def P_checklist(label,names,blanks=4):
    def body(s,y):
        s.label(s.L,y-8,label); y-=24
        for t in list(names)+['']*blanks:
            s.check(s.L,y-2); s.c.setStrokeColor(s.col('line')); s.c.line(s.L+16,y-4,s.R,y-4)
            if t:
                s.c.setFillColor(s.col('dark')); s.c.setFont('J6',10); s.c.drawString(s.L+22,y-1,t)
            y-=24
        y-=6; s.notes(y,y-44)
    return body

# لوحات وشهادات وشاشات مرسومة من جديد (بدون شعارات ولا أسماء ولا صور أشخاص)
import numpy as np,math,json,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random
random.seed(5);rng=np.random.default_rng(5);F='/home/claude/w/v7/fonts/'
fo=lambda n,s:ImageFont.truetype(F+n+'.ttf',s)
def tx(d,xy,t,f,s,c,an='mm'): d.text(xy,t,font=fo(f,int(s)),fill=c,anchor=an,direction='rtl')
def grad(w,h,a,b,ang=0):
    t=np.linspace(0,1,h)[:,None] if not ang else np.linspace(0,1,w)[None]; t=np.broadcast_to(t,(h,w))[...,None];return Image.fromarray((np.array(a)*(1-t)+np.array(b)*t).astype(np.uint8))
def noise(w,h,s=12): return cv2.resize(rng.normal(size=(h//s+2,w//s+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def grain(im,k,s=10): a=np.asarray(im).astype(np.float32)+(noise(im.width,im.height,s)*k)[...,None];return Image.fromarray(a.clip(0,255).astype(np.uint8))
AT={}
def reg(n,im): AT[n]=im.convert('RGB')
def mat(im,b,c): o=Image.new('RGB',(im.width+2*b,im.height+2*b),c);o.paste(im,(b,b));return o
# 1 رواق أعمدة
w,h=620,560;im=grad(w,h,(92,96,58),(150,150,104));d=ImageDraw.Draw(im)
for y in range(3): d.rectangle([0,60+y*20,w,66+y*20],fill=(112,110,74))
vx,vy=-160,330
for i in range(9):
    t=.78**i;x=w-20-(w-20-vx)*(1-t)*.98;ww=62*t+4;y0=vy-300*t;y1=vy+215*t;d.rectangle([x-ww*2.2,y0+80*t,x+ww*.2,y1-20*t],fill=(74,76,44));d.arc([x-ww*2.4,y0+40*t,x+ww*.3,y0+230*t],180,360,fill=(196,190,140),width=max(2,int(12*t)));d.rectangle([x-ww/2,y0,x+ww/2,y1],fill=(206,206,176));d.rectangle([x-ww/2,y0,x-ww/5,y1],fill=(160,160,126));d.rectangle([x-ww*.7,y0+70*t,x+ww*.7,y0+92*t],fill=(186,160,80));d.rectangle([x-ww*.7,y1-24*t,x+ww*.7,y1],fill=(190,186,150))
d.polygon([(0,h),(0,352),(w,520),(w,h)],fill=(150,148,120));d.polygon([(0,352),(w,520),(w,548),(0,364)],fill=(110,44,40))
for x,y,r in((90,70,46),(400,60,60),(250,120,24)): d.ellipse([x-r,y-r*.5,x+r,y+r*.5],fill=(250,246,214));[d.ellipse([x+r*math.cos(a)-5,y+r*.55*math.sin(a)+8,x+r*math.cos(a)+5,y+r*.55*math.sin(a)+24],fill=(255,252,232)) for a in np.linspace(0,6.28,10)]
reg('mosq',mat(grain(im.filter(ImageFilter.GaussianBlur(1.6)),5),46,(240,238,230)))
# 2 قماش ذهبي على أسود (زخرفة عامة بدون نص مقروء)
w,h=560,860;im=Image.new('RGB',(w,h),(20,22,26));d=ImageDraw.Draw(im);g1,g2,g3=(178,140,52),(214,180,86),(96,74,30);d.rounded_rectangle([18,20,w-60,h-150],22,fill=g3)
def med(x,y,r,k=8):
    d.ellipse([x-r,y-r,x+r,y+r],outline=g2,width=4);[d.ellipse([x+r*.55*math.cos(a)-r*.24,y+r*.55*math.sin(a)-r*.24,x+r*.55*math.cos(a)+r*.24,y+r*.55*math.sin(a)+r*.24],outline=g1,width=3) for a in np.linspace(0,6.283,k,endpoint=False)];d.ellipse([x-r*.3,y-r*.3,x+r*.3,y+r*.3],fill=g1)
def scr(x0,x1,y,hh):   # خطوط متشابكة تشبه التطريز
    for i in range(int((x1-x0)/9)): x=x0+i*9;d.line([(x,y+hh*random.uniform(.1,.9)),(x+random.uniform(-6,10),y+hh*random.uniform(0,1))],fill=random.choice((g1,g2)),width=3);d.arc([x-6,y+hh*.4,x+14,y+hh*.95],0,200,fill=g2,width=2)
for y,hh in((34,54),(170,34),(256,86),(430,30)): d.rounded_rectangle([96,y,w-138,y+hh],16,fill=(38,34,24),outline=g2,width=4);scr(112,w-156,y+4,hh-8)
for x in(150,250,350): med(x,128,34)
for k in range(9): med(56,62+k*72,28,6);med(w-98,62+k*72,28,6)
for x in(160,340): med(x,535,56,10)
d.polygon([(250,h-150),(200,470),(300,470)],fill=(120,52,20));d.rectangle([120,600,390,h],fill=(150,74,22));[d.rounded_rectangle([140+i*126,630,250+i*126,h-90],14,outline=(214,140,50),width=7) for i in range(2)];d.rectangle([100,h-80,410,h],fill=(214,150,60));[d.ellipse([x-9,h-60,x+9,h-30],fill=(255,232,170)) for x in range(110,420,36)]
reg('kis',mat(grain(im.filter(ImageFilter.GaussianBlur(1)),7,6),44,(240,238,230)))
# 3 ساحة من الأعلى مع مآذن
w,h=760,560;im=grad(w,h,(196,214,232),(168,150,130));d=ImageDraw.Draw(im)
for i in range(420): x=random.uniform(0,w);y=random.uniform(150,h);s=8+18*(y/h);c=random.choice(((150,132,118),(176,158,138),(122,108,104),(196,180,150)));d.rectangle([x,y-s,x+s*1.2,y],fill=c)
d.polygon([(0,190),(120,120),(260,170),(420,110),(600,160),(w,120),(w,210),(0,215)],fill=(136,122,118));d.polygon([(110,240),(620,210),(690,300),(560,420),(420,470),(230,440),(90,330)],fill=(196,170,120));d.polygon([(150,256),(600,232),(650,300),(540,392),(415,430),(250,404),(130,324)],fill=(168,156,160))
for i in range(5): d.ellipse([385-70*(1+i*.45),318-30*(1+i*.45),385+70*(1+i*.45),318+30*(1+i*.45)],outline=(200,192,196),width=3)
d.polygon([(360,278),(396,270),(420,280),(420,326),(386,338),(360,324)],fill=(24,22,24));d.line([(360,292),(386,302),(420,292)],fill=(210,170,70),width=5)
for x,y,s in((70,250,1.2),(120,232,1.),(610,200,1.),(660,212,1.1),(705,240,1.2),(300,180,.7),(480,172,.7)): d.rectangle([x-7*s,y-110*s,x+7*s,y+50*s],fill=(232,222,196));[d.rectangle([x-12*s,y+k*s,x+12*s,y+(k+7)*s],fill=(204,178,120)) for k in(-80,-40,10)];d.polygon([(x-7*s,y-110*s),(x+7*s,y-110*s),(x,y-140*s)],fill=(204,170,80))
d.polygon([(230,440),(420,470),(560,420),(570,480),(420,532),(225,500)],fill=(206,176,92));[d.rectangle([240+i*24,466+(i if i<8 else 16-i)*4,252+i*24,496+(i if i<8 else 16-i)*4],fill=(110,84,44)) for i in range(13)]
reg('har',mat(grain(im.filter(ImageFilter.GaussianBlur(2)),7,7),40,(238,240,232)))
# 4 قبة الصخرة رسم
w,h=560,640;im=grad(w,h,(198,212,240),(222,240,232));d=ImageDraw.Draw(im)
for i in range(7):
    for k in range(18): a=k/18*6.283;x,y=430+math.cos(a)*(40+i*0),0
for x,y,r in((430,130,92),(500,220,70),(360,190,60)): d.ellipse([x-r,y-r,x+r,y+r],fill=(236,246,248));[d.ellipse([x+r*math.cos(a)-13,y+r*math.sin(a)-13,x+r*math.cos(a)+13,y+r*math.sin(a)+13],fill=(236,246,248)) for a in np.linspace(0,6.28,22)]
def arab(x,y,s,c,wd=9):
    for m in(1,-1):
        for r in(.35,.62,.9): d.arc([x+m*s*.35-s*r*.5,y-s*r*.5,x+m*s*.35+s*r*.5,y+s*r*.5],0,360,fill=c,width=wd)
arab(130,120,150,(246,248,255));arab(130,520,150,(170,222,190),10);d.ellipse([60,240,200,420],fill=(40,54,58))
d.ellipse([190,250,440,540],fill=(150,226,196));[d.ellipse([315+125*math.cos(a)-17,395+145*math.sin(a)-17,315+125*math.cos(a)+17,395+145*math.sin(a)+17],fill=(150,226,196)) for a in np.linspace(0,6.28,26)]
d.rectangle([106,350,366,470],fill=(92,128,186));d.rectangle([106,350,366,366],fill=(150,176,214));[ (d.rounded_rectangle([116+i*36,384,140+i*36,440],12,fill=(56,78,130)),d.rectangle([110+i*36,440,114+i*36,500],fill=(226,216,190))) for i in range(7)];d.rounded_rectangle([212,392,260,470],22,fill=(40,46,60))
d.rectangle([146,318,326,352],fill=(214,206,180));[d.rectangle([152+i*20,322,162+i*20,346],fill=(120,150,196)) for i in range(9)];d.pieslice([138,190,334,440],180,360,fill=(222,172,52));d.pieslice([160,196,260,434],180,300,fill=(246,206,96));[d.arc([138+i*14,190,334-i*14,440],180,360,fill=(196,142,34),width=2) for i in range(1,7)];d.line([(236,190),(236,160)],fill=(150,110,40),width=5);d.ellipse([228,150,244,166],outline=(150,110,40),width=4)
arab(300,560,84,(40,44,56),6);arab(420,560,96,(84,100,170),6)
o=mat(grain(im.filter(ImageFilter.GaussianBlur(.8)),2),54,(240,232,212));reg('dome',mat(o,50,(122,74,66)))
# 5 حشوة الإطارات الذهبية: زخرفة بدل الصور
w,h=300,440;im=grad(w,h,(44,32,24),(24,20,18));d=ImageDraw.Draw(im)
for r,c,wd in((104,(150,112,48),5),(76,(190,150,70),4),(40,(150,112,48),4)):
    for o in(0,45): p=[(150+r*math.cos(math.radians(a+o)),220+r*math.sin(math.radians(a+o))) for a in(0,90,180,270)];d.polygon(p,outline=c,width=wd)
d.rectangle([22,22,w-22,h-22],outline=(130,96,44),width=4);reg('fri',grain(im,2))
def lines(d,x0,x1,y0,y1,st,c,wd=2,ce=False,k=1.):
    y=y0
    while y<y1: L=(x1-x0)*random.uniform(.55,1)*k;a=(x0+x1)/2-L/2 if ce else x1-L;d.line([(a,y),(a+L,y)],fill=c,width=wd);y+=st
# 6 درع
w,h=420,420;im=Image.new('RGB',(w,h),(18,18,20));d=ImageDraw.Draw(im)
def shp(k): q=[(-1,-.72),(-.55,-.80),(0,-1),(.55,-.80),(1,-.72),(1,.05),(.72,.55),(0,1),(-.72,.55),(-1,.05)];return [(210+x*k*190,214+y*k*196) for x,y in q]
d.polygon(shp(1.),fill=(196,156,70));d.polygon(shp(.955),fill=(24,22,20));d.polygon(shp(.90),fill=(214,176,92))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',52);d.text((210,150),'CERTIFIED',font=f,fill=(26,22,18),anchor='mm');f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);d.text((210,205),'GOLDEN',font=f,fill=(26,22,18),anchor='mm');d.text((210,240),'TECH SCHOOL',font=f,fill=(26,22,18),anchor='mm');[d.line([(180,300+i*14),(240,300+i*14)],fill=(90,70,34),width=3) for i in range(2)]
a=np.asarray(im).astype(float);a+=((np.linspace(-1,1,w)[None]+np.linspace(-1,1,h)[:,None])*-12)[...,None]*(a.sum(2,keepdims=True)>260);reg('shd',Image.fromarray(a.clip(0,255).astype(np.uint8)))
# 7 لوحات ذهبية وشهادات
def plate(w,h,bg,ink,t,sub,brd=None,seed=1,ts=.15,edge=None):
    random.seed(seed);im=grad(w,h,[min(255,int(c*1.05)) for c in bg],[int(c*.94) for c in bg]);d=ImageDraw.Draw(im)
    if brd: d.rectangle([w*.035,w*.035,w*.965,h-w*.035],outline=brd,width=max(2,int(w*.012)))
    if edge: [d.polygon(p,fill=c) for p,c in edge]
    tx(d,(w/2,h*.24),t,'amiri-arabic-700',w*ts,sub);lines(d,w*.14,w*.86,h*.38,h*.86,h*.052,ink,max(2,int(h*.008)),True);d.ellipse([w*.44,h*.88,w*.56,h*.88+w*.12],outline=ink,width=2);return im
G=(232,196,104)
im=plate(420,480,G,(60,48,22),'شكر وتقدير',(60,110,50),None,2,.16);d=ImageDraw.Draw(im)
for yy in range(0,84,14):
    for xx in range(0,420,14): d.ellipse([xx,yy,xx+9,yy+9],fill=(110,84,34))
d.ellipse([170,8,250,88],fill=(222,186,96),outline=(110,84,34),width=4);d.rectangle([0,84,420,90],fill=(150,116,50));reg('pl1',im)
reg('pl2',plate(300,400,G,(70,54,26),'شكر وتقدير',(150,40,34),(150,116,50),3,.17))
reg('pl3',plate(300,340,(236,200,96),(70,54,26),'شكر وتقدير',(150,60,40),None,4,.17))
cw,ch=360,480;reg('ce1',plate(cw,ch,(238,238,234),(120,124,130),'شهادة',(60,70,96),None,5,.18,[([(0,0),(150,0),(0,150)],(44,92,140)),([(0,150),(150,0),(176,0),(0,176)],(120,170,90))]))
reg('ce2',plate(480,340,(240,240,240),(130,130,136),'شهادة شكر',(80,60,110),None,6,.11,[([(0,0),(90,0),(0,90)],(90,150,140)),([(480,340),(390,340),(480,250)],(190,120,150))]))
reg('ce3',plate(480,340,(242,242,240),(120,120,126),'شكر وتقدير',(120,84,40),(70,120,110),7,.11,[([(0,0),(70,0),(0,70)],(40,70,66)),([(480,0),(410,0),(480,70)],(130,40,50))]))
reg('ce4',plate(cw,ch,(240,242,242),(120,130,134),'شكر وتقدير',(50,60,64),None,8,.17,[([(0,480),(360,480),(360,400),(180,440),(0,420)],(60,150,146))]))
reg('ce5',plate(cw,ch,(240,240,246),(110,112,130),'شهادة',(50,60,120),None,9,.18,[([(0,0),(360,0),(360,40),(200,60),(0,30)],(110,104,176)),([(0,480),(360,480),(360,430),(160,452),(0,440)],(110,104,176))]))
w,h=260,460;im=grad(w,h,(74,48,36),(56,34,26));d=ImageDraw.Draw(im);tx(d,(w/2,110),'شكرًا','amiri-arabic-700',118,(226,186,96));d.rectangle([0,214,w,238],fill=(206,166,80));lines(d,36,224,276,420,22,(214,180,110),3,True);reg('shk',im)
# 8 أوراق ودفتر وشاشات وأزرار
for n,s,hd in(('pp1',11,(60,64,74)),('pp2',12,(40,86,160)),('pp3',13,(90,40,110))):
    random.seed(s);im=Image.new('RGB',(320,440),(246,246,244));d=ImageDraw.Draw(im);d.rectangle([200,24,292,34],fill=hd);lines(d,30,292,60,410,17,(150,152,158),2);n=='pp1' and [d.line([(30,y),(292,y)],fill=(170,172,178),width=1) for y in range(230,400,14)];reg(n,im)
im=Image.new('RGB',(220,360),(244,247,252));d=ImageDraw.Draw(im);d.rectangle([0,0,220,20],fill=(40,96,170));d.rounded_rectangle([20,34,200,78],8,fill=(40,96,170));tx(d,(110,55),'التقويم الدراسي','tajawal-arabic-700',22,(255,255,255));[[d.rectangle([20+c*46,96+r*26,62+c*46,118+r*26],fill=random.choice(((206,222,244),(120,164,214),(228,232,238),(64,112,180)))) for c in range(4)] for r in range(9)];reg('cal',im)
w,h=640,400;im=grad(w,h,(70,150,160),(60,120,96));d=ImageDraw.Draw(im)
for y0,c,s in((150,(76,132,126),70),(200,(48,104,84),60),(260,(34,84,54),40)): p=[(0,h)]+[(x,y0+s*math.sin(x/90+y0)*.5+s*.3*math.sin(x/37+y0)) for x in range(0,w+20,20)]+[(w,h)];d.polygon(p,fill=c)
d.polygon([(150,300),(420,270),(470,400),(60,400)],fill=(96,170,160));d.ellipse([70,220,190,330],fill=(30,70,40));d.rectangle([124,310,134,380],fill=(70,50,36));[[d.rounded_rectangle([w-40-c*46,20+r*56,w-14-c*46,46+r*56],4,fill=random.choice(((230,190,80),(90,140,220),(220,220,226),(200,90,70)))) for c in range(3)] for r in range(6)];d.rectangle([0,h-16,w,h],fill=(26,34,44));reg('scr',grain(im,3))
def kb(w,h,bg,key):
    im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);r=6;kh=(h-18)/r
    for j in range(r):
        x=8
        while x<w-14:
            kw=kh*(1. if j and j<5 else .92)*(random.choice((1,1,1,1,1.6)) if j in(3,4) else 1);kw=kh*5 if j==5 and w*.24<x<w*.3 else kw;x1=min(x+kw-3,w-9)
            if x1-x>5: d.rounded_rectangle([x,9+j*kh,x1,9+(j+1)*kh-3],3,fill=key);d.line([(x+4,14+j*kh),(x+8,14+j*kh)],fill=(150,152,156),width=2)
            x+=kw
    return im
reg('kb',kb(640,200,(20,21,23),(38,39,42)))
im=Image.new('RGB',(120,150),(30,31,34));d=ImageDraw.Draw(im);d.rectangle([10,8,110,40],fill=(120,140,130));[[d.rounded_rectangle([14+c*33,52+r*23,40+c*33,68+r*23],3,fill=(190,192,196)) for c in range(3)] for r in range(4)];reg('phk',im)
im=grad(300,300,(236,240,248),(226,232,244));d=ImageDraw.Draw(im);d.polygon([(0,60),(120,110),(200,70),(300,130),(300,260),(180,220),(90,250),(0,200)],fill=(38,86,186));d.polygon([(0,90),(130,136),(210,100),(300,160),(300,190),(200,134),(120,170),(0,120)],fill=(110,160,226));reg('tis',im)
im=grad(260,120,(150,205,235),(90,160,220));d=ImageDraw.Draw(im);d.polygon([(0,90),(60,60),(130,86),(200,50),(260,80),(260,120),(0,120)],fill=(60,120,190));d.ellipse([110,20,150,60],fill=(255,255,255));reg('wat',im)
im=grain(Image.new('RGB',(256,340),(84,86,90)),7,3);d=ImageDraw.Draw(im);d.rectangle([222,0,232,340],fill=(48,50,54));reg('nbk',im)
im=grain(Image.new('RGB',(400,300),(122,146,116)),5,16);reg('mat',im)
im=Image.new('RGB',(300,420),(24,158,96));d=ImageDraw.Draw(im);lines(d,40,270,50,390,20,(40,140,92),2);reg('fol',grain(im,3,20))
# مشهد الجدار الزجاجي من جهة غرفة الاجتماعات: ظلال اللي ملاصق للزجاج
W_,H_=1024,420;im=grad(W_,H_,(150,154,140),(118,116,100));d=ImageDraw.Draw(im);X=lambda y:int((y-.375)/6.375*W_);Z=lambda z:int(H_-z/2.62*H_)
d.rectangle([0,0,X(1.0),H_],fill=(112,104,92));d.rectangle([X(2.42),Z(1.12),X(2.9),H_],fill=(104,102,88));d.rectangle([X(4.5),Z(1.12),X(4.98),H_],fill=(104,102,88));d.rectangle([X(2.9),Z(.86),X(4.5),H_],fill=(96,92,78));[d.line([X(2.9)+i*64,Z(.80),X(2.9)+i*64,Z(.1)],fill=(84,80,68),width=3) for i in range(1,4)]
for a,b,z0,z1,c in((4.48,4.96,1.12,1.52,(84,100,104)),(4.1,4.46,.86,1.3,(150,150,120)),(3.0,3.3,.86,1.3,(120,112,96)),(2.5,2.9,1.12,1.5,(150,152,150))): d.rectangle([X(a),Z(z1),X(b),Z(z0)],fill=c)
d.polygon([(X(5.2),Z(2.05)),(X(5.3),Z(2.05)),(X(5.44),Z(.5)),(X(5.06),Z(.5))],fill=(96,140,104))
im=im.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(im);[d.rectangle([X(3.7+o-.25),Z(2.27),X(3.7+o+.25),Z(1.55)],fill=(168,190,174),outline=(188,206,192)) for o in(-.52,0,.52)];reg('mnb',grain(im,2,40))
# ---- ترصيص الأطلس
S=2048;at=Image.new('RGB',(S,S),(90,90,90));ks=sorted(AT,key=lambda k:-AT[k].height);x=y=rh=0;uv={}
sc=1.0
def layout(sc):
    x=y=rh=0;o={}
    for k in ks:
        w,h=int(AT[k].width*sc)+8,int(AT[k].height*sc)+8
        if x+w>S: x=0;y+=rh;rh=0
        if y+h>S: return None
        o[k]=(x+4,y+4,w-8,h-8);x+=w;rh=max(rh,h)
    return o
while layout(sc) is None: sc*=.98
L=layout(sc)
for k,(x,y,w,h) in L.items(): i=AT[k].resize((w,h),Image.LANCZOS);at.paste(i.resize((w+8,h+8)),(x-4,y-4));at.paste(i,(x,y));uv[k]=[round(v,5) for v in((x+.5)/S,1-(y+h-.5)/S,(x+w-.5)/S,1-(y+.5)/S)]+[AT[k].width/AT[k].height]
at.save('tex/atl.jpg',quality=90);json.dump(uv,open('atl.json','w'));print('scale',round(sc,2))
# ---- زجاج النجوم: طريقة هانكن على مضلعات عشرية
ap=.5/math.tan(math.pi/10);SC=.235/ap*1.0   # نصف المسافة بين المراكز بالمتر
def poly10(c): R=.5/math.sin(math.pi/10);return [(c[0]+R*math.cos(math.radians(18+36*k)),c[1]+R*math.sin(math.radians(18+36*k))) for k in range(10)]
v1=np.array((2*ap*math.cos(math.radians(36)),2*ap*math.sin(math.radians(36))));v2=np.array((2*ap*math.cos(math.radians(108)),2*ap*math.sin(math.radians(108))))
SEG=[]
def rays(P,th,full=None):
    n=len(P);P=np.array(P);R=[]
    for i in range(n):
        a,b=P[i],P[(i+1)%n];m=(a+b)/2;t=(b-a)/np.linalg.norm(b-a);nn=np.array((-t[1],t[0]))
        for s in(1,-1): R.append((i,m,s*t*math.cos(th)+nn*math.sin(th)))
    return R
def isec(p,d,q,e):
    k=d[0]*e[1]-d[1]*e[0]
    if abs(k)<1e-9: return None
    r=q-p;return (r[0]*e[1]-r[1]*e[0])/k,(r[0]*d[1]-r[1]*d[0])/k
for i in range(-6,7):
    for j in range(-6,7):
        c=i*v1+j*v2
        if abs(c[0])*SC>1.3 or abs(c[1])*SC>1.9: continue
        P=np.array(poly10(c));M=[(P[k]+P[(k+1)%10])/2 for k in range(10)];_=0
        for k in range(10):
            a,b=M[k],M[(k+4)%10];mid=(a+b)/2;h=np.linalg.norm(mid-c);cut=h*math.tan(math.radians(36));L_=np.linalg.norm(b-a);u=(b-a)/L_;SEG.append((a,mid-u*cut));SEG.append((mid+u*cut,b))
        # الفجوة (فراشة) تحت كل مضلع
        A0=poly10(c);A1=poly10(c+v1);A2=poly10(c+v2);A3=poly10(c+v1+v2)
        pts=[p for q in(A0,A1,A2,A3) for p in q];ctr=c+(v1+v2)/2;near=[];[near.append(p) for p in pts if np.hypot(*(np.array(p)-ctr))<1.4 and not any(np.hypot(p[0]-q[0],p[1]-q[1])<1e-6 for q in near)]
        near.sort(key=lambda p:math.atan2(p[1]-ctr[1],p[0]-ctr[0]))
        if len(near)==6:
            R=rays(near,math.radians(72));cand=[]
            for a in range(len(R)):
                for b in range(a+1,len(R)):
                    if R[a][0]==R[b][0]: continue
                    q=isec(R[a][1],R[a][2],R[b][1],R[b][2])
                    if q and q[0]>1e-6 and q[1]>1e-6 and q[0]<1.6 and q[1]<1.6: cand.append((q[0]+q[1],a,b,q))
            us=set()
            for _,a,b,q in sorted(cand,key=lambda z:z[0]):
                if a in us or b in us: continue
                us|={a,b};p=R[a][1]+R[a][2]*q[0];SEG.append((R[a][1],p));SEG.append((R[b][1],p))
def glass(w,h,W,H,lw,fn):
    s=2;im=Image.new('L',(W*s,H*s),255);d=ImageDraw.Draw(im);k=W*s/w
    for a,b in SEG: p=[(W*s/2+q[0]*SC*k,H*s/2-q[1]*SC*k) for q in(a,b)];d.line(p,fill=0,width=int(lw*k));[d.ellipse([x-lw*k/2,y-lw*k/2,x+lw*k/2,y+lw*k/2],fill=0) for x,y in p]
    im.resize((W,H),Image.LANCZOS).save(fn,quality=92)
glass(1.0,2.0,1024,2048,.019,'tex/star.jpg')

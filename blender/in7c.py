# ================= تحت الساحات: الكراج، المسرح، المصلى، الوضوء (منسوبها -3.6) =================
zone7('D');CZ=-.40;HF=[];GX0,GX1,GY0=26.4,100.4,11.4
MAT.update(crmt=((.87,.82,.73),.25,'gtile'));M['crmt']=mkmat('crmt');MI['crmt']=MAT['crmt']
for a in((GX0,GX1,GY0,34.2),(GX0,61.8,34.2,41.4),(86.2,GX1,34.2,36.2),(GX1,105.4,28.5,36.2)): flr('epox',*a,GZ);cei('slab',*a,CZ)
GW_=lambda F,a,b,D=(): iwallf(F,Paint(lambda u,z:'gwl' if z>.12 else 'coolr',(),(.12,)),a,b,0,CZ-GZ,[(u,0,w,2.15) for u,w in D])
Fg=lambda s,x,y:{'S':Fr((0,y,GZ),(1,0,0),(0,1,0)),'N':Fr((0,y,GZ),(1,0,0),(0,-1,0)),'W':Fr((x,0,GZ),(0,1,0),(1,0,0)),'E':Fr((x,0,GZ),(0,1,0),(-1,0,0))}[s]
LFX=EVX[1]+EVW/2
GW_(Fg('S',0,GY0),GX0,GX1,[(35.4,1.05)]);GW_(Fg('W',GX0,0),GY0,41.4,[(30.0,1.05)]);GW_(Fg('N',0,41.4),GX0,61.8);GW_(Fg('E',61.8,0),34.2,41.4);GW_(Fg('N',0,34.2),61.8,86.2,[(66.0,2.0),(83.6,1.05)]);GW_(Fg('W',86.2,0),34.2,36.2);GW_(Fg('N',0,36.2),86.2,105.4,[(88.6,1.05),(97.0,1.05)]);GW_(Fg('E',GX1,0),GY0,28.5);GW_(Fg('E',105.4,0),28.5,36.2);GW_(Fg('S',0,28.5),GX1,100.7)
# رصيف مبلط على طول الجدار الجنوبي
def walkway(x0,x1,y0,y1,h=.15): w_.box('conc',x0,x1,y0,y1,GZ,GZ+h,'curbt');HF.append([x0,x1,y0,y1,GZ+h])
walkway(GX0,LFX-1.35,GY0,12.5);walkway(LFX+1.35,GX1,GY0,12.5);walkway(GX0,27.3,12.5,33.9);walkway(61.8,86.2,33.3,34.2)
door('x',35.4,GY0-.1,'gp',1,1,.2,0,'ممر الاستقبال',GZ+.15,'grd');AT(36.6,GY0,0,lambda:pic('g_cor',0,.02,1.55),z=GZ+.15)
door('y',GX0-.1,30.0,'gp',1,-1,.2,0,'ممر المصلى',GZ+.15,'grd');AT(GX0,31.3,-90,lambda:pic('toPrayL',0,.02,1.25),z=GZ+.15);AT(GX0,14.0,-90,extg,z=GZ+.15)
door('x',66.0,34.3,'ww',2,1,.2,0,'المسرح',GZ+.15 if 0 else GZ,'cwhi');AT(68.2,34.2,180,lambda:pic('g_thea',0,.02,1.75),z=GZ+.15);door('x',83.6,34.3,'dk',1,1,.2,1,'باب المسرح الثاني',GZ,'dkf')
HF.append([64.8,67.2,33.3,34.6,GZ+.15]);HF.pop()   # مدخل المسرح بمستوى الأرض
door('x',88.6,36.3,'gp',1,1,.2,0,'غرفة المولد',GZ,'grd');AT(87.3,36.2,180,lambda:pic('g_gen',0,.02,1.6),z=GZ);door('x',97.0,36.3,'gp',1,1,.2,1,'المستودع',GZ,'grd')
# صندوق المصعد داخل الكراج
def liftbox():
    x0,x1,y1=LFX-1.35,LFX+1.35,13.45
    GW_(Fr((x0,0,GZ),(0,1,0),(-1,0,0)),GY0,y1);GW_(Fr((x1,0,GZ),(0,1,0),(1,0,0)),GY0,y1);F=Fr((0,y1,GZ),(1,0,0),(0,1,0));iwallf(F,Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2)),x0,x1,0,CZ-GZ,[(LFX,0,1.12,2.12)]);lift7(LFX,y1,-1,GZ);AT(LFX,y1,0,lambda:pic('g_ele',0,.02,2.60),z=GZ);HF.append([x0,x1,GY0,12.5,GZ])
liftbox()
# الأعمدة والمواقف
CXs=[34.2+7.8*k for k in range(9)]
for x in CXs:
    for y in(18.6,27.8): gcol(x,y)
    if x<60: gcol(x,34.6)
bay(34.2,96.6,18.75,23.2,GZ,24,2.6,1,1);bay(34.2,96.6,23.2,27.65,GZ,24,2.6,None,-1);bx('ylin',34.2,96.6,23.15,23.25,GZ+.002,GZ+.005);bay(42.0,60.2,34.75,39.3,GZ,7,2.6,None,1);bx('ylin',42,60.2,39.25,39.35,GZ+.002,GZ+.005)
def arrow(x,y,d):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d));f=lambda P:q.poly('ylin',[(x+a*c-b*s,y+a*s+b*c,GZ+.005) for a,b in P]);f([(-1.1,-.08),(.4,-.08),(.4,.08),(-1.1,.08)]);f([(.4,-.28),(1.1,0),(.4,.28)])
for x in(40,56,72,88): arrow(x,15.4,180);arrow(x,31.0,0)
Rc7=random.Random(9);CC7=['cwhi','cblk','cgry','csil','cblu','cred','cwhi','csil','cgry']
def pcar(x,y,d,c,k): AT(x,y,d,car,c,k,z=GZ,c=1)
ks=['sedan','suv','sedan','sedan','suv']
for i in range(24):
    x=34.2+2.6*(i+.5)
    if Rc7.random()<.58: pcar(x,21.0+Rc7.uniform(-.1,.1),Rc7.choice([90,90,270]),Rc7.choice(CC7),Rc7.choice(ks))
    if Rc7.random()<.52: pcar(x,25.4+Rc7.uniform(-.1,.1),Rc7.choice([270,270,90]),Rc7.choice(CC7),Rc7.choice(ks))
for i,x in enumerate((29.8,32.6,36.0,39.0)): pcar(x,37.5,270,'cbus' if i<3 else 'cwhi','bus' if i<3 else 'van')
for i in(0,2,3,5): pcar(42+2.6*(i+.5),37.0,270,Rc7.choice(CC7),['van','sedan','suv','sedan','sedan','van'][i])
AT(33.0,41.4,180,lambda:pic('g_bus',0,.03,2.2),z=GZ)
def hang_sign(x,y,k,d): AT(x,y,d,lambda:(bx('blk2',-UVA[k][4]/2-.02,UVA[k][4]/2+.02,-.02,.02,-.02,UVA[k][5]+.02),pic(k,0,.021,0),[cy('blk2',(s*UVA[k][4]*.4,0,UVA[k][5]),(s*UVA[k][4]*.4,0,.52),.006,n=4) for s in(-1,1)]),z=CZ-.95);AT(x,y,d+180,lambda:pic(k,0,.021,0),z=CZ-.95)
hang_sign(75.0,18.0,'mgmt',0);hang_sign(97.6,31.2,'g_exit',90);hang_sign(30.5,31.0,'toPray',90);hang_sign(60.0,31.0,'g_thea',90)
# الإنارة والتمديدات
for i in range(14): tubel(30+5.4*i,15.5,CZ-.32,'x',1.3,72);tubel(30+5.4*i,31.0,CZ-.32,'x',1.3,72)
for i in range(9): tubel(38.1+7.8*i if i<8 else 98.3,23.2,CZ-.32,'x',1.3,96)
for x in(31,37,45,53,59): tubel(x,38.0,CZ-.32,'x',1.3,72)
tubel(103,32.5,CZ-.32,'y',1.3,64)
for y,z,m,r in((17.6,CZ-.22,'pipr',.055),(17.35,CZ-.18,'pipw',.045),(28.9,CZ-.22,'pipr',.055),(29.2,CZ-.18,'pipw',.045),(33.0,CZ-.2,'pipw',.06)):
    cy(m,(GX0+.2,y,z),(GX1-.2,y,z),r,n=9);[bx('blk2',x-.012,x+.012,y-r-.01,y+r+.01,z-r-.015,CZ) for x in range(30,100,8)]
for x in range(33,99,8):
    cy('pipr',(x,17.6,CZ-.22),(x,28.9,CZ-.22),.030,n=7)
    for y in(20.5,25.8): sprk(x,y,CZ-.25)
rduct(GX0+.4,60.0,13.4,CZ-.52,.8,.42);rduct(64,GX1-9.6,13.4,CZ-.52,.8,.42);rduct(62.0,100,32.5,CZ-.50,.7,.40)
for y0 in(14.6,29.9):   # حامل كيابل
    for s in(-.2,.2): bx('blk2',GX0+.5,GX1-.5,y0+s-.012,y0+s+.012,CZ-.20,CZ-.13)
    x=GX0+.8
    while x<GX1-.6: bx('blk2',x,x+.03,y0-.2,y0+.2,CZ-.20,CZ-.185);x+=.5
for x,y in((33.55,18.6),(57.0,27.8),(80.4,18.6),(88.2,27.8)): AT(x,y,90,extg,z=GZ)
for x,y in((28.2,20.0),(61.0,33.75),(99.7,24.0)): cy('blk2',(x,y,GZ+(.15 if x<62 else 0)),(x,y,GZ+.75),.17,.21,n=20);cy('yelc',(x,y,GZ+.70),(x,y,GZ+.75),.215,n=20)
for x in(62.4,63.4,69.6,70.6): cy('yelc',(x,33.15,GZ),(x,33.15,GZ+.9),.05,n=12);cy('blk2',(x,33.15,GZ+.45),(x,33.15,GZ+.6),.052,n=12);col(x-.06,x+.06,33.09,33.21,GZ,GZ+.9)
bx('acgrill',GX1-.1,105.3,28.75,29.0,GZ+.002,GZ+.004);[bx('steelp',GX1+.12*i,GX1+.12*i+.03,28.75,29.0,GZ+.004,GZ+.008) for i in range(41)]
# ---------- المنحدر من بوابة «مواقف دخول»
RX0,RX1=100.7,105.4;RYa,RYb=2.2,28.5;rz=lambda y:.045 if y<=RYa else GZ if y>=RYb else .045+(GZ-.045)*(y-RYa)/(RYb-RYa);rc=lambda y:2.95 if y<=8.2 else CZ if y>=25 else 2.95+(CZ-2.95)*(y-8.2)/16.8;Ys=[1.32,RYa]+[RYa+(RYb-RYa)*k/14 for k in range(1,14)]+[8.2,25.0,RYb];Ys=sorted(set(Ys))
for a,b in zip(Ys,Ys[1:]):
    w_.poly('conc',[(RX0,a,rz(a)),(RX1,a,rz(a)),(RX1,b,rz(b)),(RX0,b,rz(b))]);w_.poly('slab',[(RX0,a,rc(a)),(RX0,b,rc(b)),(RX1,b,rc(b)),(RX1,a,rc(a))]);w_.poly('gwl',[(RX0,b,rz(b)),(RX0,a,rz(a)),(RX0,a,rc(a)),(RX0,b,rc(b))][::-1]);w_.poly('gwl',[(RX1,a,rz(a)),(RX1,b,rz(b)),(RX1,b,rc(b)),(RX1,a,rc(a))][::-1])
    for x0,x1 in((RX0,RX0+.35),(RX1-.35,RX1)): w_.poly('curbt',[(x0,a,rz(a)+.14),(x1,a,rz(a)+.14),(x1,b,rz(b)+.14),(x0,b,rz(b)+.14)]);xe=x1 if x0==RX0 else x0;P=[(xe,a,rz(a)),(xe,b,rz(b)),(xe,b,rz(b)+.14),(xe,a,rz(a)+.14)];w_.poly('yelc',P if x0==RX0 else P[::-1])
col(100.35,RX0+.05,1.25,28.5,GZ,3.2);col(RX1-.05,105.75,1.25,28.5,GZ,3.2)
for k in range(60): y=4.0+k*.4;y<27.5 and bx('coolr',RX0+.5,RX1-.5,y,y+.012,rz(y+.01)+.001,rz(y+.01)+.006)
for y in(4.5,9.5,14.5,19.5,24.5): z=rc(y)-.10;bx('lampg',102.4,103.7,y-.07,y+.07,z-.02,z);bx('cwhi',102.38,103.72,y-.09,y+.09,z,z+.08);LMP.append(('D',103.05,y,z-.05,1.3,.14,30,(.90,.96,1)))
AT(RX0,6.0,-90,lambda:pic('g_exit',0,.02,0,1.6,.36),z=rz(6)+1.5)
# ---------- المولد
room(86.4,93.0,36.4,41.4,GZ,CZ-GZ,'gwl','conc','slab',[('S',88.6,1.05)],sk=None);tubel(89.7,38.9,CZ-.3,'x',1.3,20)
def gen(): bx('blk2',-1.5,1.5,-.55,.55,.0,.22);bx('gener',-1.4,.7,-.45,.45,.22,1.25);bx('blk2',.72,1.35,-.5,.5,.25,1.35);[bx('coolr',1.36,1.365,-.45,.45,.30+.08*i,.33+.08*i) for i in range(12)];cy('gener',(-1.4,0,.8),(-1.9,0,.8),.34,n=20);tube('duct',[(-.4,0,1.25),(-.4,0,2.0),(-.4,.8,2.4),(-.4,2.2,2.4)],.09,10);bx('cwhi',-.9,-.4,-.47,-.45,.6,1.0);[cy('kred' if i else 'sgreen',(-.8+.12*i,-.47,.8),(-.8+.12*i,-.485,.8),.025,n=10) for i in range(3)]
AT(90.2,39.2,0,gen,c=1);AT(92.95,38,90,extg,z=GZ);AT(86.42,39.5,-90,lambda:(bx('steelp',-.6,.6,0,.25,.4,2.0),bx('sn2',-.08,.08,.25,.253,1.2,1.36)))
# ================= المسرح =================
TX0,TX1,TY0,TY1,TH=62.0,86.0,34.4,44.4,3.05
room(TX0,TX1,TY0,TY1,GZ,TH,{'*':'iwall','E':'wdp'},'ptile','iceil',[('S',66.0,2.0),('S',83.6,1.05)]);lights(TX0,TX1,TY0,TY1,GZ+TH,8,3,24,False);[vent(x,y,GZ+TH) for x in(65,71,77,83) for y in(37.7,41.1)]
SXa,SH=81.6,.30;w_.box('wdd',SXa,TX1,35.4,43.4,GZ,GZ+SH,'lam');HF.append([SXa,TX1,35.4,43.4,GZ+SH]);bx('chrome',SXa-.012,SXa,35.4,43.4,GZ+SH-.03,GZ+SH);HF.append([SXa-.32,SXa,38.6,40.2,GZ+.15]);w_.box('wdd',SXa-.32,SXa,38.6,40.2,GZ,GZ+.15,'lam')
for y in[35.4+.8*k for k in range(11)]: bx('lat',TX1-.012,TX1,y-.006,y+.006,GZ+SH,GZ+TH)
for y0,y1 in((34.42,35.4),(43.4,44.38)): w_.box('wdp',85.0,TX1,y0,y1,GZ,GZ+TH)
AT(TX1-.01,39.4,90,tv,2.4,1.35,1.35,z=GZ+SH);AT(83.9,39.4,90,ltable,3.4,.8,z=GZ+SH,c=1);[AT(84.75,y,90,cchair,z=GZ+SH) for y in(38.4,39.4,40.4)];AT(83.35,39.9,90,mic,z=GZ+SH+.76);AT(83.35,38.8,90,mic,z=GZ+SH+.76);AT(82.6,36.4,90,lectern,z=GZ+SH,c=1);AT(82.45,36.4,90,lambda:mic(),z=GZ+SH+1.2)
for y in(36.0,42.8): AT(85.4,y,0,plant,2.0,'wdd',.2,.45,44,int(y),.6,z=GZ+SH)
AT(85.6,41.9,90,rollup,'u_blue',z=GZ+SH);AT(85.6,37.0,90,rollup,'u_vio',z=GZ+SH);AT(83.0,43.0,180,lambda:None)
TB=[(x,y) for x in(64.9,68.1,71.3,74.5,77.7) for y in(36.9,39.7,42.4) if not(x<65.5 and y<37.5) and not (x==68.1 and y==36.9)]
for x,y in TB: AT(x,y,0,rtable,c=1);[AT(x+math.cos(a)*1.18,y+math.sin(a)*1.18,math.degrees(a)+90,cchair) for a in [k*math.pi/3+.3 for k in range(6)]]
for x in(64.5,72,79.5): AT(x,TY1,180,split);AT(x+1.6,TY1,180,spkr)
for x in(70,78): AT(x,TY0,0,spkr)
AT(63.0,TY1-.35,180,plch,9,c=1);AT(63.7,TY1-.35,180,plch,9,c=1);AT(62.4,41.6,-90,lambda:(ltable(2.0,.6),AT(-.5,.3,0,lambda:(bx('blk2',-.3,.3,-.22,.22,0,.07),fpic('mic_',0,0,.073,.55,.4,0)),z=.76),AT(.45,.12,0,lambda:(bx('blk2',-.35,.35,0,.05,.02,.45),bx('screenb',-.33,.33,.05,.053,.04,.43)),z=.76)),c=1);AT(TX0,36.4,-90,lambda:pic('welcome',0,.03,.55,2.6,1.7,'wdl'));AT(TX0,39.4,-90,extg)
# ================= ممر المصلى والدرج الصاعد للساحة =================
PH=2.9;KB=Paint(lambda u,z:'blkt' if z<1.30 else 'iwall',(),(1.30,));PX0,PX1,PYa,PYb=4.4,26.2,28.6,31.4
flr('terz',PX0,PX1,PYa,PYb,GZ);cei('iceil',PX0,PX1,PYa,PYb,GZ+PH);flr('terz',PX0,7.6,22.6,PYa,GZ);cei('iceil',PX0,7.6,22.6,PYa,GZ+PH)
def KW(F,a,b,D=()): iwallf(F,KB,a,b,0,PH,D);fbox(q,F,'blkm',a,b,0,.02,1.28,1.33) if not D else None
KW(Fr((0,PYa,GZ),(1,0,0),(0,1,0)),7.6,PX1);KW(Fr((0,PYb,GZ),(1,0,0),(0,-1,0)),PX0,PX1,[(15.0,0,2.0,2.15)]);KW(Fr((PX1,0,GZ),(0,1,0),(-1,0,0)),PYa,PYb,[(30.0,.15,1.05,2.15)]);KW(Fr((PX0,0,GZ),(0,1,0),(1,0,0)),22.6,PYb);KW(Fr((0,22.6,GZ),(1,0,0),(0,1,0)),PX0,7.6,[(6.0,0,1.05,2.15)]);KW(Fr((7.6,0,GZ),(0,1,0),(-1,0,0)),22.6,23.9);KW(Fr((7.6,0,GZ),(0,1,0),(-1,0,0)),25.9,PYa)
w_.box('conc',25.4,PX1+.1,29.2,30.8,GZ,GZ+.15,'terz');HF.append([25.4,26.45,29.2,30.8,GZ+.15])
[led(x,30.0,GZ+PH,e=24) for x in(6,10,14,18,22,25)];led(6,25,GZ+PH,e=24)
PSX,PSR,PST=7.9,3.64/22,.30;Yp0,Yp1=23.9,25.9
for i in range(22):
    x=PSX+PST*i;z=GZ+PSR*(i+1);w_.poly('terz',[(x,Yp1,z-PSR),(x,Yp0,z-PSR),(x,Yp0,z),(x,Yp1,z)]);xe=x+PST if i<21 else 15.5;w_.poly('terz',[(x-.02,Yp0,z),(xe,Yp0,z),(xe,Yp1,z),(x-.02,Yp1,z)]);bx('blkt',x+.02,x+.06,Yp0+.05,Yp1-.05,z,z+.003)
flr('terz',7.6,PSX,Yp0,Yp1,GZ);PC=lambda x:GZ+PH if x<=8.4 else 2.62 if x>=13.6 else GZ+PH+(2.62-GZ-PH)*(x-8.4)/5.2;PF_=lambda x:GZ if x<=PSX else .04 if x>=14.2 else GZ+3.64*(x-PSX)/6.3
xs=[7.6,PSX,8.4,13.6,14.2,15.35]
for a,b in zip(xs,xs[1:]):
    w_.poly('iwall',[(a,Yp0,PC(a)),(a,Yp1,PC(a)),(b,Yp1,PC(b)),(b,Yp0,PC(b))])
    for y,s in((Yp0,1),(Yp1,-1)):
        for m_,f0,f1 in(('blkt',lambda x:PF_(x)-.1,lambda x:PF_(x)+1.30),('iwall',lambda x:PF_(x)+1.30,PC)): P=[(b,y,f0(b)),(a,y,f0(a)),(a,y,f1(a)),(b,y,f1(b))];w_.poly(m_,P if s>0 else P[::-1])
for y in(Yp0+.08,Yp1-.08): tube('chrome',[(7.75,y,GZ+.92),(PSX,y,GZ+.95),(14.2,y,.04+.95),(15.0,y,.99)],.021,9)
KB2=Fr((15.35,0,0),(0,1,0),(-1,0,0));iwallf(KB2,'iwall',Yp0,Yp1,.04,2.62,[(24.9,.04,1.70,2.12)]);col(7.6,15.5,Yp0-.2,Yp0,GZ,3);col(7.6,15.5,Yp1,Yp1+.2,GZ,3);LW['g8']=.80;door('y',15.42,24.9,'g8',2,-1,.16,0,'المصلى',.04,'grd',h=2.08);[LMP.append(('D',x,24.9,PC(x)-.06,.6,.6,16,(1,.98,.95))) or bx('led',x-.3,x+.3,24.6,25.2,PC(x)-.05,PC(x)-.04) for x in(14.4,)];led(9.0,24.9,GZ+PH+.40 if 0 else PC(9.0)-.02,e=14)
AT(PX0,25.2,-90,fridge7,c=1);AT(PX0,29.9,-90,lambda:pic('toPrayL',0,.02,1.5));AT(17.6,PYb,180,shoes,2.6,4,10,c=1);AT(12.2,PYb,180,shoes,2.6,4,10,c=1);AT(17.6,PYb,180,lambda:pic('noshoes',0,.02,1.62));AT(4.95,22.6,0,lambda:pic('wudu',0,.02,1.65));AT(20.5,PYa,0,extg);AT(22.5,PYa,0,lambda:pic('p_teal',0,.02,1.5,.5,.69))
door('x',6.0,22.5,'gp',1,-1,.2,0,'الوضوء',GZ,'grd');door('x',15.0,31.5,'bk',2,1,.2,0,'المصلى',GZ,'lat')
# الوضوء
WT=Paint(lambda u,z:'htile' if z<.80 or z>1.20 else 'ytile',(),(.80,1.20));room(1.6,12.0,15.6,22.4,GZ,2.75,WT,'ptile','iceil',[('N',6.0,1.05)],sk=None);lights(1.6,12,15.6,22.4,GZ+2.75,3,2,24);AT(5.0,15.62,0,wudu,7,.85);col(1.9,8.1,15.6,16.75,GZ,GZ+1.29);AT(11.98,18.6,90,wudu,6,.85);col(10.85,12,16.0,21.2,GZ,GZ+1.29);AT(1.62,19.0,-90,basins,3.4,3,c=1);AT(9.0,22.38,180,dryer);AT(9.6,22.38,180,dryer);AT(3.6,22.38,180,lambda:(bx('chrome',-.6,.6,0,.02,1.62,1.66),[tube('chrome',[(-.5+.2*i,.02,1.62),(-.5+.2*i,.08,1.60),(-.5+.2*i,.09,1.65)],.007,5) for i in range(6)]));AT(8.2,22.38,180,lambda:pic('p_hlth',0,.012,1.35,.5,.69))
# ================= المصلى =================
QX0,QX1,QY0,QY1,QH=.6,26.0,31.6,44.4,3.05
QP=Paint(lambda u,z:'crmt' if z<1.22 else 'blkt' if z<1.27 else 'iwall',(),(1.22,1.27));room(QX0,QX1,QY0,QY1,GZ,QH,QP,'carp','iceil',[('S',15.0,2.0)],sk=None);lights(QX0,QX1,QY0,QY1,GZ+QH,7,3,24,False);[vent(x,y,GZ+QH) for x in(4,11,18,24.5) for y in(35.8,40.2)]
for k in range(9): y=43.1-1.25*k;y>32.4 and bx('ivor',QX0+.3,QX1-.3,y-.025,y+.025,GZ+.001,GZ+.004)
MHX=13.3;AT(MHX,QY1-.01,180,mihrab);col(MHX-2.25,MHX+2.25,QY1-.36,QY1,GZ,GZ+2.8);LMP.append(('D',MHX-1.61,QY1-.45,GZ+1.5,.8,2.2,7,(1,.74,.42)));LMP.append(('D',MHX+1.17,QY1-.45,GZ+1.5,.7,2.2,7,(1,.74,.42)))
LN=[('W',QX0,y) for y in(34.4,38,41.6)]+[('E',QX1,y) for y in(34.4,38,41.6)]+[('S',x,QY0) for x in(4,8.6,20.6,24)]+[('N',x,QY1) for x in(4.4,22.2)]
for s,x,y in LN:
    d={'W':-90,'E':90,'S':0,'N':180}[s];AT(x,y,d,lantern);n={'W':(1,0),'E':(-1,0),'S':(0,1),'N':(0,-1)}[s];LMP.append(('D',x+n[0]*.32,y+n[1]*.32,GZ+1.75,.16,.16,7,(1,.66,.32)))
LMP=[l for l in LMP if l]
for s,x,y in(('W',QX0,36.2),('W',QX0,39.8),('E',QX1,36.2),('E',QX1,39.8),('N',7.2,QY1),('N',19.6,QY1)): AT(x,y,{'W':-90,'E':90,'N':180}[s],qshelf,c=1)
for i,x in enumerate((9.2,10.1,16.2,17.1,18.0)): AT(x,43.55,0,rehal)
AT(MHX-.2,42.6,0,micst);AT(20.9,QY1,180,lambda:pic('clockp',0,.03,1.75,None,None,'brass'));AT(5.8,QY1,180,spkr);AT(24.3,QY1,180,spkr);AT(2.4,QY0,0,spkr);AT(23,QY0,0,split);AT(6.4,QY0,0,split);[AT(9.8+.62*i,QY0+.35,0,plch) for i in range(5)];col(9.4,12.6,QY0,QY0+.7,GZ,GZ+.85);[AT(18.6+.62*i,QY0+.35,0,plch) for i in range(2)]
AT(11.0,43.0,0,lambda:(bx('mahd',-.22,.22,-.16,.16,0,.05),cy('mahd',(0,0,.05),(0,0,.85),.03,n=8),q.mesh('mahd',[(-.24,-.18,.86),(.24,-.18,.86),(.24,.16,1.02),(-.24,.16,1.02)],[(0,1,2,3),(3,2,1,0)])))
# ================= مدخل البوابات الزجاجي
zone7('C')
for c,hw in zip(GX,GW):
    y=2.03
    for s in(-1,1):
        xa,xb=sorted((c+s*(hw-.02),c+s*.82));q.poly('glassC',[(xa,y,FZ),(xb,y,FZ),(xb,y,FZ+3.1),(xa,y,FZ+3.1)]);bx('chrome',xa,xb,y-.012,y+.012,FZ,FZ+.09);bx('chrome',xa,xb,y-.012,y+.012,FZ+2.30,FZ+2.36);x=c+s*.82;q.poly('glassC',[(x,y,FZ+.02),(x+s*.10,y+.78,FZ+.02),(x+s*.10,y+.78,FZ+2.28),(x,y,FZ+2.28)]);cy('chrome',(x+s*.06,y+.62,FZ+.75),(x+s*.06,y+.62,FZ+1.65),.016,n=9);bx('blk2',x-.04,x+.04,y-.03,y+.03,FZ+2.28,FZ+2.36)
# ================= إخراج المجسمات
for z in 'CD': WG[z].obj('In%sW'%z,'Inside');FG[z].obj('In%sF'%z,'Inside')
LEAF={k:leafgeo(k) for k in LW}
def elleaf():
    global q
    q=G7();bx('steelp',0,.56,-.018,.018,0,2.10);bx('chrome',.552,.56,-.02,.02,0,2.10);return q
LEAF['el']=elleaf()
for k,g_ in LEAF.items(): g_.obj('Leaf_'+k,'Leaves').location=(0,0,-60)
for i,d_ in enumerate(DOORS):   # نسخ ثابتة للعرض في بلندر
    o=bpy.data.objects.new('FV_Dr%d'%i,bpy.data.objects['FV_Leaf_'+d_['k']].data);o.location=d_['p'];o.rotation_euler=(0,0,d_['c'] if d_['lk'] or d_['k'] in('wt',) else d_['o']);link(o,'DoorsShow')
for i,(z,x,y,h,a,b,e,c) in enumerate(LMP):
    l=bpy.data.lights.new('FV_il%d'%i,'AREA');l.shape='RECTANGLE';l.size=a;l.size_y=b;l.energy=e;l.color=c;o=bpy.data.objects.new('FV_il%d'%i,l);o.location=(x,y,h);link(o,'InsideLights')
print('INSIDE',{k:(len(WG[k].f),len(FG[k].f),len(IBX[k])) for k in 'CD'},'doors',len(DOORS),'lamps',len(LMP))

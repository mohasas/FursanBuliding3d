# ================= تحت الساحات: الكراج، المسرح، المصلى، الوضوء (منسوبها -3.6) =================

_ST=[]
def mv_begin():
    global q,w_,LMP,DOORS
    _ST.append((q,w_,LMP,DOORS,len(IBX['D']),len(HF)));q=G7();w_=G7();LMP=[];DOORS=[]
def mv_end(fx,mir=False,dy=0,gid=0):   # نقل أو عكس كل ما بُني من mv_begin
    global q,w_,LMP,DOORS
    oq,ow,oL,oD,n0,h0=_ST.pop();tq,tw,tL,tD=q,w_,LMP,DOORS;q,w_,LMP,DOORS=oq,ow,oL,oD
    for t,o in((tq,q),(tw,w_)):
        b0=len(o.v);o.v+=[(fx(v[0]),v[1]+dy,v[2]) for v in t.v]
        for i,(f,mi,sm) in enumerate(zip(t.f,t.m,t.sm)):
            if i in t.uv: u=t.uv[i];u=([u[1],u[0],u[3],u[2]] if len(u)==4 else u)[::-1] if mir else u;o.uv[len(o.f)]=u
            o.f.append(tuple(b0+j for j in (f[::-1] if mir else f)));o.m.append(o.mi(t.names[mi]));o.sm.append(sm)
    for l in tL:
        if l: l=list(l);l[1]=fx(l[1]);l[2]+=dy;LMP.append(tuple(l))
    for d in tD:
        d['p'][0]=round(fx(d['p'][0]),3);d['p'][1]=round(d['p'][1]+dy,3);d['g']+=gid;a,b=sorted((fx(d['b'][0]),fx(d['b'][1])));d['b'][0],d['b'][1]=round(a,3),round(b,3);d['b'][2]+=dy;d['b'][3]+=dy
        if mir: d['c']=round(math.pi-d['c'],4);d['o']=round(math.pi-d['o'],4)
        DOORS.append(d)
    for e in IBX['D'][n0:]+HF[h0:]: a,b=sorted((fx(e[0]),fx(e[1])));e[0],e[1]=round(a,3),round(b,3);e[2]+=dy;e[3]+=dy
MX_=lambda x:106.2-x
zone7('D');CZ=GZ+3.2;LY0,LY1=16.6,22.4;NX0,NX1,NYa=68.0,84.9,10.35;HF=[];GX0,GX1,GY0=26.4,100.4,15.6
MAT.update(crmt=((.87,.82,.73),.25,'gtile'));M['crmt']=mkmat('crmt');MI['crmt']=MAT['crmt']
LY0=15.6;N1a,N1b=29.0,40.4;NYb=33.9
for a in((.36,GX1,GY0,NYb),(.36,26.2,NYb,41.4),(50.8,70,NYb,41.4),(GX1,105.6,28.5,NYb),(NX0,NX1,NYa,GY0),(N1a,N1b,NYa,GY0)): flr('epox',*a,GZ);cei('slab',*a,CZ)
GW_=lambda F,a,b,D=(): iwallf(F,Paint(lambda u,z:'gwl' if z>.12 else 'coolr',(),(.12,)),a,b,0,CZ-GZ,[(u,0,w,2.15) for u,w in D])
Fg=lambda s,x,y:{'S':Fr((0,y,GZ),(1,0,0),(0,1,0)),'N':Fr((0,y,GZ),(1,0,0),(0,-1,0)),'W':Fr((x,0,GZ),(0,1,0),(1,0,0)),'E':Fr((x,0,GZ),(0,1,0),(-1,0,0))}[s]
GDX=76.1;PDR=19.9
for a,b in((5.46,N1a),(N1b,NX0),(NX1,GX1)): GW_(Fg('S',0,GY0),a,b)
for a,b,d in((N1a,N1b,30.2),(NX0,NX1,GDX)): GW_(Fg('W',a,0),NYa,GY0);GW_(Fg('E',b,0),NYa,GY0);GW_(Fg('S',0,NYa),a,b,[(d,D1)])
GW_(Fg('W',.36,0),GY0,NYb);GW_(Fg('W',.36,0),NYb,41.4);GW_(Fg('N',0,41.4),.36,26.2);GW_(Fg('E',26.2,0),NYb,41.4);GW_(Fg('N',0,NYb),26.2,50.8,[(30.5,D2),(48.1,D1)]);GW_(Fg('W',50.8,0),NYb,41.4);GW_(Fg('N',0,41.4),50.8,70);GW_(Fg('E',70,0),NYb,41.4);GW_(Fg('N',0,NYb),70,105.6,[(72.6,D1),(MX_(PDR),D2)]);GW_(Fg('E',GX1,0),GY0,28.5);GW_(Fg('E',105.6,0),28.5,NYb);GW_(Fg('S',0,28.5),GX1,100.56)
def walkway(x0,x1,y0,y1,h=.15): w_.box('conc',x0,x1,y0,y1,GZ,GZ+h,'curbt');HF.append([x0,x1,y0,y1,GZ+h])
walkway(5.6,N1a,GY0,16.4);walkway(N1b,NX0,GY0,16.4);walkway(NX1,GX1,GY0,16.4);walkway(NX0,74.6,NYa,11.3);walkway(77.9,NX1,NYa,11.3);walkway(26.2,29.2,33.05,NYb);walkway(31.8,47.4,33.05,NYb);walkway(48.8,50.8,33.05,NYb);walkway(N1a,N1a+.62,NYa,GY0)   # رصيف يسار الباب مثل الصورة 1885
AT(GDX+1.25,NYa,0,lambda:pic('g_cor',0,.02,1.55),z=GZ);AT(GDX-1.4,NYa,0,extg,z=GZ+.15);AT(80.6,NYa,0,split,z=GZ+.1);AT(31.5,NYa,0,lambda:pic('g_cor',0,.02,1.55),z=GZ);AT(33.0,NYa,0,extg,z=GZ)
door('x',30.5,NYb+.1,'ww',2,1,.2,0,'المسرح',GZ,'cwhi');AT(33.5,NYb,180,lambda:pic('g_thea',0,.02,1.75),z=GZ+.15);door('x',48.1,NYb+.1,'ds',1,1,.2,1,'باب المسرح الثاني',GZ,'dkf')
door('x',72.6,NYb+.1,'gp',1,1,.2,0,'غرفة المولد',GZ,'grd');AT(71.2,NYb,180,lambda:pic('g_gen',0,.02,1.6),z=GZ)
door('x',MX_(PDR),NYb+.1,'gp',2,1,.2,0,'المصلى',GZ,'grd')
mv_begin()
# رصيف منحني على جدار «إلى المصلى»
def cw(x): t=max(0,min(1,(x-1.0)/16.9));return NYb-(.85+1.1*t*t)
xs_=[.6+k*(17.2-.6)/18 for k in range(19)]+[17.6,17.9,18.1]
def cf(x): return cw(x) if x<=17.2 else NYb-(NYb-cw(17.2))*math.cos((x-17.2)/.92*math.pi/2)
for a,b in zip(xs_,xs_[1:]): ya,yb,h=cf(a),cf(b),GZ+.15;w_.poly('paver',[(a,ya,h),(b,yb,h),(b,NYb,h),(a,NYb,h)]);w_.poly('conc',[(a,ya,GZ),(b,yb,GZ),(b,yb,h),(a,ya,h)]);HF.append([a,b,(ya+yb)/2,NYb,h]);w_.poly('conc',[(a,ya,h+.002),(b,yb,h+.002),(b,min(yb+.12,NYb),h+.002),(a,min(ya+.12,NYb),h+.002)])
mv_end(MX_,True)
for x in(90.2,100.2): AT(x,NYb,180,lambda:pic('toPrayL',0,.02,1.45),z=GZ+.15)
for x in(78.0,84.0): AT(x,NYb,180,lambda:pic('toPray',0,.02,1.45),z=GZ)
AT(44.5,NYb,180,lambda:pic('toPray',0,.02,1.45),z=GZ+.15);AT(81.4,NYb,180,extg,z=GZ);AT(37.0,NYb,180,extg,z=GZ+.15);AT(13.4,41.4,180,extg,z=GZ);AT(95.2,NYb,180,lambda:(bx('steelp',-.42,.42,0,.05,1.25,2.0),bx('coolr',-.38,.38,.05,.055,1.29,1.96)),z=GZ+.15)
AT(.36,24.0,-90,callp,z=GZ);AT(.36,27.5,-90,lambda:pic('g_calg',0,.02,.35,3.6,2.4),z=GZ);AT(3.4,41.4,180,lambda:(bx('steelp',-.75,.75,0,.05,1.2,2.1),bx('screenb',-.70,.70,.05,.055,1.24,2.06)),z=GZ+.15)
for y in(18.4,23.2,28.0): w_.box('gwl',.36,.62,y-.35,y+.35,GZ,CZ);col(.36,.62,y-.35,y+.35,GZ,CZ)   # أكتاف الجدار الأيسر
rduct(.5,24.0,40.4,CZ-.52,.7,.38)
def deck(x0,x1,y0,y1):   # سقف حديد معرّج بين الجسور
    q.poly('coolr2',[(x0,y0,CZ-.004),(x0,y1,CZ-.004),(x1,y1,CZ-.004),(x1,y0,CZ-.004)]);x=x0
    while x<x1-.2: bx('coolr',x,x+.16,y0,y1,CZ-.055,CZ-.005);x+=.42
for k in range(11):
    if k%2==0: deck(11.2+7.8*k,18.2+7.8*k,20.9,29.3)
    if k<11: w_.box('gwl',10.6+7.8*k,11.0+7.8*k,20.5,29.7,CZ-.30,CZ)   # جسور بين الأعمدة
def bump(n=8):   # مطب أصفر وأسود
    for i in range(n): a=-n*.25+i*.5;q.poly('yelc' if i%2 else 'blk2',[(a,-.17,.005),(a+.5,-.17,.005),(a+.5,-.09,.05),(a,-.09,.05)]);q.poly('yelc' if i%2 else 'blk2',[(a,-.09,.05),(a+.5,-.09,.05),(a+.5,.09,.05),(a,.09,.05)]);q.poly('yelc' if i%2 else 'blk2',[(a,.09,.05),(a+.5,.09,.05),(a+.5,.17,.005),(a,.17,.005)])
AT(8.2,18.4,90,bump,9);AT(98.6,30.4,90,bump,9);AT(60.0,31.6,90,bump,9)
def xbar():   # حاجز مطوي أصفر وأسود
    for i in range(4):
        x=-.9+.45*i
        for s in(0,1): cy('yelc' if (i+s)%2 else 'blk2',(x,.02*s,.12 if s else .92),(x+.45,.02*s,.92 if s else .12),.022,n=6)
    for x in(-.92,.92): bx('yelc',x-.03,x+.03,-.03,.03,0,1.0);bx('blk2',x-.12,x+.12,-.16,.16,0,.04)
AT(20.6,20.35,0,xbar,c=1);AT(44.4,20.35,0,xbar,c=1)
# الأعمدة والمواقف
CXs=[10.8+7.8*k for k in range(12)]
for x in CXs:
    for y in(20.5,29.7): gcol(x,y)
    if x<25 or 52<x<70: gcol(x,34.6)
bay(10.8,96.6,20.65,25.1,GZ,33,2.6,1,1);bay(10.8,96.6,25.1,29.55,GZ,33,2.6,None,-1);bx('ylin',10.8,96.6,25.05,25.15,GZ+.002,GZ+.005);bay(5.2,23.4,35.0,39.5,GZ,7,2.6,None,1);bx('ylin',5.2,23.4,39.45,39.55,GZ+.002,GZ+.005);bay(52.4,68.0,35.0,39.5,GZ,6,2.6,None,1);bx('ylin',52.4,68.0,39.45,39.55,GZ+.002,GZ+.005)
def arrow(x,y,d):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d));f=lambda P:q.poly('ylin',[(x+a*c-b*s,y+a*s+b*c,GZ+.005) for a,b in P]);f([(-1.1,-.08),(.4,-.08),(.4,.08),(-1.1,.08)]);f([(.4,-.28),(1.1,0),(.4,.28)])
arrow(2.9,18.6,-90);arrow(6.8,25,90)
for x in(16,28,40,56,72,88): arrow(x,18.6,180);arrow(x,31.6,0)
for y_ in(20.5,29.7):   # جزر مبلطة بين الأعمدة
    w_.box('conc',8.3,10.7,y_-.75,y_+.75,GZ,GZ+.15,'paver');HF.append([8.3,10.7,y_-.75,y_+.75,GZ+.15]);AT(8.5,y_-.5,0,lambda:cy('blk2',(0,0,.15),(0,0,1.0),.07,n=12))
[AT(x,41.4,180,split) for x in(35,41,47,53)] and [AT(x,GY0,0,split,z=GZ+.1) for x in(44,58,64,92)]
AT(GX1,25.6,90,lambda:pic('g_calg',0,.02,.35,3.6,2.4),z=GZ)
AT(.4,36.5,-90,lambda:(bx('sweep',-.7,.7,.02,.10,.05,1.75),bx('coolr',-.004,.004,.10,.104,.05,1.75)),z=GZ+.15)
Rc7=random.Random(9);CC7=['cwhi','cwhi','cwhi','csil','cwhi','cblk','cgry','cwhi','cblu','csil','cwhi','cred']
def pcar(*a): pass   # الكراج فاضي بطلب المستخدم
ks=['sedan','suv','sedan','sedan','suv']
for i in range(33):
    x=10.8+2.6*(i+.5)
    if i in(1,2,5,9):   # باصات بيضا في أول الكراج
        pcar(x,22.9,90,'cwhi','bus' if i in(2,9) else 'van')
        if i!=5: pcar(x,27.3,270,'cwhi','van')
        continue
    if Rc7.random()<.58: pcar(x,22.9+Rc7.uniform(-.1,.1),Rc7.choice([90,90,270]),Rc7.choice(CC7),Rc7.choice(ks))
    if Rc7.random()<.52: pcar(x,27.3+Rc7.uniform(-.1,.1),Rc7.choice([270,270,90]),Rc7.choice(CC7),Rc7.choice(ks))
for i,x in enumerate((29.8,32.6,36.0,39.0)): pcar(x,37.5,270,'cbus' if i<2 else 'cwhi','bus')
pcar(98.7,21.6,90,'cbus','bus');pcar(36.4,13.4,180,'cwhi','bus')
for i in(0,2,3,5): pcar(42+2.6*(i+.5),37.0,270,Rc7.choice(CC7),['van','sedan','suv','sedan','sedan','van'][i])
AT(12.0,41.4,180,lambda:pic('g_bus',0,.03,2.2),z=GZ)
def hang_sign(x,y,k,d): AT(x,y,d,lambda:(bx('blk2',-UVA[k][4]/2-.02,UVA[k][4]/2+.02,-.02,.02,-.02,UVA[k][5]+.02),pic(k,0,.021,0),[cy('blk2',(s*UVA[k][4]*.4,0,UVA[k][5]),(s*UVA[k][4]*.4,0,.52),.006,n=4) for s in(-1,1)]),z=CZ-.95);AT(x,y,d+180,lambda:pic(k,0,.021,0),z=CZ-.95)
hang_sign(72.2,16.2,'mgmt',0);hang_sign(97.6,31.2,'g_exit',90);AT(60.0,31.6,90,lambda:pic('toPrayL',0,.021,0),z=CZ-.95);AT(60.0,31.6,-90,lambda:pic('toPray',0,.021,0),z=CZ-.95);AT(60.0,31.6,90,lambda:(bx('blk2',-.49,.49,-.02,.02,-.02,.57),[cy('blk2',(s*.38,0,.55),(s*.38,0,.95),.006,n=4) for s in(-1,1)]),z=CZ-.95);hang_sign(7.2,18.0,'g_exit',90);hang_sign(22.0,31.6,'g_thea',90)
# الإنارة والتمديدات
for x in(71,76.1,81.2): tubel(x,13.2,CZ-.32,'x',1.3,72)
for x in(31.2,36.6): tubel(x,13.2,CZ-.32,'x',1.3,72)
for y in(18.4,22.6,26.8,31.4): tubel(4.4,y,CZ-.32,'y',1.3,72)
for i in range(18): tubel(8.4+5.4*i,18.4,CZ-.32,'x',1.3,72);tubel(8.4+5.4*i,31.6,CZ-.32,'x',1.3,72)
for i in range(12): tubel(14.7+7.8*i if i<11 else 98.3,25.1,CZ-.32,'x',1.3,96)
for x in(4.4,10,16,22,54,60,66): tubel(x,38.0,CZ-.32,'x',1.3,72)
tubel(103,31.0,CZ-.32,'y',1.3,64)
for y,z,m,r in((19.5,CZ-.22,'pipr',.055),(19.25,CZ-.18,'pipw',.045),(30.8,CZ-.22,'pipr',.055),(31.1,CZ-.18,'pipw',.045),(33.0,CZ-.2,'pipw',.06)):
    cy(m,(.6,y,z),(GX1-.2,y,z),r,n=9);[bx('blk2',x-.012,x+.012,y-r-.01,y+r+.01,z-r-.015,CZ) for x in range(6,100,8)]
for x in range(9,99,8):
    cy('pipr',(x,19.5,CZ-.22),(x,30.8,CZ-.22),.030,n=7)
    for y in(22.4,27.7): sprk(x,y,CZ-.25)
rduct(10.5,60.0,16.45,CZ-.52,.8,.42);rduct(64,GX1-9.6,16.45,CZ-.52,.8,.42);rduct(62.0,100,32.5,CZ-.50,.7,.40)
for y0 in(17.5,30.3):   # حامل كيابل
    for s in(-.2,.2): bx('blk2',7.5,GX1-.5,y0+s-.012,y0+s+.012,CZ-.20,CZ-.13)
    x=7.8
    while x<GX1-.6: bx('blk2',x,x+.03,y0-.2,y0+.2,CZ-.20,CZ-.185);x+=.5
for x,y in((10.15,20.5),(57.0,29.7),(80.4,20.5),(88.2,29.7)): AT(x,y,90,extg,z=GZ)
for x,y in((8.9,29.2),(60.0,40.9),(99.7,26.6)): cy('blk2',(x,y,GZ+(.15 if x<62 else 0)),(x,y,GZ+.75),.17,.21,n=20);cy('yelc',(x,y,GZ+.70),(x,y,GZ+.75),.215,n=20)
for x in(28.9,32.1): cy('yelc',(x,32.8,GZ),(x,32.8,GZ+.9),.05,n=12);cy('blk2',(x,32.8,GZ+.45),(x,32.8,GZ+.6),.052,n=12);col(x-.06,x+.06,32.74,32.86,GZ,GZ+.9)
# ---------- منحدران: الشرقي (مواقف دخول)، والغربي تحت برج «مدارس الفرسان»
def ramp(RX0,RX1,RYb,yc):
    RYa,RYt=2.2,11.0;rz=lambda y:.045 if y<=RYa else GZ if y>=RYt else .045+(GZ-.045)*(y-RYa)/(RYt-RYa);rc=lambda y:2.95 if y<=8.2 else CZ if y>=yc else 2.95+(CZ-2.95)*(y-8.2)/(yc-8.2);Ys=sorted({1.32,RYa,8.2,RYt,yc,RYb,*[RYa+(RYb-RYa)*k/14 for k in range(1,14)]})
    for a,b in zip(Ys,Ys[1:]):
        w_.poly('sweep',[(RX0,a,rz(a)),(RX1,a,rz(a)),(RX1,b,rz(b)),(RX0,b,rz(b))]);w_.poly('slab',[(RX0,a,rc(a)),(RX0,b,rc(b)),(RX1,b,rc(b)),(RX1,a,rc(a))]);w_.poly('gwl',[(RX0,b,rz(b)),(RX0,a,rz(a)),(RX0,a,rc(a)),(RX0,b,rc(b))][::-1]);w_.poly('gwl',[(RX1,a,rz(a)),(RX1,b,rz(b)),(RX1,b,rc(b)),(RX1,a,rc(a))][::-1])
        for x0,x1 in((RX0,RX0+.25),(RX1-.25,RX1)): w_.poly('conc',[(x0,a,rz(a)+.14),(x1,a,rz(a)+.14),(x1,b,rz(b)+.14),(x0,b,rz(b)+.14)]);xe=x1 if x0==RX0 else x0;P=[(xe,a,rz(a)),(xe,b,rz(b)),(xe,b,rz(b)+.14),(xe,a,rz(a)+.14)];w_.poly('conc',P if x0==RX0 else P[::-1])
    for x0 in(RX0,RX1-.25): w_.poly('conc',[(x0,1.32,-.05),(x0+.25,1.32,-.05),(x0+.25,1.32,.186),(x0,1.32,.186)])
    col(RX0-.35,RX0+.05,1.25,RYb,-.5,CZ);col(RX1-.05,RX1+.35,1.25,RYb,-.5,CZ);R_=random.Random(int(RX0));cx=(RX0+RX1)/2
    for k in range(46):   # خطوط المكنسة بالطول
        x=RX0+.35+(RX1-RX0-.7)*k/45+R_.uniform(-.01,.01);w=R_.uniform(.006,.02);[w_.poly('conc' if k%3 else 'coolr',[(x,a,rz(a)+.004),(x+w,a,rz(a)+.004),(x+w,b,rz(b)+.004),(x,b,rz(b)+.004)]) for a,b in((2.3,RYt),(RYt,RYb-.1))]
    n=int((RYb-3)/4.4)
    for k in range(n): y=4.2+4.4*k;z=rc(y)-.10;bx('lampg',cx-.06,cx+.06,y-.6,y+.6,z-.02,z);bx('cwhi',cx-.08,cx+.08,y-.62,y+.62,z,z+.08);LMP.append(('D',cx,y,z-.05,.14,1.3,34,(.90,.96,1)))
    for s,x in((1,RX0+.30),(-1,RX1-.30)):   # أنابيب على طرفي السقف
        for d in(0,.22): tube('pipw',[(x+s*d,y,rc(y)-.16-.05*(d>0)) for y in(1.6,8.2,yc,RYb)],.05,8)
        for y in(3,6,9,12,15): y<RYb and tube('pipw',[(x+s*.22,y,rc(y)-.2),(x+s*.5,y,rc(y)-.12)],.04,7)
    bx('acgrill',RX0+.1,RX1-.1,RYb+.10,RYb+.34,GZ+.002,GZ+.004);[bx('steelp',RX0+.1+.12*i,RX0+.13+.12*i,RYb+.10,RYb+.34,GZ+.004,GZ+.008) for i in range(int((RX1-RX0-.2)/.12))]
    return rz
rzE=ramp(100.56,105.6,28.5,25.0);rzW=ramp(.36,5.46,LY0,13.6)
AT(105.6,6.0,90,lambda:pic('g_exit',0,.02,0,1.6,.36),z=rzE(6)+1.5);AT(5.46,6.0,90,lambda:pic('g_exit',0,.02,0,1.6,.36),z=rzW(6)+1.5)
# ---------- المولد
mv_begin()
room(86.4,93.0,36.4,41.4,GZ,CZ-GZ,'gwl','conc','slab',[('S',88.6,D1)],sk=None);tubel(89.7,38.9,CZ-.3,'x',1.3,20)
def gen(): bx('blk2',-1.5,1.5,-.55,.55,.0,.22);bx('gener',-1.4,.7,-.45,.45,.22,1.25);bx('blk2',.72,1.35,-.5,.5,.25,1.35);[bx('coolr',1.36,1.365,-.45,.45,.30+.08*i,.33+.08*i) for i in range(12)];cy('gener',(-1.4,0,.8),(-1.9,0,.8),.34,n=20);tube('duct',[(-.4,0,1.25),(-.4,0,2.0),(-.4,.8,2.4),(-.4,2.2,2.4)],.09,10);bx('cwhi',-.9,-.4,-.47,-.45,.6,1.0);[cy('kred' if i else 'sgreen',(-.8+.12*i,-.47,.8),(-.8+.12*i,-.485,.8),.025,n=10) for i in range(3)]
AT(90.2,39.2,0,gen,c=1);AT(92.95,38,90,extg,z=GZ);AT(86.42,39.5,-90,lambda:(bx('steelp',-.6,.6,0,.25,.4,2.0),bx('sn2',-.08,.08,.25,.253,1.2,1.36)))
mv_end(lambda x:x-16,dy=-2.3,gid=1000)
# ================= المسرح =================
mv_begin()
TX0,TX1,TY0,TY1,TH=62.0,86.0,34.4,44.4,3.05
room(TX0,TX1,TY0,TY1,GZ,TH,{'*':'iwall','E':'wdp'},'ptile','iceil',[('S',66.0,D2),('S',83.6,D1)]);lights(TX0,TX1,TY0,TY1,GZ+TH,8,3,24,False);[vent(x,y,GZ+TH) for x in(65,71,77,83) for y in(37.7,41.1)]
SXa,SH=81.6,.30;w_.box('wdd',SXa,TX1,35.4,43.4,GZ,GZ+SH,'lam');HF.append([SXa,TX1,35.4,43.4,GZ+SH]);bx('chrome',SXa-.012,SXa,35.4,43.4,GZ+SH-.03,GZ+SH);HF.append([SXa-.32,SXa,38.6,40.2,GZ+.15]);w_.box('wdd',SXa-.32,SXa,38.6,40.2,GZ,GZ+.15,'lam')
for y in[35.4+.8*k for k in range(11)]: bx('lat',TX1-.012,TX1,y-.006,y+.006,GZ+SH,GZ+TH)
for y0,y1 in((34.42,35.4),(43.4,44.38)): w_.box('wdp',85.0,TX1,y0,y1,GZ,GZ+TH)
AT(TX1-.01,39.4,90,tv,2.4,1.35,1.35,z=GZ+SH);AT(83.9,39.4,90,ltable,3.4,.8,z=GZ+SH,c=1);[AT(84.75,y,90,cchair,z=GZ+SH) for y in(38.4,39.4,40.4)];AT(83.35,39.9,90,mic,z=GZ+SH+.76);AT(83.35,38.8,90,mic,z=GZ+SH+.76);AT(82.6,36.4,90,lectern,z=GZ+SH,c=1);AT(82.45,36.4,90,lambda:mic(),z=GZ+SH+1.2)
for y in(36.0,42.8): AT(85.4,y,0,plant,2.0,'wdd',.2,.45,44,int(y),.6,z=GZ+SH)
AT(85.6,41.9,90,rollup,'u_blue',z=GZ+SH);AT(85.6,37.0,90,rollup,'u_vio',z=GZ+SH);AT(83.0,43.0,180,lambda:None)
TB=[(x,y) for x in(64.9,68.1,71.3,74.5,77.7) for y in(36.9,39.7,42.4) if not(x<65.5 and y<37.5) and not (x==68.1 and y==36.9)]
for x,y in TB: AT(x,y,0,rtable,c=1);[AT(x+math.cos(a)*.98,y+math.sin(a)*.98,math.degrees(a)+90,cchair) for a in [k*math.pi/3+.3 for k in range(6)]]
for x in(64.5,72,79.5): AT(x,TY1,180,split);AT(x+1.6,TY1,180,spkr)
for x in(70,78): AT(x,TY0,0,spkr)
AT(63.0,TY1-.35,180,plch,9,c=1);AT(63.7,TY1-.35,180,plch,9,c=1);AT(62.4,41.6,-90,lambda:(ltable(2.0,.6),AT(-.5,.3,0,lambda:(bx('blk2',-.3,.3,-.22,.22,0,.07),fpic('mic_',0,0,.073,.55,.4,0)),z=.76),AT(.45,.12,0,lambda:(bx('blk2',-.35,.35,0,.05,.02,.45),bx('screenb',-.33,.33,.05,.053,.04,.43)),z=.76)),c=1);AT(TX0,36.4,-90,lambda:pic('welcome',0,.03,.55,2.6,1.7,'wdl'));AT(TX0,39.4,-90,extg)
mv_end(lambda x:x-35.5,dy=-.3,gid=2000)
mv_begin()
# ================= بهو المصلى: باب رمادي مزدوج من الكراج، باب زجاج للمصلى، ودرج يطلع للساحة =================
PH=2.9;KB=Paint(lambda u,z:'blkt' if z<1.30 else 'iwall',(),(1.30,));LX0_,LX1_,LYa,LYb=17.9,21.9,34.1,44.4;GDY=39.4;SY0,SY1=42.2,44.3
def KW(F,a,b,D=()): iwallf(F,KB,a,b,0,PH,D);fbox(q,F,'blkm',a,b,0,.02,1.28,1.33) if not D else None
flr('terz',LX0_,LX1_,LYa,LYb,GZ);cei('iceil',LX0_,LX1_,LYa,LYb,GZ+PH)
KW(Fr((0,LYa,GZ),(1,0,0),(0,1,0)),LX0_,LX1_,[(PDR,0,D2,2.15)]);KW(Fr((0,LYb,GZ),(1,0,0),(0,-1,0)),LX0_,LX1_);KW(Fr((LX0_,0,GZ),(0,1,0),(1,0,0)),LYa,LYb,[(GDY,0,1.9,2.35)]);KW(Fr((LX1_,0,GZ),(0,1,0),(-1,0,0)),LYa,SY0,[(35.6,0,D1,2.15)]);KW(Fr((LX1_,0,GZ),(0,1,0),(-1,0,0)),SY1,LYb)
[led(19.9,y,GZ+PH,e=26) for y in(35.6,38.4,41.2,43.4)]
# باب المصلى: درفتين زجاج منقوش وإطار ستيل
LW['fw']=.90;door('y',LX0_-.12,GDY,'fw',2,1,.24,0,'المصلى',GZ,'steelp',h=2.28)
def mats():   # دعاسة ربر سودا داخل درابزين ستيل
    bx('blk2',0,1.15,-1.5,1.5,0,.025);[bx('coolr2',.02,1.13,-1.48+.12*i,-1.45+.12*i,.025,.032) for i in range(25)]
    tube('chrome',[(1.18,-1.5,0),(1.18,-1.5,.24),(1.18,1.1,.24),(1.18,1.1,0)],.024,9);tube('chrome',[(.05,-1.54,0),(.05,-1.54,.24),(1.18,-1.54,.24)],.024,9)
AT(LX0_+.02,GDY+.2,0,mats);AT(LX0_+.02,36.4,-90,shoes,2.4,4,10,c=1);AT(LX0_+.02,42.6,-90,shoes,2.0,4,8,c=1);AT(LX0_+.02,36.4,-90,lambda:pic('noshoes',0,.02,1.62));AT(LX1_-.01,38.3,90,fridge7,c=1);AT(LX1_-.01,34.7,90,lambda:pic('wudu',0,.02,1.65));AT(LX1_-.01,40.4,90,extg);AT(LX1_-.01,37.2,90,lambda:pic('p_teal',0,.02,1.5,.5,.69));AT(18.5,LYa,0,lambda:pic('g_exit',0,.02,1.65,.9,.21))
# الدرج: 22 درجة لين منسوب الساحة
PSX,PSR,PST,TZ=22.2,3.64/22,.30,GZ+3.64;STE=30.2
w_.poly('terz',[(LX1_,SY0,GZ),(PSX,SY0,GZ),(PSX,SY1,GZ),(LX1_,SY1,GZ)])
for i in range(22):
    x=PSX+PST*i;z=GZ+PSR*(i+1);w_.poly('terz',[(x,SY1,z-PSR),(x,SY0,z-PSR),(x,SY0,z),(x,SY1,z)]);xe=x+PST if i<21 else STE;w_.poly('terz',[(x-.02,SY0,z),(xe,SY0,z),(xe,SY1,z),(x-.02,SY1,z)]);bx('blkt',x+.02,x+.06,SY0+.05,SY1-.05,z,z+.003)
PC=lambda x:GZ+PH if x<=23.0 else TZ+2.6 if x>=28.2 else GZ+PH+(TZ+2.6-GZ-PH)*(x-23.0)/5.2;PF_=lambda x:GZ if x<=PSX else TZ if x>=28.8 else GZ+3.64*(x-PSX)/6.6
xs=[LX1_,PSX,23.0,28.2,28.8,STE]
for a,b in zip(xs,xs[1:]):
    w_.poly('iwall',[(a,SY0,PC(a)),(a,SY1,PC(a)),(b,SY1,PC(b)),(b,SY0,PC(b))])
    for y,s in((SY0,1),(SY1,-1)):
        for m_,f0,f1 in(('blkt',lambda x:PF_(x)-.1,lambda x:PF_(x)+1.30),('iwall',lambda x:PF_(x)+1.30,PC)): P=[(b,y,f0(b)),(a,y,f0(a)),(a,y,f1(a)),(b,y,f1(b))];w_.poly(m_,P if s>0 else P[::-1])
for y in(SY0+.08,SY1-.08): tube('chrome',[(LX1_+.05,y,GZ+.92),(PSX,y,GZ+.95),(28.8,y,TZ+.95),(29.8,y,TZ+.95)],.021,9)
iwallf(Fr((STE,0,TZ),(0,1,0),(-1,0,0)),'iwall',SY0,SY1,0,2.6,[(43.25,0,1.70,2.12)]);col(LX1_,STE+.1,SY0-.2,SY0,GZ,TZ+2);col(LX1_,STE+.1,SY1,SY1+.2,GZ,TZ+2);LW['g8']=.80;door('y',STE+.07,43.25,'g8',2,-1,.16,0,'الساحة',TZ,'grd',h=2.08)
for x in(25.4,29.2): led(x,43.25,PC(x)-.02,e=24)
# الوضوء والحمامات
WX0,WX1,WY0,WY1=22.1,26.2,34.1,42.0
WT=Paint(lambda u,z:'htile' if z<.80 or z>1.20 else 'ytile',(),(.80,1.20));room(WX0,WX1,WY0,WY1,GZ,2.75,WT,'ptile','iceil',[('W',35.6,D1)],sk=None);door('y',WX0-.1,35.6,'gp',1,1,.2,0,'الوضوء',GZ,'grd');lights(WX0,WX1,WY0,WY1,GZ+2.75,2,4,24);AT(WX1-.02,37.3,90,wudu,7,.85);col(WX1-1.0,WX1,34.9,39.7,GZ,GZ+1.29);AT(WX0+.02,38.6,-90,basins,3.2,3,c=1)
AT(23.4,WY0+.02,0,dryer);AT(24.2,WY0+.02,0,dryer);AT(WX0+.02,36.6,-90,lambda:pic('p_hlth',0,.012,1.35,.5,.69));AT(25.4,WY0+.02,0,lambda:(bx('chrome',-.6,.6,0,.02,1.62,1.66),[tube('chrome',[(-.5+.2*i,.02,1.62),(-.5+.2*i,.08,1.60),(-.5+.2*i,.09,1.65)],.007,5) for i in range(6)]))
for i in range(3):   # حمامات
    x0=WX0+.03+1.355*i;ys=40.5;(w_.box('htile',x0-.05,x0+.05,ys,WY1,GZ,GZ+2.75) or col(x0-.05,x0+.05,ys,WY1,GZ,GZ+2.75)) if i else None;AT(x0+.67,WY1-.02,180,wc,c=1);F=Fr((0,ys,GZ),(1,0,0),(0,-1,0))
    for a,b in((x0,x0+.31),(x0+1.03,x0+1.355)): fbox(w_,F,'htile',a,b,-.08,0,0,2.3,True);col(a,b,ys,ys+.08,GZ,GZ+2.3)
    door('x',x0+.67,ys+.04,'wt',1,1,.08,0,'الحمام',GZ,'cwhi',h=2.05)
# ================= المصلى =================
QX0,QX1,QY0,QY1,QH=.6,17.66,34.1,44.4,3.05
QP=Paint(lambda u,z:'crmt' if z<1.22 else 'blkt' if z<1.27 else 'iwall',(),(1.22,1.27));room(QX0,QX1,QY0,QY1,GZ,QH,QP,'carp','iceil',[('E',GDY,1.9,2.35)],sk=None);lights(QX0,QX1,QY0,QY1,GZ+QH,5,3,24,False);[vent(x,y,GZ+QH) for x in(3.9,9.1,14.3) for y in(37.6,41.0)]
for k in range(8): y=43.0-1.12*k;y>34.9 and bx('ivor',QX0+.3,QX1-.3,y-.025,y+.025,GZ+.001,GZ+.004)
MHX=9.1;AT(MHX,QY1-.01,180,mihrab);col(MHX-1.8,MHX+1.8,QY1-.3,QY1,GZ,GZ+2.8);LMP.append(('D',MHX-1.3,QY1-.38,GZ+1.5,.7,2.2,7,(1,.74,.42)));LMP.append(('D',MHX+.94,QY1-.38,GZ+1.5,.6,2.2,7,(1,.74,.42)))
LN=[('W',QX0,y) for y in(35.8,38.6,41.6)]+[('E',QX1,y) for y in(35.6,42.6)]+[('S',x,QY0) for x in(3.4,8.0,13.0)]+[('N',x,QY1) for x in(3.4,14.8)]
for s,x,y in LN:
    d={'W':-90,'E':90,'S':0,'N':180}[s];AT(x,y,d,lantern);n={'W':(1,0),'E':(-1,0),'S':(0,1),'N':(0,-1)}[s];LMP.append(('D',x+n[0]*.32,y+n[1]*.32,GZ+1.75,.16,.16,7,(1,.66,.32)))
LMP=[l for l in LMP if l]
for s,x,y in(('W',QX0,37.2),('W',QX0,40.1),('E',QX1,36.8),('N',5.6,QY1),('N',12.6,QY1)): AT(x,y,{'W':-90,'E':90,'N':180}[s],qshelf,c=1)
for x in(6.2,6.9,11.4,12.1): AT(x,43.7,0,rehal)
AT(MHX-.2,42.9,0,micst);AT(13.8,QY1,180,lambda:pic('clockp',0,.03,1.75,None,None,'brass'));AT(4.5,QY1,180,spkr);AT(16.2,QY1,180,spkr);AT(1.8,QY0,0,spkr);AT(15.6,QY0,0,split);AT(5.6,QY0,0,split);[AT(9.4+.5*i,QY0+.30,0,plch) for i in range(5)];col(9.1,11.7,QY0,QY0+.6,GZ,GZ+.85);[AT(14.4+.5*i,QY0+.30,0,plch) for i in range(2)]
AT(7.4,43.3,0,lambda:(bx('mahd',-.22,.22,-.16,.16,0,.05),cy('mahd',(0,0,.05),(0,0,.85),.03,n=8),q.mesh('mahd',[(-.24,-.18,.86),(.24,-.18,.86),(.24,.16,1.02),(-.24,.16,1.02)],[(0,1,2,3),(3,2,1,0)])))
mv_end(MX_,True,gid=3000)
# ================= مدخل البوابات الزجاجي
zone7('C')
for c,hw in zip(GX,GW):
    y=2.03;H_=3.0
    for s in(-1,1):
        n=2 if hw>2 else 1;L_=(hw-.02-.86)/n
        for k in range(n): xa,xb=sorted((c+s*(.86+L_*k),c+s*(.86+L_*(k+1)-.01)));q.poly('glassC',[(xa,y,FZ),(xb,y,FZ),(xb,y,FZ+H_),(xa,y,FZ+H_)]);bx('blk2',xa,xb,y-.035,y+.035,FZ+.98,FZ+1.06);[bx('chrome',x-.06,x+.06,y-.02,y+.02,FZ+z,FZ+z+.10) for x in(xa+.08,xb-.08) for z in(.0,2.22)]
        x=c+s*.86;q.poly('glassC',[(x,y,FZ+.02),(x+s*.10,y+.72,FZ+.02),(x+s*.10,y+.72,FZ+2.28),(x,y,FZ+2.28)]);cy('chrome',(x+s*.05,y+.60,FZ+.75),(x+s*.05,y+.60,FZ+1.55),.016,n=9);tube('blk2',[(x+s*.0,y+.02,FZ+1.02),(x+s*.095,y+.70,FZ+1.02)],.03,6)
    q.poly('glassC',[(c-.86,y,FZ+2.32),(c+.86,y,FZ+2.32),(c+.86,y,FZ+H_),(c-.86,y,FZ+H_)]);bx('chrome',c-hw+.02,c+hw-.02,y-.02,y+.02,FZ+H_,FZ+H_+.05);bx('gmar',c-hw+.02,c-.86,y-.05,y+.05,FZ-.01,FZ+.05);bx('gmar',c+.86,c+hw-.02,y-.05,y+.05,FZ-.01,FZ+.05)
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

# ================= الممر الرئيسي والاستقبالات الثلاث =================
zone7('C');CY0,CY1=6.1,10.2;CX0,CX1=5.7,100.3;CH=2.95;CB=2.80;GX=[29.9,53.0,76.1];GW=[1.8,2.6,1.8]
flr('wmar',CX0,CX1,CY0,CY1,FZ)
# أبواب الممر: (جهة,موضع,نوع,درف,اسم,لوحة,مقفل,اتجاه الفتح)
CD_=[('S',14.0,'dk',1,'الإدارة المالية','r_fin',0),('S',24.0,'dk',2,'القبول والتسجيل','r_adm',0),('S',27.05,'dk',1,'غرفة الحارس','r_grd',0),('S',32.6,'dk',1,'غرفة الحارس','r_grd',0),
 ('S',34.9,'dk',1,'غرفة الموهبة','r_gift',0),('S',42.6,'dk',1,'الموجه الطلابي','r_coun',0),('S',44.7,'ww',1,'التربية الخاصة','r_spec',0),('S',58.5,'dk',1,'المشرف العام','r_sup',0),('S',73.4,'dk',1,'غرفة الحارس','r_grd',0),('S',78.95,'dk',1,'مستودع المياه','r_water',0),
 ('S',85.2,'dk',1,'القبول والتسجيل للابتدائي','r_admp',0),('S',92.7,'dk',2,'الغرفة',None,1),('S',96.6,'dk',1,'دورة المياه','r_wc',0),
 ('N',12.4,'dk',2,'معمل الروبوت','r_lab',0),('N',22.3,'gp',1,'المستودع','r_store',1),('N',35.4,'gp',1,'الكراج','r_park',0),('N',38.3,'gp',1,'ساحة الثانوي','r_court',0),('N',42.0,'dk',1,'العيادة','r_clin',0),('N',57.0,'gp',1,'ساحة المتوسط','r_court',0),('N',68.6,'gp',1,'المستودع','r_store',1),('N',83.9,'gp',1,'ساحة الابتدائي','r_court',0),('N',97.4,'gp',1,'المستودع','r_store',1)]
STX=[17.4,64.0,86.0];STW=2.86;EVX=[14.4,90.0];EVW=2.7
SD=[('N',x+STW-.72,'gy',1,'الدرج','f_%s0'%s,0) for x,s in zip(STX,'SMP')]
CORD=[]
def cwall(side,x0,x1):
    F=SF[side](CX0,CX1,CY0,CY1,FZ);ds=[(d[1],LW[d[2]]*d[3]+.10) for d in CD_+SD if d[0]==side and x0<d[1]<x1];e=[]
    for u,w in ds: e+=[u-w/2-.16,u-w/2-.06,u+w/2+.06,u+w/2+.16]
    near=lambda u:any(abs(u-c)<w/2+.17 for c,w in ds)
    mt=Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.20 else ('gmar' if near(u) else 'wmarw') if z<1.1 else 'iwall',e,(.15,1.06,1.20));iwallf(F,mt,x0,x1,0,CB,[(u,0,w,2.15) for u,w in ds]);c=x0
    for u,w in sorted(ds)+[(x1+.06,0)]:
        if u-w/2-.06-c>.03: fbox(q,F,'gmar',c,u-w/2-.06,0,.022,0,.13);fbox(q,F,'gmar',c,u-w/2-.06,0,.030,1.15,1.20)
        c=u+w/2+.06
for a,b in((CX0,28.1),(31.7,50.4),(55.6,74.3),(77.9,CX1)): cwall('S',a,b)
for a,b in((CX0,EVX[0]),(EVX[0]+EVW,EVX[1]),(EVX[1]+EVW,CX1)): cwall('N',a,b)
for s,x in(('W',CX0),('E',CX1)):
    F=SF[s](CX0,CX1,CY0,CY1,FZ);iwallf(F,Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2)),CY0,CY1,0,CB);fbox(q,F,'gmar',CY0,CY1,0,.022,0,.13);fbox(q,F,'gmar',CY0,CY1,0,.030,1.15,1.20)
for s,x,k,n,nm,sg,lk in CD_+SD:
    y=CY0-.1 if s=='S' else CY1+.075;t=.2 if s=='S' else .15;door('x',x,y,k,n,(-1 if s=='S' else 1),t,lk,nm,FZ,'dkf' if k in('dk','ww') else 'grd',sgn=sg,side=1 if s=='S' else -1,grp=None)
# مداخل الاستقبال: البهو بين الباب الخارجي والممر
def wains(F,a,b): 
    mt=Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2));iwallf(F,mt,a,b,0,CB);fbox(q,F,'gmar',a,b,0,.022,0,.13);fbox(q,F,'gmar',a,b,0,.030,1.15,1.20)
for i,(c,hw) in enumerate(zip(GX,GW)):
    x0,x1=c-hw,c+hw;flr('wmar',x0,x1,5.1,CY0,FZ);cei('gyp',x0,x1,5.1,CY0,FZ+CB);wains(Fr((x0,0,FZ),(0,1,0),(1,0,0)),5.1,CY0);wains(Fr((x1,0,FZ),(0,1,0),(-1,0,0)),5.1,CY0);F=Fr((0,5.1,FZ),(1,0,0),(0,1,0));iwallf(F,Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2)),x0,x1,0,CB,[(c,0,2.40,2.56)]);door('x',c,5.0,'mah',2,1,.2,0,'البوابة',FZ,'mah',op=86);spot(c-1.0,5.55,FZ+CB);spot(c+1.0,5.55,FZ+CB)
# أرضية: خطوط الرخام الأخضر والميداليات
zf=FZ+.004
def strip(x0,x1,y0,y1): w_.poly('gmar',[(x0,y0,zf),(x1,y0,zf),(x1,y1,zf),(x0,y1,zf)])
def quad4(P): w_.poly('gmar',[(*p,zf) for p in P])
Yc=8.15;SEG=[(CX0,GX[0]-3.2),(GX[0]+3.2,GX[1]-3.2),(GX[1]+3.2,GX[2]-3.2),(GX[2]+3.2,CX1)]
for a,b in SEG:
    a0=a+.35 if a==CX0 else a;b0=b-.35 if b==CX1 else b
    for y in(6.42,9.63): strip(a0,b0,y,y+.25)
    strip(a0+(.0 if a==CX0 else .6),b0-(.0 if b==CX1 else .6),7.30,7.45);strip(a0+(.0 if a==CX0 else .6),b0-(.0 if b==CX1 else .6),8.85,9.0)
    for x,e in((a0,a==CX0),(b0,b==CX1)):
        if e: s=1 if x==a0 else -1;strip(min(x,x+s*.25),max(x,x+s*.25),6.67,9.63)
        else: s=1 if x==a0 else -1;xx=x+s*.6;strip(min(xx,xx+s*.15),max(xx,xx+s*.15),7.45,8.85)
m=40
for c,hw in zip(GX,GW):
    w_.poly('medal',[(c-2,Yc-2,FZ+.003),(c+2,Yc-2,FZ+.003),(c+2,Yc+2,FZ+.003),(c-2,Yc+2,FZ+.003)])
    for s in(-1,1):   # أقواس حول الميدالية تكمّل خطوط الممر
        for y0,sg in((6.42,-1),(9.63,1)):
            Q=[(c+s*3.2,y0),(c+s*3.2,y0+.25),(c+s*2.25,Yc+sg*1.18+.10),(c+s*2.12,Yc+sg*1.18-.10)] if sg>0 else [(c+s*3.2,y0+.25),(c+s*3.2,y0),(c+s*2.12,Yc+sg*1.18+.10),(c+s*2.25,Yc+sg*1.18-.10)];A_=sum(Q[i][0]*Q[(i+1)%4][1]-Q[(i+1)%4][0]*Q[i][1] for i in range(4));quad4(Q if A_>0 else Q[::-1])
    strip(c-hw+.30,c-hw+.45,5.35,6.15);strip(c+hw-.45,c+hw-.30,5.35,6.15);strip(c-hw+.45,c+hw-.45,5.35,5.50)
# السقف: جبس على الأطراف وبلاط في الوسط، وقبة دائرية عند كل استقبال
for a,b in SEG:
    for y0,y1 in((CY0,6.78),(9.52,CY1)): cei('gyp',a,b,y0,y1,FZ+CB)
    cei('iceil',a+.35,b-.35,6.78,9.52,FZ+CH);cei('gyp',a,a+.35,6.78,9.52,FZ+CB);cei('gyp',b-.35,b,6.78,9.52,FZ+CB);F=[Fr((0,6.78,FZ),(1,0,0),(0,1,0)),Fr((0,9.52,FZ),(1,0,0),(0,-1,0))]
    for f in F: fquad(w_,f,'gyp',a+.35,b-.35,CB,CH)
    fquad(w_,Fr((a+.35,0,FZ),(0,1,0),(1,0,0)),'gyp',6.78,9.52,CB,CH);fquad(w_,Fr((b-.35,0,FZ),(0,1,0),(-1,0,0)),'gyp',6.78,9.52,CB,CH);n=max(1,round((b-a-1)/3.0));p=(b-a-.7)/n
    for i in range(n):
        x=round((a+.35+p*(i+.5))/.6)*.6
        led(x,7.5,FZ+CH);led(x,8.8,FZ+CH);
        if i%2==0: vent(x+1.2,8.1,FZ+CH);sprk(x-.9,8.1,FZ+CH)
        if i%3==1: cy('gyp',(x+2.0,8.7,FZ+CH-.02),(x+2.0,8.7,FZ+CH),.11,n=20)
for c in GX:
    R=1.55;x0,x1=c-3.2,c+3.2;n=48;zb=FZ+CB;zt=FZ+CB+.20
    def edge(a):   # نقطة على المستطيل بنفس الزاوية
        dx,dy=math.cos(a),math.sin(a);hx,hy=3.2,(CY1-CY0)/2;k=min(hx/abs(dx) if abs(dx)>1e-6 else 1e9,hy/abs(dy) if abs(dy)>1e-6 else 1e9);return (c+dx*k,Yc+dy*k)
    ca=[math.atan2(sy*(CY1-CY0)/2,sx*3.2)%(2*math.pi) for sx in(1,-1) for sy in(1,-1)];As=sorted({round(2*math.pi*i/n,6) for i in range(n)}|{round(v,6) for v in ca})
    for i in range(len(As)):
        a0,a1=As[i],As[(i+1)%len(As)];p0,p1=[(c+math.cos(a)*R,Yc+math.sin(a)*R) for a in(a0,a1)];e0,e1=edge(a0),edge(a1);w_.poly('gyp',[(*p0,zb),(*p1,zb),(*e1,zb),(*e0,zb)]);w_.poly('gyp',[(*p1,zb),(*p0,zb),(*p0,zt),(*p1,zt)])
    w_.poly('gyp',[(c+math.cos(a)*R,Yc+math.sin(a)*R,zt) for a in As[::-1]]);N_=40
    for i in range(N_):   # حزام إضاءة مخفي
        a0,a1=2*math.pi*i/N_,2*math.pi*(i+1)/N_;f=lambda a,r,z:(c+math.cos(a)*r,Yc+math.sin(a)*r,z);q.poly('gyp',[f(a0,1.05,zb+.06),f(a1,1.05,zb+.06),f(a1,1.22,zb+.06),f(a0,1.22,zb+.06)][::-1]);q.poly('gyp',[f(a0,1.05,zb+.06),f(a1,1.05,zb+.06),f(a1,1.05,zb+.16),f(a0,1.05,zb+.16)][::-1]);q.poly('led',[f(a0,1.07,zb+.062),f(a1,1.07,zb+.062),f(a1,1.20,zb+.062),f(a0,1.20,zb+.062)])
    LMP.append(('C',c,Yc,zt-.02,1.7,1.7,34,(1,.97,.91)));[spot(c+sx*2.6,Yc+sy*1.5,zb,12) for sx in(-1,1) for sy in(-1,1)]
    AT(c+2.2,CY1,180,cam_,z=zb);AT(c-1.2,Yc+1.75,180,lambda:(bx('chrome',-.01,.01,-.01,.01,0,.12),bx('blk2',-.22,.22,-.025,.025,-.19,0),pic('exit',0,.027,-.18),pic('exit',0,.0275,-.18)),z=zb-.12)
# ================= الدرج: ثلاثة متشابهة من الأرضي للخامس، وكل باب علوي مقفل =================
RSN=22;RR_=FL/RSN;TD=.28;SY0,SY1=10.35,15.30;YA=11.50;YB=YA+10*TD;ZT=FZ+5*FL
def stair(x0,S_,si):
    global q
    x1=x0+STW;cx=x0+STW/2;fl=[(cx+.07,x1),(x0,cx-.07)];TOP=ZT+2.95
    # جدران البئر بخامة بيضاء ووزرة تيرازو
    for s,F,a,b in(('W',Fr((x0,0,FZ),(0,1,0),(1,0,0)),SY0,SY1),('E',Fr((x1,0,FZ),(0,1,0),(-1,0,0)),SY0,SY1),('N',Fr((0,SY1,FZ),(1,0,0),(0,-1,0)),x0,x1)):
        for k in range(6): wall(w_,F,'iwall',a,b,k*FL,(k+1)*FL if k<5 else TOP-FZ)
        wcol(F,a,b,0,TOP-FZ,[])
    F=Fr((0,SY0,FZ),(1,0,0),(0,1,0));dx=x1-.72
    for k in range(6):
        z=k*FL;wall(w_,F,Paint(lambda u,v:'blkt' if v-z<.13 or 1.02<v-z<1.12 else 'terw' if v-z<1.1 else 'iwall',(),(z+.13,z+1.02,z+1.12)),x0,x1,z,z+FL if k<5 else TOP-FZ,[(dx,z,1.05,2.15,'hole')] if k==0 else [])
        if k: door('x',dx,SY0-.03,'gy',1,1,.08,1,FLO_[k],FZ+z,'grd');wcolz=None
        AT(dx-.92,SY0,0,lambda:(pic('f_%s%d'%(S_,k),0,.012,1.75),alarm(2.05),callp(1.30)),z=FZ+z)
        if k: AT(dx-1.28,SY0,0,extg,z=FZ+z)
        else: AT(dx-1.10,CY1,180,lambda:(pic('f_%s0'%S_,0,.012,1.72),alarm(2.0),callp(1.32),extg(1.25) if S_!='M' else None),z=FZ)
    wcol(F,x0,x1,0,TOP-FZ,[(dx,0,1.05,2.15)])
    flr('terz',x0,x1,SY0,SY1,FZ);cei('iwall',x0,x1,SY0,SY1,TOP)
    for k in range(6):
        z0=FZ+k*FL
        if k:   # بسطة الدور
            w_.box('iwall',x0,x1,SY0,YA,z0-.20,z0,'terz')
        led(cx,(SY0+YA)/2,(z0+FL-.20) if k<5 else TOP,.6,46)
        if k==5: break
        zm=z0+FL/2;w_.box('iwall',x0,x1,YB,SY1,zm-.20,zm,'terz')
        for f,(a,b) in enumerate(fl):
            up=f==0;zs=z0 if up else zm;y_=(lambda i:YA+i*TD) if up else (lambda i:YB-i*TD)
            for i in range(11):
                zt_=zs+(i+1)*RR_;ya=y_(i);P=[(a,ya,zt_-RR_),(b,ya,zt_-RR_),(b,ya,zt_),(a,ya,zt_)];w_.poly('terz',P if up else P[::-1])
                if i<10: yb=y_(i+1);yn=ya-.025*(1 if up else -1);P=[(a,yn,zt_),(b,yn,zt_),(b,yb,zt_),(a,yb,zt_)];w_.poly('terz',P if up else P[::-1]);P=[(a,yn,zt_-.035),(b,yn,zt_-.035),(b,yn,zt_),(a,yn,zt_)];q.poly('terz',P if up else P[::-1]);bx('blkt',a+.04,b-.04,min(yn+.035*(1 if up else -1),yn+.065*(1 if up else -1)),max(yn+.035*(1 if up else -1),yn+.065*(1 if up else -1)),zt_,zt_+.003)
                xs=a if up else b;y0_,y1_=y_(i),y_(min(i+1,10))   # جانب الدرج المكشوف
                if i<10: P=[(xs,y0_,zt_-RR_-.16),(xs,y1_,zt_-.16),(xs,y1_,zt_),(xs,y0_,zt_)];q.poly('iwall',P[::-1]);q.poly('iwall',P)
            ys,ye=y_(0),y_(10);zb0,zb1=zs-.18,zs+10*RR_-.18;P=[(a,ys,zb0),(a,ye,zb1),(b,ye,zb1),(b,ys,zb0)];w_.poly('iwall',P if up else P[::-1])
            # الوزرة المائلة على الجدار الجانبي
            X=x1 if up else x0;nx=-1 if up else 1;xo=X+nx*.012;L_=[(YA,z0,YB,zm)] if up else [(YB,zm,YA,z0+FL)]
            for ya,za,yb,zb in L_:
                for m_,d0,d1,o in(('terw',-.25,1.02,0),('blkt',1.02,1.12,.004)):
                    P=[(xo+nx*o,ya,za+d0),(xo+nx*o,yb,zb+d0),(xo+nx*o,yb,zb+d1),(xo+nx*o,ya,za+d1)];s=(yb-ya)*nx;w_.poly(m_,P if s>0 else P[::-1])
                tube('chrome',[(X+nx*.08,ya,za+.86),(X+nx*.08,yb,zb+.86)],.019,8);[cy('chrome',(X,ya+(yb-ya)*t,za+(zb-za)*t+.82),(X+nx*.08,ya+(yb-ya)*t,za+(zb-za)*t+.86),.008,n=6) for t in(.08,.5,.92)]
            # الدرابزين
            xr=(cx+.10) if up else (cx-.10);A_=(xr,YA if up else YB,zs+RR_);B_=(xr,YB if up else YA,zs+11*RR_)
            for h,r_ in((.92,.026),(.74,.010),(.58,.010),(.42,.010),(.26,.010)): tube('chrome',[(A_[0],A_[1],A_[2]+h),(B_[0],B_[1],B_[2]+h-RR_*0)],r_,8 if r_>.02 else 5)
            for t in(0,.33,.66,1): y=A_[1]+(B_[1]-A_[1])*t;z=A_[2]+(B_[2]-A_[2])*t;cy('chrome',(xr,y,z-.10),(xr,y,z+.92),.017,n=7)
        for zz,yy in((zm,YB+.0),): [tube('chrome',[(cx+.10,yy,zz+h+RR_*(1)),(cx,yy+.10,zz+h+RR_*.5),(cx-.10,yy,zz+h+RR_)],r_,6) for h,r_ in((.92,.026),(.58,.010),(.26,.010))]
        # وزرة البسطات
        for za,ya,yb,sides in((zm,YB,SY1,'WEN'),(z0,SY0,YA,'WE')):
            for s in sides:
                F=dict(W=Fr((x0+.012,0,za),(0,1,0),(1,0,0)),E=Fr((x1-.012,0,za),(0,1,0),(-1,0,0)),N=Fr((0,SY1-.012,za),(1,0,0),(0,-1,0)))[s];a,b=(x0,x1) if s=='N' else (ya,yb);wall(w_,F,Paint(lambda u,z:'blkt' if z<.13 or z>1.02 else 'terw',(),(.13,1.02)),a,b,0,1.12)
    for s in 'WE': F=dict(W=Fr((x0+.012,0,ZT),(0,1,0),(1,0,0)),E=Fr((x1-.012,0,ZT),(0,1,0),(-1,0,0)))[s];wall(w_,F,Paint(lambda u,z:'blkt' if z<.13 or z>1.02 else 'terw',(),(.13,1.02)),SY0,YA,0,1.12)
    for h,r_ in((.95,.026),(.74,.010),(.5,.010),(.26,.010)): tube('chrome',[(cx+.05,YA+.02,ZT+h),(x1-.02,YA+.02,ZT+h)],r_,8)   # حاجز آخر دور
    [cy('chrome',(x,YA+.02,ZT),(x,YA+.02,ZT+.95),.017,n=7) for x in(cx+.08,cx+.75,x1-.05)]
    col(cx-.06,cx+.06,YA+.05,YB,FZ,ZT+1);col(cx,x1,YA,YA+.06,ZT,ZT+1);col(x0,cx+.1,YB-.9,SY1,FZ,FZ+1.55)
    q.poly('iwall',[(x0,YB-.9,FZ),(cx-.07,YB-.9,FZ),(cx-.07,YB-.9,FZ+2.05),(x0,YB-.9,FZ+2.05)]);q.poly('iwall',[(cx-.02,YB-.9,FZ),(cx-.02,SY1,FZ),(cx-.02,SY1,FZ+1.7),(cx-.02,YB-.9,FZ+1.6)])
FLO_=['الدور الأرضي','الدور الأول','الدور الثاني','الدور الثالث','الدور الرابع','الدور الخامس']
for i,(x,s) in enumerate(zip(STX,'SMP')): stair(x,s,i)
# ================= المصاعد =================
def lift7(cx,yd,sg,z,recess=None):   # yd خط الباب، sg=+1 العربة للشمال
    global q
    F=Fr((cx,yd,z),(-sg,0,0) if sg<0 else (1,0,0),(0,-sg,0));fbox(q,F,'chrome',-.66,-.55,-.10,.03,0,2.10,True);fbox(q,F,'chrome',.55,.66,-.10,.03,0,2.10,True);fbox(q,F,'chrome',-.66,.66,-.10,.03,2.10,2.22,True)
    d=0 if sg<0 else 180;AT(cx,yd-sg*.012,d,lambda:pic('nofire',0,0,2.30),z=z);AT(cx+(.92 if sg>0 else -.92),yd,d,lambda:(bx('yelc',-.045,.045,.0,.06,1.42,1.66),tube('blk2',[(0,.04,1.42),(.02,.05,1.28),(-.02,.05,1.18),(.02,.04,1.08)],.008,5),bx('steelp',-.05,.05,0,.025,.86,1.12),bx('redm',-.018,.018,.025,.032,.96,1.0),pic('floor0',0,.012,1.78,.18,.11)),z=z)
    y0,y1=sorted((yd+sg*.14,yd+sg*1.85));x0,x1=cx-.85,cx+.85;C_='steelp'
    w_.poly('blkm',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]);w_.poly('chrome',[(x0,y0,z+2.3),(x0,y1,z+2.3),(x1,y1,z+2.3),(x1,y0,z+2.3)])
    for s,ho in(('W',0),('E',0),('N',sg<0),('S',sg>0)): Fw=SF[s](x0,x1,y0,y1,z);a,b=(x0,x1) if s in 'NS' else (y0,y1);iwallf(Fw,C_,a,b,0,2.3,[(cx,0,1.10,2.10)] if ho else [])
    w_.poly('chrome',[(cx-.55,min(yd,y0 if sg>0 else y1),z+.002),(cx+.55,min(yd,y0 if sg>0 else y1),z+.002),(cx+.55,max(yd,y0 if sg>0 else y1),z+.002),(cx-.55,max(yd,y0 if sg>0 else y1),z+.002)])
    yb=y1 if sg>0 else y0;AT(cx,yb-sg*.004,180 if sg>0 else 0,lambda:(bx('mirr',-.75,.75,0,.004,1.0,2.2),tube('chrome',[(-.75,.07,.92),(.75,.07,.92)],.018,9),[cy('chrome',(x,0,.92),(x,.07,.92),.010,n=6) for x in(-.7,.7)]),z=z)
    AT(x1-.004 if sg>0 else x0+.004,yd+sg*.55,90 if sg>0 else -90,lambda:pic('elv',0,.012,.75,.26,1.1,'chrome',.014),z=z);[spot(cx+a,yd+sg*(1.0+b),z+2.3,5) for a in(-.45,.45) for b in(-.4,.4)]
for i,x in enumerate(EVX):   # البهو الرخامي قدام المصعد
    a,b=x,x+EVW;c=x+EVW/2;ye=11.3;mt=Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw',(),(.15,1.06,1.2));flr('wmar',a,b,CY1,ye,FZ);cei('gyp',a,b,CY1,ye,FZ+CB);iwallf(Fr((a,0,FZ),(0,1,0),(1,0,0)),mt,CY1,ye,0,CB);iwallf(Fr((b,0,FZ),(0,1,0),(-1,0,0)),mt,CY1,ye,0,CB);iwallf(Fr((0,ye,FZ),(1,0,0),(0,-1,0)),mt,a,b,0,CB,[(c,0,1.12,2.12)]);lift7(c,ye,1,FZ);spot(c-.6,10.75,FZ+CB,12);spot(c+.6,10.75,FZ+CB,12)
# ================= غرف الجنوب (على الواجهة) =================
RY0,RY1=.3,5.9;RHt=2.80
WN=lambda *xs:[('S',x,2.35,1.35-FZ,1.55) for x in xs]
def lights(x0,x1,y0,y1,z,nx,ny,e=24,v=True):
    for i in range(nx):
        for j in range(ny): led(x0+(x1-x0)*(i+.5)/nx,y0+(y1-y0)*(j+.5)/ny,z,e=e)
    if v: vent((x0+x1)/2 if nx!=1 else x0+(x1-x0)*.8,(y0+y1)/2,z);sprk(x0+(x1-x0)*.3,y0+(y1-y0)*.25,z)
def swins(xs,fn,yw=RY0): [ (wreveal(x,yw=yw),AT(x,yw,0,fn,z=1.32)) for x in xs]
def sroom(x0,x1,d,dw,wins,wm='cgr',fm='ptile',y0=RY0,h=RHt,extra=(),cm='iceil',**k): room(x0,x1,y0,RY1,FZ,h,wm,fm,cm,[('N',d,dw)]+list(extra) if d else list(extra),WN(*wins),**k)
# --- المالية: صالة بورق جدران فضي وكنب ملوّن
sroom(5.8,15.5,14.0,1.05,(8.43,13.29),'wpap',cm='gyp');swins((8.43,13.29),lambda:blinds(2.4,1.62,.70));lights(5.8,15.5,RY0,RY1,FZ+RHt,3,1,20);[spot(x,y,FZ+RHt,9) for x in(7,10.5,14.2) for y in(1.3,4.9)]
def modsofa(L_):   # كنب مقوّس مجزأ
    n=len(L_)*5;R=1.55
    for i in range(n):
        a0,a1=[math.radians(200+140*(i+k)/n) for k in(0,1)];m=L_[i*len(L_)//n];f=lambda a,r,z:(math.cos(a)*r,math.sin(a)*r+R,z)
        q.poly(m,[f(a0,R-.02,.42),f(a1,R-.02,.42),f(a1,R-.72,.42),f(a0,R-.72,.42)]);q.poly('sofg',[f(a1,R-.72,.06),f(a0,R-.72,.06),f(a0,R-.72,.42),f(a1,R-.72,.42)]);q.poly('sofg',[f(a0,R,.06),f(a1,R,.06),f(a1,R,.42),f(a0,R,.42)])
        if (i*len(L_)//n)%2==0: q.poly(m,[f(a1,R-.20,.42),f(a0,R-.20,.42),f(a0,R-.16,.86),f(a1,R-.16,.86)]);q.poly(m,[f(a0,R,.42),f(a1,R,.42),f(a1,R,.86),f(a0,R,.86)]);q.poly(m,[f(a0,R-.16,.86),f(a0,R,.86),f(a1,R,.86),f(a1,R-.16,.86)][::-1])
    for a in(200,340): m=L_[0] if a==200 else L_[-1];c,s=math.cos(math.radians(a)),math.sin(math.radians(a));P=[(c*r,s*r+R,z) for r,z in((R,.06),(R-.72,.06),(R-.72,.42),(R,.42))];q.poly(m,P);q.poly(m,P[::-1])
AT(7.75,1.0,0,modsofa,['sofo','sofr','sofg','sofb','sofb'],c=1);AT(7.75,2.75,0,lambda:(cy('blk2',(0,0,0),(0,0,.40),.05,n=8),cy('wdd',(0,0,.40),(0,0,.44),.42,n=28)),c=1);AT(7.75,2.75,0,plant,.75,'cwhi',.07,.14,16,5,.22,z=FZ+.44)
AT(6.35,.80,0,plant,1.75,'cwhi',.18,.45,40,2,.6);AT(11.0,5.86,180,sofa,2.2,'sofl',None,c=1);AT(11.0,4.4,0,ctable,1.1,.6,.42,'wtop','blk2',c=1);AT(13.6,1.25,0,odesk,1.7,'wtop',True,c=1);AT(13.6,1.0,0,execch,'ivor',c=1);AT(13.2,2.55,180,visch,'ivor');AT(14.1,2.6,165,visch,'ivor');AT(5.8,4.5,-90,cab,1.6,.85,.42,'wtop',3,c=1);AT(5.8,4.5,-90,plant,.6,'cwhi',.08,.16,14,8,.2,z=FZ+.85);AT(9.0,5.9,180,lambda:pic('tree',0,.02,1.35,.6,.8,'brass'));AT(8.0,5.9,180,lambda:pic('p_cert',0,.02,1.5,None,None,'blk2'))
# --- القبول والتسجيل
sroom(15.7,25.8,24.0,2.0,(19.13,23.46),'pbl');swins((19.13,23.46),lambda:blinds(2.4,1.62,.55));lights(15.7,25.8,RY0,RY1,FZ+RHt,4,2,18)
for x in(18.0,20.9): AT(x,1.35,0,odesk,1.7,'wdd',False,c=1);AT(x,1.0,0,execch,c=1);AT(x-.4,2.75,180,visch);AT(x+.4,2.75,175,visch)
AT(15.7,2.6,-90,sofa,2.3,'leat','ivor',c=1);AT(17.2,4.3,0,ctable,.9,.6,.42,'wdd','wdd',c=1);AT(17.4,5.86,180,sofa,2.0,'leat','ivor',c=1);AT(25.76,2.4,90,shelf,1.4,1.9,.34,5,'cwhi',.8,c=1);AT(25.3,.8,0,plant,1.6,'cwhi',.17,.42,34,3,.5);AT(20.8,5.9,180,wboard,1.6,1.0);AT(15.75,4.9,-90,lambda:pic('p_vis',0,.02,1.15,None,None,'steelp'));AT(23.1,.35,0,cab,1.4,.62,.40,'wdl',3)
# --- غرفتا الحارس عند الثانوي، وعند الابتدائي + مستودع المياه: شباكها على المدخل الزجاجي
def groom(x0,x1,dx,side,wm='pbl'):
    room(x0,x1,2.2,RY1,FZ,2.6,wm,'ptile','iceil',[('N',dx,1.05)],[(side,3.45,1.7,1.15+.75-FZ,1.35)]);led((x0+x1)/2,4.1,FZ+2.6,e=20);F=SF[side](x0,x1,2.2,RY1,FZ);z0=1.14
    for a,b,c,d in((2.60,2.68,z0,z0+1.35),(4.22,4.30,z0,z0+1.35),(2.60,4.30,z0,z0+.08),(2.60,4.30,z0+1.27,z0+1.35)): fbox(q,F,'dkf',a,b,-.10,.02,c,d,True)
groom(26.15,27.90,27.05,'E');groom(31.90,33.35,32.6,'W');groom(72.65,74.10,73.4,'E');groom(78.10,79.85,78.95,'W')
AT(26.15,4.6,-90,lambda:(bx('wdl',-.55,.55,0,.5,.72,.76),bx('wdl',-.55,-.51,0,.5,0,.72),bx('wdl',.51,.55,0,.5,0,.72)),c=1);AT(26.9,4.6,90,visch);AT(26.15,4.6,-90,monitor,z=FZ+.76)
w_.poly('carr',[(31.92,2.25,FZ+.006),(33.33,2.25,FZ+.006),(33.33,4.4,FZ+.006),(31.92,4.4,FZ+.006)]);AT(33.3,2.5,90,qshelf);AT(33.33,3.9,90,lambda:(bx('chrome',-.35,.35,0,.02,1.62,1.66),[tube('chrome',[(x,.02,1.62),(x,.08,1.60),(x,.09,1.65)],.006,5) for x in(-.25,-.08,.08,.25)]))
AT(72.65,3.6,-90,lambda:(bx('blk2',-.09,.09,0,.06,1.35,1.52),bx('screenb',-.06,.0,.06,.063,1.43,1.49),bx('coolr',-.012,.012,0,.012,1.52,2.58)));AT(73.0,2.45,0,visch)
for i in range(3):
    for j in range(4):
        if (i,j)!=(0,3): AT(79.45-.36*0,2.42+.34*j,90,lambda:[bx('btl',-.16,.16,-.12,.12,.27*k,.27*k+.25) or bx('lblue',-.161,.161,-.121,.121,.27*k+.08,.27*k+.15) for k in range(4-i)],z=FZ) if i==0 else AT(79.45-.30*i,2.42+.34*j,90,lambda:[bx('btl',-.16,.16,-.12,.12,.27*k,.27*k+.25) or bx('lblue',-.161,.161,-.121,.121,.27*k+.08,.27*k+.15) for k in range(4-i)],z=FZ)
col(78.7,79.8,2.25,3.65,FZ,FZ+1.1)
# --- الموهبة
sroom(33.8,38.5,34.9,1.05,(35.9,),'pbl');swins((35.9,),lambda:blinds(2.4,1.62,.6));lights(33.8,38.5,RY0,RY1,FZ+RHt,2,2,18);AT(36.4,3.4,0,fieldt,c=1)
for x,y,d in((34.9,2.4,10),(36.0,2.3,-5),(37.1,2.35,-15),(35.2,4.5,170),(36.6,4.55,185),(37.8,3.4,95)): AT(x,y,d,lambda:(schair('redc')),z=FZ)
AT(38.46,1.8,90,shelf,1.6,1.7,.34,4,'cwhi',.9,c=1);AT(33.82,3.2,-90,wboard,2.0,1.1);AT(38.46,4.6,90,tv,1.45,.84,1.25);AT(34.3,.75,0,cab,.8,.8,.42,'wtop',2)
for i in range(4): bx(['btab','crt2','kred','sn2'][i],35.45+.42*i,35.80+.42*i,3.0,3.3,FZ+.745,FZ+.86)
# --- الموجه الطلابي
sroom(38.7,43.6,42.6,1.05,(41.2,),'pbl');swins((41.2,),lambda:blinds(2.4,1.62,.75));lights(38.7,43.6,RY0,RY1,FZ+RHt,2,2,18);AT(40.4,1.3,0,odesk,1.7,'wdd',False,c=1);AT(40.4,.95,0,execch,c=1);AT(40.0,2.7,180,visch);AT(40.9,2.75,170,visch);AT(38.74,4.2,-90,sofa,2.0,'leat','ivor',c=1);AT(40.2,4.5,0,ctable,.9,.55,.42,'wdd','wdd',c=1);AT(43.56,1.6,90,cab,1.5,.9,.45,'cwhi',3,c=1);AT(43.56,1.6,90,plant,.6,'cwhi',.08,.15,14,4,.2,z=FZ+.9);AT(38.72,1.7,-90,lambda:pic('p_val',0,.02,1.15,None,None,'steelp'));AT(43.2,4.4,0,lambda:cy('btab',(0,0,0),(0,0,.34),.12,.15,n=16),c=1)
# --- التربية الخاصة
sroom(43.8,48.8,44.7,1.05,(46.4,),'pbl');swins((46.4,),lambda:blinds(2.4,1.62,.5));lights(43.8,48.8,RY0,RY1,FZ+RHt,2,2,18);AT(46.6,1.3,0,odesk,1.7,'blk2',True,c=1);AT(46.6,.95,0,execch,c=1);AT(46.3,2.75,180,visch);AT(48.76,3.9,90,sofa,1.5,'cblk',None,c=1);AT(47.1,4.0,0,lambda:(bx('screenb',-.45,.45,-.28,.28,.38,.40),bx('blk2',-.40,.40,-.24,.24,.12,.14),[cy('chrome',(x,y,0),(x,y,.38),.02,n=8) for x in(-.38,.38) for y in(-.22,.22)]),c=1);AT(43.84,3.0,-90,shelf,1.2,1.7,.34,4,'cwhi',.7,c=1);AT(46.8,5.9,180,cab,1.6,1.0,.42,'kred',4,c=1);[AT(46.3+.3*i,5.7,180,lambda:bx('sgreen',-.05,.05,0,.2,0,.3),z=FZ+1.0) for i in range(4)];AT(48.4,.75,0,plant,1.5,'cwhi',.16,.4,30,6,.5)
# --- المشرف العام: السكرتير، ثم المكتب الخشبي، ثم غرفة الاجتماعات
sroom(57.3,62.2,58.5,1.05,(59.64,),'pbl',extra=[('E',2.2,1.05)]);swins((59.64,),lambda:roller(2.4,1.62,.40));lights(57.3,62.2,RY0,RY1,FZ+RHt,2,2,18);AT(59.7,1.35,0,odesk,1.9,'wdl',c=1);AT(59.7,.95,0,execch,c=1);AT(57.34,3.0,-90,sofa,2.0,'leat','ivor',c=1);AT(60.9,5.86,180,sofa,2.1,'leat','ivor',c=1);AT(60.9,4.4,0,ctable,.9,.5,.42,'wdd','wdd',c=1);AT(58.0,.35,0,cab,1.1,.75,.40,'wdl',2);AT(61.7,.8,0,plant,1.7,'wdd',.17,.4,36,7,.5);AT(57.32,4.9,-90,lambda:pic('p_vis',0,.02,1.15,None,None,'brass'))
door('y',62.3,2.2,'fg',1,1,.2,0,'مكتب المشرف العام',FZ,'dkf')
P_W=Paint(lambda u,z:'lat' if abs((u*1.0)%1.2)<.012 else 'wdp',tuple(1.2*k+d for k in range(47,58) for d in(0,.012)),())
sroom(62.4,67.3,None,0,(64.8,),{'S':'wdp','N':'iwall','W':'wdp','E':'iwall','*':'wdp'},extra=[('W',2.2,1.05),('E',4.9,1.05)],sk='wdd');swins((64.8,),lambda:(blinds(.75,1.62,1,'blin2'),None)[1]);AT(65.75,RY0,0,blinds,.55,1.62,1,'blin2',z=1.32);AT(63.85,RY0,0,blinds,.55,1.62,1,'blin2',z=1.32);lights(62.4,67.3,RY0,RY1,FZ+RHt,2,2,20)
def mdesk():   # مكتب المشرف: خشب غامق وأخضر مع جناح أمامي
    bx('wdd',-1.15,1.15,.0,.85,.74,.80);[bx('dgw',-1.10+.275*i,-1.10+.275*i+.26,.05,.80,.06,.74) for i in range(8)];bx('wdd',-1.12,1.12,.04,.81,0,.06);bx('wdd',-.42,.42,.85,1.75,.60,.65);cy('wdd',(0,1.75,.60),(0,1.75,.65),.42,n=28);cy('wdd',(0,1.75,0),(0,1.75,.06),.32,n=24);bx('dgw',-.20,.20,.85,1.85,.05,.60);bx('dgw',1.2,1.75,-.55,.55,0,.74);bx('wdd',1.17,1.78,-.58,.58,.74,.79)
    bx('mgreen',-.35,.35,.20,.62,.80,.805);AT(-.75,.55,195,monitor,z=.80);cy('cwhi',(0,1.6,.65),(0,1.6,.72),.10,.07,n=16);[cy('cwhi' if k%2 else 'pinkc',(math.cos(k)*.09,1.6+math.sin(k)*.09,.80+.03*(k%3)),(math.cos(k)*.09,1.6+math.sin(k)*.09,.84+.03*(k%3)),.035,.01,n=8) for k in range(9)];[tube('plgr',[(0,1.6,.70),(math.cos(k)*.09,1.6+math.sin(k)*.09,.81)],.005,4) for k in range(9)]
AT(64.6,5.05,180,mdesk);col(62.8,65.75,4.2,5.1,FZ,FZ+.8);col(64.1,65.05,3.05,4.3,FZ,FZ+.7);AT(64.6,5.32,180,execch);AT(65.0,5.9,180,lambda:(bx('wdd',-1.5,1.5,0,.40,0,.80),bx('wdd',-1.52,1.52,0,.42,.80,.84)),c=0)
def shield(k=0): bx('blk2',-.13,.13,.02,.06,0,.34);q.poly('brass',[(-.09,.062,.10),(0,.062,.03),(.09,.062,.10),(.10,.062,.30),(-.10,.062,.30)][::-1])
[AT(63.8+.42*i,5.72,180,shield,z=FZ+.84) for i in range(6)];[AT(63.9+.55*i,5.9,180,lambda:pic('p_cert',0,.02,1.55,.42,.30,'brass')) for i in range(5)]
AT(67.0,5.55,200,lambda:(cy('brass',(0,0,0),(0,0,.04),.16,n=18),cy('brass',(0,0,.04),(0,0,2.1),.014,n=8),cy('brass',(0,0,2.1),(0,0,2.18),.03,.0,n=8),[q.poly('mgreen',[(.02+.05*i,.03*(1 if i%2 else -1),.62),(.07+.05*i,.03*(-1 if i%2 else 1),.60),(.05+.035*i,.02*(-1 if i%2 else 1),2.0),(.015+.035*i,.02*(1 if i%2 else -1),2.05)]) for i in range(6)],[q.poly('mgreen',[(.02+.05*i,.03*(1 if i%2 else -1),.62),(.07+.05*i,.03*(-1 if i%2 else 1),.60),(.05+.035*i,.02*(-1 if i%2 else 1),2.0),(.015+.035*i,.02*(1 if i%2 else -1),2.05)][::-1]) for i in range(6)]))
AT(66.2,.34,0,sofa,1.9,'leat','ivor',c=1);AT(63.4,.34,0,sofa,1.2,'leat','ivor',c=1);AT(67.26,2.2,90,sofa,1.7,'leat','ivor',c=1);AT(65.2,1.75,0,ctable,1.1,.6,.42,'wdl','wdl',c=1);AT(62.80,3.65,0,plant,1.7,'wdd',.18,.42,36,9,.5);AT(67.28,3.75,90,tv,1.2,.70,1.25)
door('y',67.4,4.9,'fg',1,-1,.2,0,'غرفة الاجتماعات',FZ,'dkf')
sroom(67.5,72.4,None,0,(70.1,),'pbl',extra=[('W',4.9,1.05)]);swins((70.1,),lambda:blinds(2.4,1.62,.62));lights(67.5,72.4,RY0,RY1,FZ+RHt,2,3,18)
def mtable(): 
    P=[(-.55,-1.7),(.55,-1.7),(.72,-.9),(.75,0),(.72,.9),(.55,1.7),(-.55,1.7),(-.72,.9),(-.75,0),(-.72,-.9)];n=len(P);q.poly('wdd',[(*p,.76) for p in P]);[q.poly('mahd',[(*P[i],.70),(*P[(i+1)%n],.70),(*P[(i+1)%n],.76),(*P[i],.76)]) for i in range(n)];[bx('mahd',-.30,.30,y-.05,y+.05,0,.70) for y in(-1.1,1.1)];bx('mahd',-.04,.04,-1.1,1.1,.1,.5);[bx('screenb',s*.45-.17,s*.45+.17,y-.22,y+.22,.761,.764) for s in(-1,1) for y in(-1.1,-.35,.4,1.15)]
AT(70.3,3.0,0,mtable,c=1)
for y in(1.7,2.55,3.4,4.25): AT(69.1,y,-90,execch);AT(71.5,y,90,execch)
AT(70.3,1.05,0,execch,'greench');AT(72.36,5.3,90,lambda:(bx('cwhi',-.25,.25,0,.5,0,.85),bx('coolr',.16,.18,.5,.52,.4,.7)),c=1);AT(70.4,5.9,180,tv,1.7,.98,1.15);AT(68.0,.8,0,plant,1.4,'cwhi',.16,.4,28,10,.42)
# --- القبول الابتدائي: ممر داخلي وفصلان
room(80.4,90.2,4.75,RY1,FZ,2.7,'cgr','ptile','iceil',[('N',85.2,1.05),('S',84.1,1.05),('S',86.4,1.05)]);[led(x,5.3,FZ+2.7,e=18) for x in(82,85.2,88.4)];AT(80.42,5.3,-90,lambda:pic('p_rule',0,.02,1.4,None,None,'blk2'));AT(88.0,4.77,0,lambda:pic('p_vio',0,.02,1.15,None,None,'steelp'));AT(82.2,4.77,0,lambda:pic('p_teal',0,.02,1.15,None,None,'steelp'));AT(89.6,5.3,90,plant,1.4,'cwhi',.16,.4,28,11,.35)
CLS=Paint(lambda u,z:'cbei' if z<1.12 else 'cgr',(),(1.12,))
for x0,x1,d,wx,k in((80.4,85.15,84.1,82.46,0),(85.35,90.2,86.4,86.66,1)):
    room(x0,x1,RY0,4.60,FZ,RHt,CLS,'ptile','iceil',[('N',d,1.05)],WN(wx));swins((wx,),lambda:blinds(2.4,1.62,.55));lights(x0,x1,RY0,4.6,FZ+RHt,2,2,18);door('x',d,4.675,'dk',1,-1,.15,0,'الفصل',FZ,'dkf',sgn='r_c%d'%(k+1),side=1)
    ex=x0+.02 if k==0 else x1-.02;dg=-90 if k==0 else 90;AT(ex,2.6,dg,wboard,2.2,1.15,.95);AT(ex+(.03 if k==0 else -.03),2.05,dg,tv,1.5,.86,1.05);ox=x1-.02 if k==0 else x0+.02;AT(ox,2.9,-dg,gboard);AT(ox,1.2,-dg,wshelf,z=FZ+1.35);AT(ox,4.05 if k==0 else 3.9,-dg,lambda:pic('p_sched',0,.02,1.45,.62,.44));c=(x0+x1)/2
    AT(c-.1,1.75,0 if k==0 else 180,kidney,c=1);[AT(c-.1+math.cos(a)*1.30,1.9+math.sin(a)*1.15*(1 if k==0 else -1),math.degrees(math.atan2(math.sin(a)*(1 if k==0 else -1),math.cos(a)))+90,schair,'purc') for a in(.35,1.15,2.0,2.8)]
    for i,(x,y) in enumerate(((c-1.5,3.75),(c-.3,3.8),(c+.75,3.75))): 
        if abs(x-d)>.9 or 1: AT(x,y-.15,180,sdesk,'teal' if (i+k)%3==0 else 'wtop');AT(x,y-.62,0,schair,'purc' if i%2 else 'redc')
    AT(d+(-1.35 if k==0 else 1.35),4.58,180,lambda:pic('p_blue',0,.015,1.35,.5,.69))
# --- غرفة مقفلة قدامها كراسي (بدون اسم)
for u in(-.475,.475): bx('shad',92.7+u-.2,92.7+u+.2,5.70,5.72,FZ+1.1,FZ+1.9)
bx('blk2',91.7,93.7,5.60,5.62,FZ,FZ+2.15);AT(92.7,CY0+.10,0,seat3,c=1)
# --- دورة المياه
room(95.3,100.1,RY0,RY1,FZ,2.75,{'*':'bmar'},'bmar','gyp',[('N',96.6,1.05)],WN(97.6),sk=None);swins((97.6,),lambda:roller(2.4,1.62,.55));[spot(x,y,FZ+2.75,14) for x in(96.3,98.0,99.4) for y in(1.3,3.0,4.8)];AT(95.32,2.35,-90,basins,3.4,3,c=1);AT(95.33,4.75,-90,dryer);AT(97.5,5.88,180,lambda:pic('p_hlth',0,.012,1.1))
for i in range(3):   # الكبائن
    y0=RY0+.05+1.45*i;x0=98.25;w_.box('bmar',x0,100.1,y0+1.35,y0+1.45,FZ,FZ+2.15);col(x0,100.1,y0+1.35,y0+1.45,FZ,FZ+2.15);AT(100.08,y0+.68,90,wc,c=1);F=Fr((x0,0,FZ),(0,1,0),(-1,0,0));fbox(w_,F,'bmar',y0-.05,y0+.24,-.08,0,0,2.15,True);fbox(w_,F,'bmar',y0+1.14,y0+1.45,-.08,0,0,2.15,True);col(x0,x0+.08,y0-.05,y0+.24,FZ,FZ+2.15);col(x0,x0+.08,y0+1.14,y0+1.45,FZ,FZ+2.15);door('y',x0+.04,y0+.69,'wt',1,1,.08,0,'الحمام',FZ,'cwhi',h=2.05)
AT(97.6,RY0+.05,0,lambda:(bx('yel',-.2,.2,0,.35,.08,.42),tube('wdl',[(.1,.2,.4),(.18,.08,1.35)],.012,6)),c=1)
# ================= غرف الشمال =================
NY0,NY1=10.4,15.28
room(5.8,14.2,NY0,NY1,FZ,2.85,{'*':'wpap','S':'iwall'},'ptile','iceil',[('S',12.4,2.0)]);lights(5.8,14.2,NY0,NY1,FZ+2.85,3,2,22)
for x,y in((7.6,12.1),(10.0,12.0)):
    AT(x,y,0,hext,c=1);[AT(x+math.cos(k*1.05+.5)*1.12,y+math.sin(k*1.05+.5)*1.12,0,stool,'btab' if k%2 else 'blk2') for k in range(6)];[AT(x+math.cos(k*2.1)*.35,y+math.sin(k*2.1)*.35,k*70,robot,['kred','btab','sn2'][k],1.1,z=FZ+.73) for k in range(3)];bx('btab',x-.15,x+.1,y-.1,y+.1,FZ+.75,FZ+.85)
AT(12.3,14.1,0,fieldt,c=1);AT(7.6,15.25,180,curvesh,c=1);AT(9.9,15.26,180,shelf,1.7,1.9,.36,5,'cwhi',.85,c=1);AT(5.83,13.7,-90,shelf,1.4,1.9,.36,5,'cwhi',.85,c=1);AT(14.17,13.2,90,tv,1.65,.95,1.2);AT(8.0,NY0+.01,0,wboard,2.4,1.15);AT(5.84,11.6,-90,lambda:pic('p_back',0,.015,1.2,None,None,'steelp'));AT(13.8,10.8,0,plant,1.5,'cwhi',.16,.4,30,12,.38);AT(10.6,14.9,180,lambda:None)
# --- العيادة
room(40.6,48.9,NY0,NY1,FZ,2.85,'iwall','ptile','iceil',[('S',42.0,1.05)]);lights(40.6,48.9,NY0,NY1,FZ+2.85,3,2,22);AT(47.0,15.26,180,bed,c=1);AT(48.87,12.6,90,bed,c=1);AT(45.6,14.9,180,trol3,c=1);AT(44.9,12.6,90,screen3,3,.78,c=0);col(44.6,45.1,12.6,14.9,FZ,FZ+1.8);AT(41.9,14.1,180,odesk,1.7,'wtop',c=1);AT(41.9,14.7,180,execch,c=1);AT(41.4,12.7,0,visch);AT(42.6,12.65,-10,visch);AT(43.9,15.26,180,gcab,c=1);AT(48.4,14.9,180,oxyc);AT(40.62,12.4,-90,lambda:pic('p_hlth',0,.015,1.15,None,None,'sgreen'));AT(43.6,NY0,0,lambda:pic('p_teal',0,.015,1.15,None,None,'steelp'));AT(46.4,NY0,0,basins,1.1,1,c=1);AT(47.6,NY0,0,lambda:pic('p_rule',0,.015,1.4,None,None,'sgreen'));AT(40.95,15.0,0,plant,1.3,'cwhi',.15,.38,26,13,.34)
# ================= أثاث الممر =================
def wallpost(x,side,L,z=1.32,fr='steelp',p=.70):
    y=CY1 if side=='N' else CY0;d=180 if side=='N' else 0;n=len(L);[AT(x+(i-(n-1)/2)*p,y,d,lambda:pic(k,0,.03,z,None,None,fr)) for i,k in enumerate(L)]
def poufs(x,side,n,p=1.16):
    y=CY1-.04 if side=='N' else CY0+.04;d=180 if side=='N' else 0;[AT(x+(i-(n-1)/2)*p,y,d,pouf) for i in range(n)];col(x-n*p/2,x+n*p/2,*( (y-.62,y) if side=='N' else (y,y+.62)),FZ,FZ+.43)
def pl(x,side,h=1.5,sd=1,pot='cwhi',**k): AT(x,CY1-.36 if side=='N' else CY0+.36,0,plant,h,pot,sd=sd,c=0,**k);y=CY1-.36 if side=='N' else CY0+.36;col(x-.18,x+.18,y-.18,y+.18,FZ,FZ+1)
# الثانوي: كاونتر الاستقبال مقابل الباب
AT(29.6,8.98,180,recdesk,3.2);col(28.0,31.2,7.85,8.7,FZ,FZ+1.15);AT(29.6,9.85,180,execch);wallpost(29.9,'N',['p_vio','p_back','p_blue'],1.34);AT(29.9,CY1,180,lambda:pic('p_tag',0,.03,2.26,.62,.20,'steelp'));poufs(25.4,'N',2);pl(27.2,'N',1.6,21);pl(33.2,'N',1.6,22);poufs(19.8,'S',3);pl(17.6,'S',1.5,23);wallpost(19.8,'S',['p_green','p_teal'],1.34);AT(25.7,CY0,0,lambda:None);AT(9.0,CY1,180,hosecab);poufs(8.2,'S',3);wallpost(8.2,'S',['p_val','p_vis'],1.30,p=.85);AT(7.0,CY1-.35,180,rollup,'u_blue')
AT(25.2+1.25,CY0+.02,0,extg)
# بين الثانوي والمتوسط: مقاعد وإعلانات وعيادة وشاشة
poufs(47.2,'S',0);wallpost(39.9,'N',['p_green','p_blue'],1.34);AT(43.3,CY1-.42,180,rollup,'u_clin');AT(45.6,CY1,180,tv,1.75,1.0,1.30);AT(45.6,CY1-.75,0,ropes,2,1.15);col(44.4,46.8,9.40,9.50,FZ,FZ+.95);AT(47.9,CY1,180,hosecab);pl(47.9,'N',1.35,24);AT(49.3,CY1,180,lambda:pic('p_vis',0,.03,1.30,None,None,'steelp'))
poufs(38.6,'S',5);wallpost(38.6,'S',['p_green','p_vio','p_back'],1.34);pl(36.1,'S',1.6,25);pl(47.2,'S',1.6,26);AT(46.0,CY0+.02,0,lambda:None);AT(33.6,CY1-.4,180,rollup,'u_vio')
# المتوسط: لوحة الافتتاح بالستائر وطاولة الحارس
def openp(): pic('plaque',0,.03,1.40,1.5,.75,'brass');cy('brass',(-1.35,.09,2.52),(1.35,.09,2.52),.018,n=8);curtain(.62,2.50,-1.30);AT(0,0,0,lambda:None)
AT(53,CY1,180,openp,z=FZ);AT(53,CY1,180,lambda:curtain(-.62,2.50,1.30),z=FZ);AT(53.0,8.75,180,gdesk);col(52.0,54.0,7.9,8.8,FZ,FZ+.82);AT(53.0,9.45,180,visch);pl(50.8,'N',1.6,27);pl(55.2,'N',1.6,28)
AT(60.6,CY1,180,lambda:pic('mural',0,.035,1.42,4.2,1.0));pl(58.5,'N',1.7,29);AT(63.0,CY1-.42,180,rollup,'u_teach');AT(71.0,CY1-.04,180,seat3,c=1);AT(73.0,CY1-.04,180,seat3,c=1);AT(72.0,CY1,180,lambda:pic('tree',0,.03,1.40,None,None,'steelp'));AT(61.2,CY0+.04,0,seat3,c=1);AT(63.4,CY0+.04,0,seat3,c=1);AT(65.6,CY0+.04,0,seat3,c=1);pl(67.2,'S',1.5,30);pl(57.4,'S',1.5,31);poufs(70.0,'S',3);wallpost(70.0,'S',['p_teal','p_blue','p_green'],1.34);wallpost(64.0,'S',['p_val','p_vis'],1.30,p=.85)
for i,(x,y,d) in enumerate([(53.4,5.9,0),(53.2,6.7,0),(55.6,6.95,-60),(56.8,7.05,-90),(58.0,7.1,-88),(59.2,7.05,-92),(60.4,7.15,-90),(61.6,7.1,-87),(62.8,7.6,-60),(63.9,8.4,-40),(64.9,9.2,-25)]): fpic('s%d'%(i%4+1),x,y,FZ+.009,.44,.38,d)
# الابتدائي: طاولة خشب فاتح ولوحة القسم
AT(75.6,8.85,180,gdesk);col(74.6,76.6,8.0,8.9,FZ,FZ+.82);AT(75.6,9.55,180,visch);AT(74.6,9.6,165,visch);AT(80.9,CY1,180,lambda:pic('prim',0,.03,1.36,2.9,1.05));pl(78.6,'N',1.6,32);AT(85.0+.35,CY1-.42,180,lambda:None);AT(77.6,CY1,180,hosecab,.95,.78,1.0);poufs(81.8,'S',3);pl(88.6,'S',1.5,33);AT(87.0,CY0+.04,0,seat3,c=1);pl(90.2,'S',1.45,34,'pott');pl(95.4,'S',1.4,35,'pott');wallpost(81.8,'S',['p_back','p_green','p_vio'],1.34);AT(99.4,CY0+.04,0,lambda:None)
AT(CX1-.05,Yc,90,lambda:pic('welcome',0,.10,.10,3.4,2.2,'wdl',.12));AT(CX1-.06,Yc,90,lambda:bx('blk2',-1.7,1.7,0,.06,.02,.10));AT(CX0+.03,Yc,-90,lambda:pic('prim',0,.0,1.35,.01,.01));AT(CX0+.04,Yc,-90,lambda:pic('plaque',0,.03,1.40,1.7,.85,'brass'));pl(6.3,'S',1.7,36);pl(99.5,'N',1.7,37)
AT(94.7,CY1,180,lambda:pic('p_sched',0,.03,1.40,.9,.64,'steelp'))
exec(compile(open(D7+'/in7c.py',encoding='utf8').read(),'in7c','exec'))

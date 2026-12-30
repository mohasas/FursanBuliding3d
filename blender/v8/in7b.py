# ================= الممر الرئيسي والاستقبالات الثلاث =================
zone7('C');CY0,CY1=6.1,10.2;EDY=7.55;CX0,CX1=13.0,93.0;CH=2.95;CB=2.80;GX=[29.9,53.0,76.1];GW=[1.8,2.6,1.8]
flr('wmar',CX0,CX1,CY0,CY1,FZ)
# أبواب الممر: (جهة,موضع,نوع,درف,اسم,لوحة,مقفل,اتجاه الفتح)
CD_=[('S',14.6,'dk',2,'الإدارة المالية',None,1),('S',19.4,'dk',2,'الإدارة المالية','r_fin',0),('S',25.6,'dk',1,'دورة المياه','r_wc',0),('S',27.15,'dk',1,'غرفة الحارس',None,1),
 ('S',32.6,'dk',1,'غرفة الحارس','r_grd',0),('S',34.6,'dk',1,'غرفة الموهبة','r_gift',0),('S',47.0,'dk',1,'القبول والتسجيل للمتوسط والثانوي','r_adm',0),('S',49.3,'dk',1,'غرفة الحارس',None,0),
 ('S',56.7,'dk',1,'القبول والتسجيل للابتدائي',None,0),('S',58.9,'dk',1,'غرفة',None,1),('S',64.6,'dk',1,'القبول والتسجيل للابتدائي','r_admp',0),('S',71.7,'dk',1,'دورة المياه','r_wc',0),('S',73.4,'dk',1,'غرفة الحارس','r_grd',1),
 ('S',78.95,'dk',1,'غرفة الحارس','r_grd',0),('S',81.0,'dk',1,'المشرف العام','r_sup',0),('S',91.4,'dk',2,'غرفة مقفلة',None,1),
 ('N',22.6,'ww',1,'التربية الخاصة والموجه الطلابي','r_spec',0),('N',30.2,'gp',1,'الكراج',None,0),('N',46.4,'dk',1,'العيادة',None,0),('N',59.8,'gp',1,'ساحة المتوسط','r_court',0),('N',66.4,'gp',1,'غرفة التحكم','r_ctrl',1),('N',76.1,'gp',1,'الكراج',None,0),('N',80.2,'gp',1,'ساحة الابتدائي','r_court',0)]
STX=[13.05,61.0,90.09];STW=2.86;EVX=[18.1,85.3];EVW=2.3
SDX=lambda x:x+.72 if x<20 else x+STW-.72
SD=[('N',SDX(x),'gy',1,'الدرج','f_%s0'%s,0) for x,s in zip(STX,'SMP')]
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
    F=SF[s](CX0,CX1,CY0,CY1,FZ);iwallf(F,Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2)),CY0,CY1,0,CB,[(EDY,0,D2,2.15)]);[(fbox(q,F,'gmar',a,b,0,.022,0,.13),fbox(q,F,'gmar',a,b,0,.030,1.15,1.20)) for a,b in((CY0,EDY-D2/2-.06),(EDY+D2/2+.06,CY1))]
door('y',CX0-.1,EDY,'dk',2,-1,.2,0,'معمل الروبوت',FZ,'dkf',sgn='r_lab',side=-1);door('y',CX1+.1,EDY,'ds',2,1,.2,0,'قاعة تدريب',FZ,'dkf',sgn='r_train',side=1)
for s,x,k,n,nm,sg,lk in CD_+SD:
    y=CY0-.1 if s=='S' else CY1+.075;t=.2 if s=='S' else .15;door('x',x,y,k,n,(-1 if s=='S' else 1),t,lk,nm,FZ,'dkf' if k in('dk','ww') else 'grd',sgn=sg,side=1 if s=='S' else -1,grp=None)
# مداخل الاستقبال: البهو بين الباب الخارجي والممر
def wains(F,a,b): 
    mt=Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2));iwallf(F,mt,a,b,0,CB);fbox(q,F,'gmar',a,b,0,.022,0,.13);fbox(q,F,'gmar',a,b,0,.030,1.15,1.20)
for i,(c,hw) in enumerate(zip(GX,GW)):
    x0,x1=c-hw,c+hw;flr('wmar',x0,x1,5.1,CY0,FZ);cei('gyp',x0,x1,5.1,CY0,FZ+CB);wains(Fr((x0,0,FZ),(0,1,0),(1,0,0)),5.1,CY0);wains(Fr((x1,0,FZ),(0,1,0),(-1,0,0)),5.1,CY0);F=Fr((0,5.1,FZ),(1,0,0),(0,1,0));iwallf(F,Paint(lambda u,z:'gmar' if z<.15 or 1.06<z<1.2 else 'wmarw' if z<1.1 else 'iwall',(),(.15,1.06,1.2)),x0,x1,0,CB,[(c,0,2.18,2.56)]);door('x',c,5.0,'mah',2,1,.2,0,'البوابة',FZ,'mah',op=86);spot(c-1.0,5.55,FZ+CB);spot(c+1.0,5.55,FZ+CB)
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
        a0,a1=2*math.pi*i/N_,2*math.pi*(i+1)/N_;f=lambda a,r,z:(c+math.cos(a)*r,Yc+math.sin(a)*r,z);q.poly('gyp',[f(a0,1.05,zb+.06),f(a1,1.05,zb+.06),f(a1,1.22,zb+.06),f(a0,1.22,zb+.06)]);q.poly('gyp',[f(a0,1.05,zb+.06),f(a1,1.05,zb+.06),f(a1,1.05,zb+.16),f(a0,1.05,zb+.16)][::-1]);q.poly('gyp',[f(a0,1.22,zb+.06),f(a1,1.22,zb+.06),f(a1,1.22,zb+.16),f(a0,1.22,zb+.16)]);q.poly('led',[f(a0,1.07,zb+.062),f(a1,1.07,zb+.062),f(a1,1.20,zb+.062),f(a0,1.20,zb+.062)][::-1])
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
        z=k*FL;wall(w_,F,Paint(lambda u,v:'blkt' if v-z<.13 or 1.02<v-z<1.12 else 'terw' if v-z<1.1 else 'iwall',(),(z+.13,z+1.02,z+1.12)),x0,x1,z,z+FL if k<5 else TOP-FZ,[(dx,z,D1,2.15,'hole')] if k==0 else [])
        if k: door('x',dx,SY0-.03,'gy',1,1,.08,1,FLO_[k],FZ+z,'grd');wcolz=None
        AT(dx-.92,SY0,0,lambda:(pic('f_%s%d'%(S_,k),0,.012,1.75),alarm(2.05),callp(1.30)),z=FZ+z)
        if k: AT(dx-1.28,SY0,0,extg,z=FZ+z)
        else: AT(dx-1.10,CY1,180,lambda:(pic('f_%s0'%S_,0,.012,1.72),alarm(2.0),callp(1.32),extg(1.25) if S_!='M' else None),z=FZ)
    wcol(F,x0,x1,0,TOP-FZ,[(dx,0,D1,2.15)])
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
def mirror_stair(x0,S_,si):   # يبني الدرج ثم يعكسه حول منتصفه، والكتابات ترجع مقروءة
    global q,w_,LMP,DOORS
    oq,ow,oL,oD,n0=q,w_,LMP,DOORS,len(IBX['C']);q=G7();w_=G7();LMP=[];DOORS=[];stair(x0,S_,si);tq,tw,tL,tD=q,w_,LMP,DOORS;q,w_,LMP,DOORS=oq,ow,oL,oD;c2=2*x0+STW
    for t,o in((tq,q),(tw,w_)):
        b0=len(o.v);o.v+=[(c2-v[0],v[1],v[2]) for v in t.v]
        for i,(f,mi,sm) in enumerate(zip(t.f,t.m,t.sm)):
            if i in t.uv: u=t.uv[i];u=[u[1],u[0],u[3],u[2]] if len(u)==4 else u;o.uv[len(o.f)]=u[::-1]
            o.f.append(tuple(b0+j for j in f[::-1]));o.m.append(o.mi(t.names[mi]));o.sm.append(sm)
    for l in tL: l=list(l);l[1]=c2-l[1];LMP.append(tuple(l))
    for d in tD: d['p'][0]=round(c2-d['p'][0],3);d['c']=round(math.pi-d['c'],4);d['o']=round(math.pi-d['o'],4);d['b'][0],d['b'][1]=round(c2-d['b'][1],3),round(c2-d['b'][0],3);DOORS.append(d)
    for e in IBX['C'][n0:]: e[0],e[1]=round(c2-e[1],3),round(c2-e[0],3)
for i,(x,s) in enumerate(zip(STX,'SMP')): (mirror_stair if i==0 else stair)(x,s,i)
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
def sroom(x0,x1,d,dw,wins,wm='cgr',fm='ptile',y0=RY0,h=RHt,extra=(),cm='iceil',**k): room(x0,x1,y0,RY1,FZ,h,wm,fm,cm,[('N',d,D2 if dw>1.5 else D1)]+list(extra) if d else list(extra),WN(*wins),**k)
def modsofa(L_):   # كنب مقوّس مجزأ
    n=len(L_)*5;R=1.55
    for i in range(n):
        a0,a1=[math.radians(200+140*(i+k)/n) for k in(0,1)];m=L_[i*len(L_)//n];f=lambda a,r,z:(math.cos(a)*r,math.sin(a)*r+R,z)
        q.poly(m,[f(a0,R-.02,.42),f(a1,R-.02,.42),f(a1,R-.72,.42),f(a0,R-.72,.42)]);q.poly('sofg',[f(a1,R-.72,.06),f(a0,R-.72,.06),f(a0,R-.72,.42),f(a1,R-.72,.42)]);q.poly('sofg',[f(a0,R,.06),f(a1,R,.06),f(a1,R,.42),f(a0,R,.42)])
        if (i*len(L_)//n)%2==0: q.poly(m,[f(a1,R-.20,.42),f(a0,R-.20,.42),f(a0,R-.16,.86),f(a1,R-.16,.86)]);q.poly(m,[f(a0,R,.42),f(a1,R,.42),f(a1,R,.86),f(a0,R,.86)]);q.poly(m,[f(a0,R-.16,.86),f(a0,R,.86),f(a1,R,.86),f(a1,R-.16,.86)][::-1])
    for i in range(n):
        if (i*len(L_)//n)%2==0 and i%5 in(0,4): a=math.radians(200+140*(i+(i%5==4))/n);both(L_[i*len(L_)//n],[f(a,R-.20,.42),f(a,R,.42),f(a,R,.86),f(a,R-.16,.86)])
    for a in(200,340): m=L_[0] if a==200 else L_[-1];c,s=math.cos(math.radians(a)),math.sin(math.radians(a));P=[(c*r,s*r+R,z) for r,z in((R,.06),(R-.72,.06),(R-.72,.42),(R,.42))];q.poly(m,P);q.poly(m,P[::-1])
def groom(x0,x1,dx,side,wm='pbl'):
    room(x0,x1,2.2,RY1,FZ,2.6,wm,'ptile','iceil',[('N',dx,D1)],[(side,3.45,1.7,1.15+.75-FZ,1.35)]);led((x0+x1)/2,4.1,FZ+2.6,e=20);F=SF[side](x0,x1,2.2,RY1,FZ);z0=1.14
    for a,b,c,d in((2.60,2.68,z0,z0+1.35),(4.22,4.30,z0,z0+1.35),(2.60,4.30,z0,z0+.08),(2.60,4.30,z0+1.27,z0+1.35)): fbox(q,F,'dkf',a,b,-.10,.02,c,d,True)
P_W=Paint(lambda u,z:'lat' if abs((u*1.0)%1.2)<.012 else 'wdp',tuple(1.2*k+d for k in range(60,80) for d in(0,.012)),())
def mdesk():   # مكتب المشرف: خشب غامق وأخضر مع جناح أمامي
    bx('wdd',-1.15,1.15,.0,.85,.74,.80);[bx('dgw',-1.10+.275*i,-1.10+.275*i+.26,.05,.80,.06,.74) for i in range(8)];bx('wdd',-1.12,1.12,.04,.81,0,.06);bx('wdd',-.42,.42,.85,1.75,.60,.65);cy('wdd',(0,1.75,.60),(0,1.75,.65),.42,n=28);cy('wdd',(0,1.75,0),(0,1.75,.06),.32,n=24);bx('dgw',-.20,.20,.85,1.85,.05,.60);bx('dgw',1.2,1.75,-.55,.55,0,.74);bx('wdd',1.17,1.78,-.58,.58,.74,.79)
    bx('mgreen',-.35,.35,.20,.62,.80,.805);AT(-.75,.55,195,monitor,z=.80);cy('cwhi',(0,1.6,.65),(0,1.6,.72),.10,.07,n=16);[cy('cwhi' if k%2 else 'pinkc',(math.cos(k)*.09,1.6+math.sin(k)*.09,.80+.03*(k%3)),(math.cos(k)*.09,1.6+math.sin(k)*.09,.84+.03*(k%3)),.035,.01,n=8) for k in range(9)];[tube('plgr',[(0,1.6,.70),(math.cos(k)*.09,1.6+math.sin(k)*.09,.81)],.005,4) for k in range(9)]
def shield(k=0): bx('blk2',-.13,.13,.02,.06,0,.34);q.poly('brass',[(-.09,.062,.10),(0,.062,.03),(.09,.062,.10),(.10,.062,.30),(-.10,.062,.30)][::-1])
def mtable(): 
    P=[(-.55,-1.7),(.55,-1.7),(.72,-.9),(.75,0),(.72,.9),(.55,1.7),(-.55,1.7),(-.72,.9),(-.75,0),(-.72,-.9)];n=len(P);q.poly('wdd',[(*p,.76) for p in P]);[q.poly('mahd',[(*P[i],.70),(*P[(i+1)%n],.70),(*P[(i+1)%n],.76),(*P[i],.76)]) for i in range(n)];[bx('mahd',-.30,.30,y-.05,y+.05,0,.70) for y in(-1.1,1.1)];bx('mahd',-.04,.04,-1.1,1.1,.1,.5);[bx('screenb',s*.45-.17,s*.45+.17,y-.22,y+.22,.761,.764) for s in(-1,1) for y in(-1.1,-.35,.4,1.15)]
CLS=Paint(lambda u,z:'cbei' if z<1.12 else 'cgr',(),(1.12,))
def gflag(): return (cy('brass',(0,0,0),(0,0,.04),.16,n=18),cy('brass',(0,0,.04),(0,0,2.1),.014,n=8),cy('brass',(0,0,2.1),(0,0,2.18),.03,.0,n=8),[q.poly('mgreen',[(.02+.05*i,.03*(1 if i%2 else -1),.62),(.07+.05*i,.03*(-1 if i%2 else 1),.60),(.05+.035*i,.02*(-1 if i%2 else 1),2.0),(.015+.035*i,.02*(1 if i%2 else -1),2.05)]) for i in range(6)],[q.poly('mgreen',[(.02+.05*i,.03*(1 if i%2 else -1),.62),(.07+.05*i,.03*(-1 if i%2 else 1),.60),(.05+.035*i,.02*(-1 if i%2 else 1),2.0),(.015+.035*i,.02*(1 if i%2 else -1),2.05)][::-1]) for i in range(6)])
MAT.update(lgrn=((.80,.87,.835),.7,'plain'));M['lgrn']=mkmat('lgrn');MI['lgrn']=MAT['lgrn']
WD=['blin2','blin']
# --- الإدارة المالية: صالة ورق جدران، كنب ملوّن، ثلاثة مكاتب
FX0,FX1=5.8,21.4;FWm={'*':'wpap','E':'cgr','W':'cgr'}
room(FX0,FX1,RY0,RY1,FZ,RHt,FWm,'ptile','gyp',[('N',14.6,D2),('N',19.4,D2)],WN(8.43,13.29,19.13));swins((8.43,13.29,19.13),lambda:blinds(2.95,1.62,.62));[led(x,y,FZ+RHt,e=20) for x in(7.6,11.2,14.8,18.6) for y in(1.9,4.4)];[spot(x,y,FZ+RHt,9) for x in(6.6,9.4,13.0,16.7,20.4) for y in(1.0,3.2,5.2)];vent(9.4,3.0,FZ+RHt);vent(17.6,3.2,FZ+RHt)
AT(16.2,.75,0,modsofa,['sofo','sofg','sofr','sofb','sofb'],c=1)
def mtab(): bx('wtop',-.55,.55,-.32,.32,.42,.45);[bx('blk2',x-.02,x+.02,y-.02,y+.02,0,.42) for x in(-.5,.5) for y in(-.28,.28)];bx('wtop',-.5,.5,-.28,.28,.14,.16)
def rtab(): cy('blk2',(0,0,.02),(0,0,.44),.03,n=8);cy('wdd',(0,0,.44),(0,0,.48),.36,n=26);[tube('blk2',[(math.cos(a)*.26,math.sin(a)*.26,0),(0,0,.30)],.014,5) for a in(.8,2.37,3.94,5.5)]
AT(16.2,2.75,0,mtab,c=1);AT(18.2,1.0,0,rtab,c=1);AT(20.8,.85,0,plant,1.8,'cwhi',.18,.45,40,2,.6)
def gsofa(): bx('sofg',-.95,.95,.04,.80,.22,.34);bx('cwhi',-.95,.95,.04,.80,.18,.22);[bx('sofl',x0,x1,.24,.78,.34,.46) or bx('sofl',x0,x1,.06,.24,.36,.80) for x0,x1 in((-.80,-.18),(.18,.80))];bx('wdd',-.18,.18,.10,.78,.34,.52);[bx('sofg',s*.88-.07,s*.88+.07,.04,.80,.34,.62) for s in(-1,1)];bx('sofg',-.95,.95,.0,.07,.30,.80);[bx('chrome',x-.02,x+.02,y-.02,y+.02,0,.18) for x in(-.88,.88) for y in(.1,.72)]
AT(11.0,5.88,180,gsofa,c=1);AT(12.7,5.88,180,lambda:(bx('cwhi',-.32,.32,.03,.68,.03,1.62),bx('coolr',-.32,.32,.681,.684,1.10,1.115),bx('chrome',.24,.27,.68,.72,1.18,1.45),bx('chrome',.24,.27,.68,.72,.70,1.04)),c=1)
w_.box('cgr',9.5,9.95,3.0,3.45,FZ,FZ+RHt);col(9.5,9.95,3.0,3.45,FZ,FZ+RHt);AT(9.72,2.98,180,lambda:[bx('blk2',-.40,.40,.02,.42,z,z+.02) for z in(.12,.32,.52)] and [cy('chrome',(x,y,0),(x,y,.54),.018,n=8) for x in(-.38,.38) for y in(.05,.40)],c=1)
def fdesk():   # مكتب أبيض بجوانب سودا مخرمة
    bx('wtop',-.85,.85,0,.75,.72,.76);bx('blk2',-.86,.86,.72,.76,.62,.765)
    for s in(-1,1):
        bx('blk2',s*.83-.02,s*.83+.02,0,.75,0,.72)
        for i in range(4):
            for j in range(4): y,z=.12+.17*i,.12+.17*j;x=s*.852;P=[(x,y-.06,z),(x,y,z-.06),(x,y+.06,z),(x,y,z+.06)];q.poly('coolr',P if s>0 else P[::-1])
    AT(-.2,.6,180,monitor,z=.76);bx('board',.42,.70,.2,.42,.76,.80);cy('blk2',(.6,.58,.76),(.6,.58,.86),.035,n=10)
for x,y,d in((7.3,.95,0),(11.4,.95,0),(6.35,4.9,-90)):
    c_,s_=math.cos(math.radians(d)),math.sin(math.radians(d));AT(x,y,d,fdesk,c=1);AT(x+.30*s_,y-.30*c_,d,execch,'ivor');AT(x-1.15*s_-.35*c_,y+1.15*c_-.35*s_,d+180,visch,'ivor')
AT(8.9,5.88,180,cab,1.6,.85,.42,'wtop',3,c=1);AT(8.9,5.75,180,plant,.6,'cwhi',.08,.16,14,8,.2,z=FZ+.85);AT(17.0,5.9,180,lambda:pic('p_cert',0,.02,1.5,.42,.3,'brass'));AT(21.38,3.2,90,lambda:pic('tree',0,.02,1.35,None,None,'steelp'));AT(6.3,.75,0,plant,1.5,'cwhi',.16,.4,30,5,.45)
# --- دورات المياه الرخام: الكاونتر الأسود على اليمين والكبائن على اليسار
def wcroom(x0,x1,dx,wx):
    room(x0,x1,RY0,RY1,FZ,2.75,{'*':'bmar'},'bmar','gyp',[('N',dx,D1)],WN(wx),sk=None);swins((wx,),lambda:roller(2.95,1.62,.42));[spot(x,y,FZ+2.75,15) for x in((x0*3+x1)/4,(x0+x1*3)/4) for y in(1.0,2.6,4.2,5.3)]
    AT(x0+.02,2.35,-90,basins,3.6,3,c=1);AT(x0+.02,5.0,-90,dryer);AT(x0+.9,5.88,180,lambda:pic('p_hlth',0,.012,1.15))
    xs=x1-1.35;w_.box('bmar',xs,x1,4.10,4.20,FZ,FZ+2.75);col(xs,x1,4.10,4.20,FZ,FZ+2.75)
    for i in range(3):
        y0=RY0+.03+1.265*i
        if i: w_.box('bmar',xs,x1,y0-.05,y0+.05,FZ,FZ+2.15);col(xs,x1,y0-.05,y0+.05,FZ,FZ+2.15)
        AT(x1-.02,y0+.63,90,wc,c=1);F=Fr((xs,0,FZ),(0,1,0),(-1,0,0))
        for a,b in((y0,y0+.27),(y0+.99,y0+1.265)): fbox(w_,F,'bmar',a,b,-.08,0,0,2.15,True);col(xs,xs+.08,a,b,FZ,FZ+2.15)
        door('y',xs+.04,y0+.63,'wt',1,1,.08,0,'الحمام',FZ,'cwhi',h=2.05)
    AT(x0+.45,RY0+.05,0,lambda:cy('steelp',(0,.18,0),(0,.18,.42),.14,n=18),c=1)
wcroom(21.6,26.05,25.5,23.46);wcroom(69.1,72.45,71.7,70.1)
# --- غرف الحراس: شباكها على المدخل الزجاجي
groom(26.2,27.95,27.15,'E');groom(31.90,33.35,32.6,'W');groom(48.85,50.3,49.3,'E');groom(55.7,57.15,56.7,'W');groom(72.6,74.10,73.4,'E');groom(78.10,79.85,78.95,'W')
w_.poly('carr',[(31.92,2.25,FZ+.006),(33.33,2.25,FZ+.006),(33.33,4.4,FZ+.006),(31.92,4.4,FZ+.006)]);AT(33.33,3.9,90,lambda:(bx('chrome',-.35,.35,0,.02,1.62,1.66),[tube('chrome',[(x,.02,1.62),(x,.08,1.60),(x,.09,1.65)],.006,5) for x in(-.25,-.08,.08,.25)]))
def gdsk(): bx('wdl',-.55,.55,0,.5,.72,.76);bx('wdl',-.55,-.51,0,.5,0,.72);bx('wdl',.51,.55,0,.5,0,.72);AT(0,.42,180,monitor,z=.76)
for x,d in((79.83,90),(57.13,90)): AT(x,4.2,d,gdsk,c=1);AT(x-1.0,4.2,-90,execch)
AT(48.87,3.4,-90,lambda:(bx('blk2',-.09,.09,0,.06,1.35,1.52),bx('screenb',-.06,.0,.06,.063,1.43,1.49),bx('coolr',-.012,.012,0,.012,1.52,2.58)));AT(49.4,2.35,0,visch)
# --- غرفة الموهبة
sroom(33.5,38.5,34.6,1.05,(35.9,),'pbl');swins((35.9,),lambda:blinds(2.95,1.62,.75));lights(33.5,38.5,RY0,RY1,FZ+RHt,2,2,18);AT(33.52,3.0,-90,sofa,1.9,'leat','ivor',c=1);AT(35.0,.36,0,sofa,1.5,'leat','ivor',c=1);AT(34.9,2.6,0,ctable,1.1,.6,.42,'wdl','wdl',c=1);AT(37.3,2.2,0,odesk,1.7,'wdl',c=1);AT(37.3,1.85,0,execch);AT(36.2,3.9,200,visch);AT(37.4,3.7,170,visch);AT(36.3,1.5,90,execch)
AT(36.80,4.15,0,ctable,.55,.5,.45,'glassC','chrome');AT(38.48,4.3,90,shelf,1.2,1.8,.34,5,'cwhi',.75,c=1);AT(38.48,2.3,90,lambda:pic('p_teal',0,.02,1.4,.5,.69));AT(37.3,5.5,0,plant,1.4,'cwhi',.16,.4,28,9,.42)
# --- جناحا القبول: ممر داخلي رمادي وفصلان على الواجهة
def suite(x0,x1,xm,dN,d1,d2,w1,w2,locked=None):
    room(x0,x1,4.75,RY1,FZ,2.7,'cgr','ptile','iceil',[('N',d,D1) for d in dN]+[('S',d1,D1),('S',d2,D1)]);[led(x0+(x1-x0)*(i+.5)/4,5.3,FZ+2.7,e=18) for i in range(4)];vent((x0+x1)/2,5.3,FZ+2.7)
    AT(d1+.85,4.77,0,lambda:pic('p_rule',0,.02,1.4,None,None,'blk2'));AT(d2-.85,4.77,0,lambda:pic('p_rule',0,.02,1.4,None,None,'blk2'));AT(dN[0]-1.1,5.88,180,lambda:pic('qr',0,.02,1.35,.2,.28,'steelp'));AT(dN[0]+1.0,5.88,180,lambda:bx('cwhi',-.16,.16,0,.02,1.95,2.10))
    for k,(a,b,d,wx) in enumerate(((x0,xm-.1,d1,w1),(xm+.1,x1,d2,w2))):
        room(a,b,RY0,4.60,FZ,RHt,CLS,'ptile','iceil',[('N',d,D1)],WN(wx));swins((wx,),lambda:blinds(2.95,1.62,.70));lights(a,b,RY0,4.6,FZ+RHt,2,2,18);door('x',d,4.675,'dk',1,-1,.15,0,'الفصل',FZ,'dkf')
        m=1 if k==0 else -1;ex=a+.02 if k==0 else b-.02;dg=-90 if k==0 else 90;ox=b-.02 if k==0 else a+.02;c=(a+b)/2
        AT(ex,3.1,dg,wboard,2.4,1.2,.95);AT(ex+.05*m,1.65,dg,tv,1.65,.95,1.0);AT(ox,2.9,-dg,gboard);AT(ox,1.35,-dg,wshelf,z=FZ+1.35);AT(ox,4.05,-dg,lambda:pic('p_sched',0,.02,1.35,.70,.50,'steelp'))
        kx=ex+1.30*m;AT(kx,1.9,dg,kidney,c=1)
        for a_ in(-1.15,-.40,.40,1.15): AT(kx+(.80*math.cos(a_))*m,1.9+.93*math.sin(a_),math.degrees(math.atan2(math.sin(a_),math.cos(a_)*m))+90,schair,'purc')
        AT(kx-.22*m,1.9,dg,schair,'purc')
        for i,(px,py) in enumerate(((3.02,.95),(3.02,2.1),(3.02,3.25),(4.10,2.1),(4.10,3.25))):
            x=ex+px*m
            if a+.4<x<b-.4: AT(x,py,90 if k==0 else -90,sdesk,'teal' if k==0 and i%2==0 else 'wtop');AT(x+.16*m,py,90 if k==0 else -90,schair,'purc' if (i+k)%4 else 'redc')
        nx=c if abs(c-d)>1.2 else (d+1.6*m if a+.6<d+1.6*m<b-.6 else d-1.6*m);AT(nx,4.58,180,lambda:pic('p_blue' if k else 'p_teal',0,.015,1.3,.5,.69,'steelp'))
suite(38.7,48.7,43.7,[47.0],42.6,45.0,41.2,46.4)
suite(57.3,68.95,63.1,[64.6,58.9],62.0,64.4,59.64,64.8)
# --- المشرف العام: السكرتير ثم باب زجاج ثم المكتب ثم الاجتماعات
GD_=4.75
sroom(80.0,84.4,81.0,1.05,(82.46,),'pbl',extra=[('E',GD_,D1)]);swins((82.46,),lambda:roller(2.95,1.62,.45));lights(80.0,84.4,RY0,RY1,FZ+RHt,2,2,18)
AT(83.0,1.35,0,odesk,1.8,'wdl',c=1);AT(83.0,1.0,0,execch,c=1);AT(80.02,2.0,-90,sofa,1.0,'leat','ivor',c=1);AT(80.02,3.1,-90,sofa,1.0,'leat','ivor',c=1);AT(80.3,4.05,0,ctable,.55,.5,.42,'wdd','wdd',c=1);AT(82.2,.35,0,cab,1.9,.75,.40,'wdl',3,c=0)
door('y',84.5,GD_,'fg',1,-1,.2,0,'مكتب المشرف العام',FZ,'dkf')
sroom(84.6,90.4,None,0,(86.66,),{'S':'iwall','N':'wdp','W':'wdp','E':'lgrn','*':'wdp'},extra=[('W',GD_,D1),('E',.95,D1)],sk='ivor',fm='ptile');lights(84.6,90.4,RY0,RY1,FZ+RHt,3,2,20);AT(85.6,RY0,0,blinds,.75,1.62,1,'blin2',z=1.32);AT(87.75,RY0,0,blinds,.75,1.62,1,'blin2',z=1.32);wreveal(86.66,yw=RY0)
AT(89.2,3.55,90,mdesk);col(88.45,89.25,2.55,4.6,FZ,FZ+.8);AT(89.55,3.55,90,execch)
def awcab(): bx('wdd',-1.6,1.6,0,.42,0,.06);bx('dgw',-1.58,1.58,0,.40,.06,.80);bx('wdd',-1.62,1.62,0,.44,.80,.85);[bx('lat',-1.58+.632*i-.004,-1.58+.632*i+.004,.40,.402,.08,.78) for i in range(1,5)];[tube('brass',[(-1.26+.632*i-.07,.41,.62),(-1.26+.632*i,.43,.60),(-1.26+.632*i+.07,.41,.62)],.008,5) for i in range(5)]
AT(90.38,3.55,90,awcab);col(90.03,90.4,2.2,4.9,FZ,FZ+.9)
for i,y in enumerate((2.5,2.95,3.35,3.85,4.25,4.65)): AT(90.36,y,90,(shield if i%2==0 else lambda:pic('p_cert',0,.10,0,.34,.25,'brass')),z=FZ+.85)
[AT(90.39,y,90,lambda:pic('p_cert',0,.02,1.70,.46,.33,'brass')) for y in(2.75,3.55,4.35)];AT(90.0,5.45,60,gflag)
AT(85.3,5.4,0,plant,1.75,'wdd',.20,.45,40,9,.5);AT(85.9,5.88,180,lambda:pic('tree',0,.02,1.45,.55,.65,'ivor'));[AT(x,5.88,180,sofa,1.05,'leat','ivor',c=1) for x in(86.7,87.75)]
AT(86.2,.36,0,sofa,1.7,'leat','ivor',c=1);AT(87.72,.36,0,sofa,1.4,'leat','ivor',c=1);AT(86.6,2.0,0,ctable,1.3,.7,.42,'wdl','wdl',c=1);AT(88.25,2.05,90,sofa,1.05,'leat','ivor',c=1)
AT(85.0,1.0,-45,lambda:(bx('blk2',-.35,.35,-.22,.22,0,.05),cy('chrome',(-.12,0,.05),(-.12,0,.85),.025,n=8),cy('chrome',(.12,0,.05),(.12,0,.85),.025,n=8),tv(1.2,.70,.95)),c=0);col(84.65,85.5,.5,1.4,FZ,FZ+1.6)
door('y',90.5,.95,'dk',1,1,.2,0,'غرفة الاجتماعات',FZ,'wdd')
sroom(90.6,96.6,None,0,(92.81,),'pbl',extra=[('W',.95,D1),('N',91.7,D2)],fm='ptile');swins((92.81,),lambda:blinds(2.95,1.62,.92));lights(90.6,96.6,RY0,RY1,FZ+RHt,3,2,18)
def mtabl():   # طاولة ماهوجني طويلة
    P=[(-.55,-1.9),(.55,-1.9),(.72,-1.0),(.76,0),(.72,1.0),(.55,1.9),(-.55,1.9),(-.72,1.0),(-.76,0),(-.72,-1.0)];n=len(P);q.poly('mahd',[(*p,.76) for p in P]);[q.poly('mahd',[(*P[i],.68),(*P[(i+1)%n],.68),(*P[(i+1)%n],.76),(*P[i],.76)]) for i in range(n)];[bx('mahd',-.34,.34,y-.08,y+.08,0,.68) for y in(-1.2,1.2)];bx('mahd',-.05,.05,-1.2,1.2,.1,.5);[bx('screenb',s*.36-.09,s*.36+.09,y-.06,y+.06,.761,.764) for s in(-1,1) for y in(-1.3,-.65,0,.65,1.3)]
AT(93.9,3.05,90,mtabl,c=1)
for x in(92.8,93.35,93.9,94.45,95.0): AT(x,2.15,0,execch);AT(x,3.95,180,execch)
AT(96.0,3.05,90,execch,'greench');AT(96.45,4.9,120,gflag);AT(91.0,5.3,0,plant,1.4,'cwhi',.16,.4,28,10,.42);AT(96.58,1.4,90,cab,1.1,.85,.42,'cwhi',2,c=1);AT(94.8,5.88,180,tv,1.7,.98,1.15)
# ================= غرف الشمال =================
NY0,NY1=10.4,15.28
# --- معمل الروبوت: آخر الممر غربا
room(5.8,12.8,6.2,NY1,FZ,2.85,{'*':'wpap','W':'iwall'},'ptile','iceil',[('E',EDY,D2)]);lights(5.8,12.8,6.2,NY1,FZ+2.85,3,4,22);vent(9.3,8.3,FZ+2.85)
for x,y in((8.0,12.6),(10.8,12.9)):
    AT(x,y,0,hext,c=1);[AT(x+math.cos(k*1.05+.5)*.88,y+math.sin(k*1.05+.5)*.88,0,stool,'btab' if k%2 else 'blk2') for k in range(6)];[AT(x+math.cos(k*2.1)*.28,y+math.sin(k*2.1)*.28,k*70,robot,['kred','btab','sn2'][k],1.1,z=FZ+.75) for k in range(3)];AT(x,y,20,lambda:bx('btab',-.15,.15,-.12,.12,0,.12),z=FZ+.75)
AT(7.5,15.25,180,curvesh,c=1);AT(9.8,15.26,180,curvesh,c=1);AT(12.78,14.2,90,shelf,1.5,1.9,.36,5,'cwhi',.85,c=1);AT(12.78,11.4,90,shelf,1.7,1.9,.36,5,'cwhi',.85,c=1)
fpic('field',8.2,9.0,FZ+.006,2.3,1.35,0);[bx('blk2',a,b_,c_,d_,FZ,FZ+.07) for a,b_,c_,d_ in((7.0,9.4,8.28,8.32),(7.0,9.4,9.68,9.72),(7.0,7.04,8.32,9.68),(9.36,9.4,8.32,9.68))];[AT(x,y,d,robot,c,1.4,z=FZ) for x,y,d,c in((7.6,8.8,30,'kred'),(8.5,9.2,-60,'sn2'),(8.9,8.7,100,'btab'))]
AT(6.75,7.25,-90,odesk,1.4,'wtop',c=1);AT(6.42,7.25,-90,execch);AT(5.82,10.6,-90,tv,1.75,1.0,1.15);AT(6.15,8.55,0,plant,1.5,'cwhi',.16,.4,30,12,.38);AT(12.2,9.6,0,plant,1.5,'cwhi',.16,.4,30,13,.38);AT(9.4,6.22,0,wboard,2.6,1.2);AT(5.82,13.6,-90,lambda:pic('p_yel',0,.015,1.2,None,None,'steelp'));AT(11.6,6.6,10,visch,'leat')
# --- قاعة التدريب: آخر الممر شرقا
room(93.2,100.2,6.2,NY1,FZ,2.85,'iwall','ptile','iceil',[('W',EDY,D2)]);lights(93.2,100.2,6.2,NY1,FZ+2.85,3,4,22);vent(96.7,8.3,FZ+2.85);vent(96.7,13.0,FZ+2.85)
def ttable(f=1):
    bx('blk2',-1.15,1.15,-.60,.60,.70,.74);bx('cardb' if f else 'wtop',-1.10,1.10,-.55,.55,.74,.752);[bx('blk2',a,b_,c_,d_,.74,.82) for a,b_,c_,d_ in((-1.15,1.15,-.60,-.56),(-1.15,1.15,.56,.60),(-1.15,-1.11,-.56,.56),(1.11,1.15,-.56,.56))];[tube('wdl',[(x,s*.42,.70),(x+(.12 if x>0 else -.12),s*.50,0)],.030,6) for x in(-.78,.78) for s in(-1,1)];[bx('wdl',x-.03,x+.03,-.44,.44,.34,.39) for x in(-.82,.82)]
def bchair(): bx('kred',-.22,.22,-.20,.24,.42,.50);[tube('brass',[(s*.20,-.20,.0),(s*.20,-.22,.92)],.013,6) or tube('brass',[(s*.20,.20,.0),(s*.20,.20,.42)],.013,6) for s in(-1,1)];bx('kred',-.21,.21,-.25,-.20,.56,.94)
for i,(x,y) in enumerate(((95.4,9.9),(98.2,9.9),(95.4,12.9),(98.2,12.9))):
    AT(x,y,0,ttable,i!=1,c=1);[AT(x+dx,y+s*.78,0 if s<0 else 180,bchair) for dx in(-.5,.5) for s in(-1,1)]
    if i%2: AT(x,y,0,lambda:([bx('btab',a,a+.34,-.3,.0,.752,.86) for a in(-.8,-.2,.4)],fpic('field',0,.25,.754,1.3,.4,0)))
AT(96.7,15.26,180,tv,1.75,1.0,1.15);AT(100.18,9.5,90,wboard,2.6,1.2);AT(99.7,6.7,0,plant,1.6,'cwhi',.17,.42,30,15,.45)
# --- التربية الخاصة والموجه الطلابي (مرتب)
room(21.0,28.8,NY0,NY1,FZ,2.85,'pbl','ptile','iceil',[('S',22.6,D1)]);lights(21.0,28.8,NY0,NY1,FZ+2.85,3,2,22)
AT(27.6,14.0,90,odesk,1.7,'wtop',c=1);AT(27.95,14.0,90,execch);AT(26.4,13.6,-90,visch,'leat');AT(26.4,14.4,-90,visch,'leat');AT(24.6,14.75,180,fdesk,c=1);AT(24.6,15.0,180,execch);AT(24.6,13.55,0,visch,'leat')
AT(28.78,11.9,90,shelf,1.5,1.9,.36,5,'cwhi',.95,c=1);AT(26.6,15.26,180,shelf,1.3,1.9,.36,5,'cwhi',.95,c=1)
def achair(): bx('cblk',-.40,.40,.08,.78,.12,.44);bx('cblk',-.40,.40,.0,.20,.44,1.02);[bx('cblk',s*.36-.07,s*.36+.07,.08,.78,.44,.62) for s in(-1,1)];[bx('blk2',x-.03,x+.03,y-.03,y+.03,0,.12) for x in(-.34,.34) for y in(.14,.70)]
AT(21.02,12.6,-90,achair,c=1);AT(21.02,14.2,-90,achair,c=1);AT(21.7,13.4,0,lambda:(bx('screenb',-.3,.3,-.45,.45,.40,.42),[cy('chrome',(x,y,0),(x,y,.40),.02,n=8) for x in(-.25,.25) for y in(-.38,.38)]),c=1);AT(25.6,NY0+.01,0,cab,2.2,1.0,.45,'kred',4,c=1);AT(24.9,NY0+.12,0,cab,.8,.4,.35,'cwhi',2,z=FZ+1.0);AT(28.3,10.8,0,plant,1.5,'cwhi',.16,.4,28,16,.4);AT(23.0,15.26,180,lambda:pic('p_val',0,.02,1.2,None,None,'steelp'))
# --- العيادة
room(40.6,48.9,NY0,NY1,FZ,2.85,'iwall','ptile','iceil',[('S',46.4,D1)]);lights(40.6,48.9,NY0,NY1,FZ+2.85,3,2,22);AT(42.0,15.26,180,bed,c=1);AT(40.62,12.9,-90,bed,c=1);AT(43.4,15.0,180,trol3,c=1);AT(44.3,12.7,90,screen3,3,.78,c=0);col(44.0,44.5,12.7,14.6,FZ,FZ+1.8);AT(47.4,14.3,180,fdesk,c=1);AT(47.4,14.65,180,execch,c=1);AT(47.0,13.1,0,visch);AT(47.9,13.1,-10,visch);AT(45.6,15.26,180,gcab,c=1);AT(46.4,15.26,180,cab,.9,1.85,.40,'cwhi',2,c=1);AT(42.9,15.1,180,oxyc);AT(48.88,12.4,90,lambda:pic('p_hlth',0,.015,1.15,None,None,'sgreen'));AT(43.0,NY0,0,lambda:pic('p_teal',0,.015,1.15,None,None,'steelp'));AT(42.0,NY0,0,basins,1.1,1,c=1);AT(44.6,NY0,0,lambda:pic('p_rule',0,.015,1.4,None,None,'sgreen'));AT(48.5,10.8,0,plant,1.3,'cwhi',.15,.38,26,13,.34);AT(45.1,10.9,0,lambda:(bx('cwhi',-.2,.2,-.25,.25,0,.06),bx('cwhi',-.04,.04,-.2,-.12,.06,1.35),bx('cwhi',-.16,.16,-.2,-.1,1.35,1.45)),c=1)
# ================= أثاث الممر =================
def wallpost(x,side,L,z=1.32,fr='steelp',p=.70):
    y=CY1 if side=='N' else CY0;d=180 if side=='N' else 0;n=len(L);[AT(x+(i-(n-1)/2)*p,y,d,lambda:pic(k,0,.03,z,None,None,fr)) for i,k in enumerate(L)]
def poufs(x,side,n,p=1.16):
    y=CY1-.04 if side=='N' else CY0+.04;d=180 if side=='N' else 0;[AT(x+(i-(n-1)/2)*p,y,d,pouf) for i in range(n)];col(x-n*p/2,x+n*p/2,*( (y-.62,y) if side=='N' else (y,y+.62)),FZ,FZ+.43)
def pl(x,side,h=1.5,sd=1,pot='cwhi',**k): AT(x,CY1-.36 if side=='N' else CY0+.36,0,plant,h,pot,sd=sd,c=0,**k);y=CY1-.36 if side=='N' else CY0+.36;col(x-.18,x+.18,y-.18,y+.18,FZ,FZ+1)
def openp(): pic('plaque',0,.03,1.40,1.5,.75,'brass');cy('brass',(-1.35,.09,2.52),(1.35,.09,2.52),.018,n=8);curtain(.62,2.50,-1.30);AT(0,0,0,lambda:None)

def bn(x,side,n,p=.93): poufs(x,side,n,p)
# ---- غرب الثانوي (شمال)
AT(21.35 if 0 else 21.25,CY1,180,hosecab);bn(24.0,'N',1);pl(24.72,'N',1.6,21);bn(25.93,'N',2);wallpost(26.4,'N',['p_bag','p_yel','p_vio'],1.34,p=.56);AT(26.4,CY1,180,lambda:pic('p_tag',0,.03,2.26,.62,.20,'steelp'))
AT(27.0,8.9,180,recdesk,3.2);col(25.7,28.3,7.95,8.75,FZ,FZ+1.15);AT(27.3,9.42,180,execch)
bn(31.7,'N',1);pl(32.5,'N',1.7,22);bn(33.3,'N',1);wallpost(32.9,'N',['p_blue','p_yel'],1.34,p=.56)
def cstand():   # ستاند مقوس
    u0,v0,u1,v1,W_,H_=UVA['c_ban'];n=14;Rr=2.6
    for i in range(n):
        a0,a1=[math.radians(-30+60*(i+k)/n) for k in(0,1)];p=lambda a,o:(math.sin(a)*(Rr-o),Rr-math.cos(a)*(Rr-o)+.05);A,B_=p(a0,0),p(a1,0);t0,t1=1-i/n,1-(i+1)/n
        q.tex('atl',[(*B_,.05),(*A,.05),(*A,2.1),(*B_,2.1)],[(u0+(u1-u0)*t1,1-v1),(u0+(u1-u0)*t0,1-v1),(u0+(u1-u0)*t0,1-v0),(u0+(u1-u0)*t1,1-v0)]);q.poly('coolr2',[(*A,.05),(*B_,.05),(*B_,2.1),(*A,2.1)] if 0 else [(*A,2.1),(*A,.05),(*B_,.05),(*B_,2.1)][::-1] if 0 else [(*p(a0,-.03),.05),(*p(a1,-.03),.05),(*p(a1,-.03),2.1),(*p(a0,-.03),2.1)])
AT(35.6,CY1-.05,180,cstand);col(34.6,36.6,9.55,10.1,FZ,FZ+2.1)
AT(34.35,9.75,180,lambda:cy('orangej',(0,0,0),(0,0,1.9),.16,n=20));col(34.2,34.5,9.6,9.9,FZ,FZ+1.9)
w_.box('wmarw',37.15,37.75,CY1-.34,CY1+.02,FZ,FZ+1.06);w_.box('gmar',37.13,37.77,CY1-.36,CY1+.02,FZ+1.06,FZ+1.2);w_.box('iwall',37.15,37.75,CY1-.34,CY1+.02,FZ+1.2,FZ+CB);w_.box('gmar',37.13,37.77,CY1-.36,CY1+.02,FZ,FZ+.13);col(37.1,37.8,CY1-.38,CY1,FZ,FZ+CB);AT(37.45,CY1-.34,180,extg)
bn(40.7,'N',5);wallpost(40.2,'N',['p_green','p_back','p_blue'],1.34,p=.58);AT(42.4,CY1,180,lambda:pic('p_val',0,.03,1.25,.8,1.05,'steelp'));AT(40.2,CY1,180,lambda:pic('p_tag',0,.03,2.26,.62,.20,'steelp'))
AT(44.9,CY1-.40,180,rollup,'u_clin')
def strip_(): bx('steelp',-.05,.05,0,.03,0,2.80)
AT(47.35,CY1,180,strip_);AT(48.45,CY1,180,tv,1.75,1.0,1.30);AT(48.45,CY1-.62,0,ropes,2,1.05);col(47.5,49.4,9.53,9.62,FZ,FZ+.95);pl(49.5,'N',1.35,24);AT(50.0,CY1,180,hosecab);AT(51.0,CY1,180,lambda:pic('p_vis',0,.03,1.30,None,None,'steelp'))
# ---- جنوب
bn(16.75,'S',2);pl(18.2,'S',1.9,25,'blk2');pl(20.75,'S',2.0,23);bn(22.3,'S',2);AT(23.9,CY0,0,lambda:pic('f_S0',0,.02,1.95));AT(15.75,CY0+.02,0,lambda:None)
bn(37.9,'S',4);pl(40.2,'S',1.5,26);bn(43.4,'S',3);wallpost(43.4,'S',['p_teal','p_vio'],1.34,p=.58)
# ---- المتوسط: لوحة الافتتاح بالستائر وطاولات بمفرش أحمر
AT(53,CY1,180,openp,z=FZ);AT(53,CY1,180,lambda:curtain(-.62,2.50,1.30),z=FZ)
def rdesk(): bx('kred',-.60,.60,0,.55,.02,.76);bx('kred',-.62,.62,-.02,.57,.74,.77)
AT(52.3,9.25,180,rdesk,c=1);AT(53.9,9.25,180,rdesk,c=1);AT(52.3,9.70,180,visch,'leat');AT(53.9,9.70,180,visch,'leat')
AT(56.45,CY1,180,lambda:pic('mural',0,.035,1.42,4.2,1.0));pl(58.12,'N',1.75,29);AT(58.95,CY1-.42,180,rollup,'u_teach');pl(60.75,'N',1.2,28,'pott')
AT(68.3,CY1-.04,180,seat3,c=1);AT(69.9,CY1-.04,180,seat3,c=1);AT(68.7,CY1,180,lambda:pic('tree',0,.03,1.40,None,None,'steelp'));AT(69.5,CY1,180,lambda:pic('tree',0,.03,1.40,None,None,'steelp'))
for x in(66.4,67.95,69.5): AT(x,CY0+.04,0,seat3,c=1)
AT(65.6,CY0,0,strip_)
for i,(x,y,d) in enumerate([(53.4,5.9,0),(53.2,6.7,0),(55.6,6.95,-60),(56.8,7.05,-90),(58.0,7.1,-88),(59.2,7.05,-92),(60.4,7.15,-90),(61.6,7.6,-60),(62.6,8.6,-30),(63.1,9.4,0)]): fpic('s%d'%(i%4+1),x,y,FZ+.009,.40,.35,d)
# ---- الابتدائي
AT(74.35,8.75,180,gdesk);col(73.55,75.15,7.95,8.8,FZ,FZ+.82);AT(74.35,9.35,180,visch);AT(74.75,CY1,180,lambda:(bx('ivor',-.36,.36,0,.44,0,.92),bx('wdl',-.38,.38,0,.46,.92,.95)),c=1);AT(75.05,CY1,180,lambda:pic('p_roof',0,.032,1.02,.92,.20))
AT(78.0,CY1,180,lambda:pic('p_dir',0,.03,1.30,1.9,.95));AT(81.4,CY1,180,hosecab);AT(82.7,CY1-.40,180,rollup,'u_vio');AT(84.1,CY1-.40,180,rollup,'u_blue')
pl(80.0,'S',1.0,33,'cwhi');AT(79.75 if 0 else 77.75,CY0-.4,0,lambda:cy('coolr2',(0,0,0),(0,0,.62),.15,.17,n=18));pl(82.45,'S',1.75,34,'cwhi');AT(84.0,CY0+.04,0,seat3,c=1);pl(85.5,'S',.75,35,'pott');AT(91.7,CY0+.10,0,seat3,c=1)
# بنر الترحيب واقف قدام باب قاعة التدريب
AT(92.0,8.05,90,lambda:(pic('welcome',0,0,.10,2.75,1.78),q.poly('cwhi',[(-1.375,-.004,.10),(1.375,-.004,.10),(1.375,-.004,1.88),(-1.375,-.004,1.88)]),[bx('blk2',s*1.1-.03,s*1.1+.03,-.30,.30,0,.04) for s in(-1,1)],[bx('blk2',s*1.1-.015,s*1.1+.015,-.03,-.01,.03,1.85) for s in(-1,1)]));col(91.93,92.07,6.98,9.12,FZ,FZ+1.9);AT(92.35,CY1 if 0 else 9.0,90,lambda:None)
exec(compile(open(D7+'/in7c.py',encoding='utf8').read(),'in7c','exec'))

# v10: الحمامين والعيادة وقاعة التدريب وقطع الممر. بالمتر: x شرق (وحدة×1.25)، y شمال، z من الأرض. ينفذ داخل office.py عشان نستعمل نفس الدوال
ATL=dict(ATL)
for _k,_v in json.load(open(H_+'/atx.json')).items(): ATL['x_'+_k]=_v
q=Q();q.GR={'wlm':'v','wyl':'v','pne':'v'};LEAF={};LAMP=[]
M.update({'mrw':(None,'mrw',None,2.4,.16,0,0),'mrp':(None,'mrp',None,2.4,.16,0,0),'mrb':(None,'mrb',None,1.2,.16,0,0),'mfl':(None,'mrf',None,1.2,.14,0,0),'grb':(None,'grb',None,.5,.07,0,0),'pfl':(None,'plf',None,1.2,.20,0,0),'ce2':(None,'ce2',None,.6,.75,0,0),
'wlm':(None,'wlm',None,(.55,1.1),.42,0,0),'wyl':(None,'wyl',None,(.6,.45),.45,0,0),'mdf':(None,'mdf',None,.6,.6,0,0),'pne':(None,'pne',None,(.30,.9),.6,0,0),'fab':(None,'fab','fab_n',.16,.9,0,.6),'atx':(None,'atx',None,1,.5,0,0),'axg':(None,'atx',None,1,.10,0,0),'bnr':(None,'bnr',None,1,.5,0,0),
'prf':((.016,.016,.018),'hol',None,.092,.45,0,0),'prs':((.62,.63,.64),'hol',None,.052,.28,.75,0),'cer':((.82,.83,.82),None,None,1,.07,0,0),'alw':((.74,.77,.80),None,None,1,.32,0,0),'slt':((.79,.795,.765),None,None,1,.42,0,0),'mir':((.86,.88,.88),None,None,1,.02,1,0),'lns':((.80,.80,.76),None,None,1,.4,0,0),
'pnk':((.85,.05,.42),None,None,1,.12,0,0),'bge':((.52,.46,.37),None,None,1,.45,0,0),'lnr':((.010,.010,.011),None,None,1,.35,0,0),'wtp':((.78,.79,.79),None,None,1,.30,0,0),'stw':((.72,.74,.72),None,None,1,.28,0,0),'tea':((.010,.125,.175),None,None,1,.28,.25,0),'cre':((.72,.66,.46),None,None,1,.38,0,0),'brn':((.24,.090,.040),None,None,1,.4,0,0),'bgf':((.40,.35,.26),None,None,1,.4,0,0),'sht':((.80,.81,.80),None,None,1,.85,0,0),'cur':((.74,.76,.73),None,None,1,.9,0,0),'wal2':((.77,.79,.79),None,None,1,.8,0,0),
'pskt':((.40,.385,.355),None,None,1,.35,0,0),'nvy':((.02,.045,.115),None,None,1,.6,0,0),'azr':((.010,.115,.30),None,None,1,.7,0,0),'rub':((.10,.10,.105),None,None,1,.7,0,0),'mnt3':((.30,.38,.34),None,None,1,.4,0,0),'fgr':((.008,.135,.085),None,None,1,.45,0,0),'o2w':((.62,.70,.70),None,None,1,.35,0,0),'acr':((.60,.78,.85),None,None,1,.06,0,0),'acb':((.03,.42,.60),None,None,1,.08,0,0),'grd':((.30,.31,.315),None,None,1,.45,0,0),'grf':((.24,.25,.255),None,None,1,.42,0,0),'gmr':((.010,.032,.024),None,None,1,.10,0,0),'ssl':((.52,.53,.53),None,None,1,.30,.85,0),'rdp':((.45,.012,.016),None,None,1,.30,0,0),'lth':((.155,.040,.017),None,'lea_n',.12,.42,0,.35),'brz':((.36,.29,.15),None,None,1,.35,.7,0),'bxb':((.012,.055,.42),None,None,1,.4,0,0),'bxw':((.68,.70,.72),None,None,1,.4,0,0),'lgy':((.36,.38,.40),None,None,1,.5,0,0),'rdm':((.36,.015,.03),None,None,1,.7,0,0),'alu':((.55,.56,.57),None,None,1,.35,.8,0),'wpp':((.72,.73,.735),None,None,1,.35,0,0),'dgr':((.055,.06,.065),None,None,1,.5,0,0),'purp':((.13,.02,.16),None,None,1,.4,0,0)})
im_=lambda n:'x_'+n
def xf(n,x0,x1,z0,z1,y=0,mat='atx'): imgf('x_'+n,x0,x1,z0,z1,y,mat)
def xt(n,x0,x1,y0,y1,z,mat='atx',r=0): imgt('x_'+n,x0,x1,y0,y1,z,mat,r)
S0,NY=.375,7.375;CS,CN=7.625,12.75
# ---------- قشرة
def mw(mat,L,h,holes=(),uo=0.,z0=0,zo=0.):   # جدار بلاط يواجه +y على x من 0 إلى L، والبلاط متصل
    xs=sorted({0.,L,*[min(max(v,0.),L) for b in holes for v in b[:2]]});xs=[x for i,x in enumerate(xs) if i==0 or x-xs[i-1]>1e-4];zs=sorted({z0,h,*[v for b in holes for v in b[2:] if z0<=v<=h]})
    def pc(a,b,c,d):
        if b-a>1e-3 and d-c>1e-3: q.quad(mat,(b,0,c),(a,0,c),(a,0,d),(b,0,d),uv=(uo+b,c+zo,uo+a,d+zo))
    for a,b in zip(xs,xs[1:]):
        run=None
        for c,d in zip(zs,zs[1:]):
            if any(k[0]-1e-5<=(a+b)/2<=k[1]+1e-5 and k[2]-1e-5<=(c+d)/2<=k[3]+1e-5 for k in holes):
                if run: pc(a,b,*run);run=None
            else: run=(run[0],d) if run else (c,d)
        if run: pc(a,b,*run)
def flo(mat,x0,x1,y0,y1,z=0): q.quad(mat,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),uv=(x0,y0,x1,y1))
def sprk(x,y,z): q.cyl('chr',x,y,z-.012,z,.034,16);q.cyl('chr',x,y,z-.045,z-.012,.009,8);q.cyl('chr',x,y,z-.060,z-.055,.017,10);[q.tube('chr',[(x+s*.008,y,z-.03),(x+s*.013,y,z-.045),(x+s*.004,y,z-.056)],.002,5) for s in(-1,1)]
def smok(x,y,z): q.lathe('wpl',[(0,z-.052),(.022,z-.052),(.026,z-.034),(.044,z-.030),(.050,z-.018),(.050,z-.004),(.056,z)],24,c=(x,y));[q.box('dfd',x+math.cos(t)*.036-.004,x+math.cos(t)*.036+.004,y+math.sin(t)*.036-.004,y+math.sin(t)*.036+.004,z-.0325,z-.030) for t in np.linspace(0,6.28,8,endpoint=False)]
def dome(x,y,z): q.lathe('wpl',[(.03,z-.045),(.052,z-.036),(.058,z)],20,c=(x,y));q.lathe('bkp',[(0,z-.078),(.020,z-.072),(.032,z-.045)],16,c=(x,y))
def cei2(x0,x1,y0,y1,h,ox,oy,leds=(),dif=(),spr=(),smk=(),dm=(),off=()):   # بلاطات 60 من الجدار للجدار؛ leds/dif بأرقام الخلايا من (ox,oy)
    global HT;HT=h
    with q.d(.6): q.quad('ce2',(x0,y1,h),(x1,y1,h),(x1,y0,h),(x0,y0,h),uv=(x0-ox,y1-oy,x1-ox,y0-oy))
    b=.022
    for a in((x0,x1,y0,y0+b),(x0,x1,y1-b,y1),(x0,x0+b,y0+b,y1-b),(x1-b,x1,y0+b,y1-b)): q.box('gyp',*a,h-.010,h,skip='t')
    for k,L in((1,leds),(0,off)):
        for i,j in L: X,Y=ox+i*.6,oy+j*.6;q.box('wpl',X+.004,X+.596,Y+.004,Y+.596,h-.010,h,skip='t');q.quad('led' if k else 'lns',(X+.02,Y+.58,h-.0105),(X+.58,Y+.58,h-.0105),(X+.58,Y+.02,h-.0105),(X+.02,Y+.02,h-.0105));k and LAMP.append(('A',X+.3,Y+.3,h-.014,.56,30,(1,.985,.955)))
    for i,j in dif: vent(ox+i*.6+.3,oy+j*.6+.3)
    for p in spr: sprk(*p,h)
    for p in smk: smok(*p,h)
    for p in dm: dome(*p,h)
def spot(x,y,h,e=16): q.lathe('wpl',[(.040,h-.004),(.050,h-.008),(.062,h-.006),(.066,h)],24,c=(x,y),crease=None);q.lathe('led',[(0,h-.0045),(.042,h-.0045)],20,c=(x,y));LAMP.append(('P',x,y,h-.03,.05,e,(1,.975,.94)))
def rvent(x,y,h): q.lathe('wpl',[(.060,h-.002),(.066,h-.014),(.090,h-.016),(.100,h-.006),(.102,h)],28,c=(x,y),crease=None);q.lathe('wpl',[(0,h-.026),(.050,h-.024),(.058,h-.016),(.056,h-.006)],24,c=(x,y),crease=None);q.lathe('dfd',[(.054,h-.0035),(.066,h-.0035)],24,c=(x,y))
# ---------- إطار باب داخل سماكة الجدار: الوجه الأول y=0 (يواجه +y) والثاني y=-dep
def dfr(W,H,dep,mat='dkf',ov=.035,hw=.085,stop=.10,t=.018):   # W,H مقاس فتحة الجدار
    a=W/2-.05;h=H-.07
    for y,s in((0,1),(-dep,-1)):
        y0,y1=sorted((y-.002*s,y+t*s))
        for u in((-W/2-ov,-a,0,H+ov-.001),(a,W/2+ov,0,H+ov-.001),(-a,a,h,H+ov-.001)): q.rb(mat,u[0],u[1],y0,y1,u[2],u[3],.004)
    for s in(-1,1): x0,x1=sorted((s*a,s*W/2));q.box(mat,x0,x1,-dep-.012,.012,0,h+.004,skip='tbfk'+('l' if s<0 else 'r'))
    q.quad(mat,(-a-.003,.012,h),(a+.003,.012,h),(a+.003,-dep-.012,h),(-a-.003,-dep-.012,h));y=-dep+stop if stop>0 else -dep-stop
    return a,h
def stopb(a,h,y0,y1,mat='dkf'):   # حافة توقف الدرفة
    for u in((-a,-a+.014,0,h),(a-.014,a,0,h),(-a+.014,a-.014,h-.014,h)): q.box(mat,u[0],u[1],y0,y1,u[2],u[3],skip='b' if u[2] else '')
def plate(n,w=.50,h=.097):   # لوحة أكريليك بمسمارين، تواجه +y
    q.rb('wtp',-w/2,w/2,.012,.022,-h/2,h/2,.003);xf(n,-w/2+.004,w/2-.004,-h/2+.004,h/2-.004,.0224,'axg')
    for s in(-1,1): q.rot;[q.tube('ssl',[(s*(w/2-.022),0,0),(s*(w/2-.022),.028,0)],[.010,.0095],12)]
def sheet(n,w,h,mat='axg',t=.004): q.rb('acr',-w/2-.006,w/2+.006,0,t,-h/2-.006,h/2+.006,.001);xf(n,-w/2,w/2,-h/2,h/2,t+.0005,mat)
def swt(): q.rb('wtp',-.043,.043,0,.010,-.043,.043,.005);q.rb('wtp',-.028,.028,.010,.014,-.028,.028,.003)
def tstat(): q.rb('wtp',-.043,.043,0,.020,-.055,.055,.006);q.box('dfd',-.030,.030,.020,.0205,.012,.042,skip='k')
def skr(L,holes=()): skirt('pskt',L,holes,h=.10,t=.012)
# ---------- الدرف: من المفصل x=0 إلى w
def knob(x,z,s): y=s*.0225;q.tube('ssl',[(x,y,z),(x,y+s*.007,z)],.027,18);q.tube('chr',[(x,y,z),(x,y+s*.040,z)],.011,12);q.tube('chr',[(x,y+s*.030,z),(x,y+s*.036,z),(x,y+s*.048,z),(x,y+s*.058,z),(x,y+s*.063,z)],[.014,.027,.031,.026,.010],18);q.tube('ssl',[(x,y,z-.075),(x,y+s*.009,z-.075)],.021,16);q.box('dfd',x-.003,x+.003,*sorted((y+s*.009,y+s*.0095)),z-.083,z-.067)
def hinges(h,sd=1): [q.cyl('ssl',-.004,sd*.026,z-.05,z+.05,.008,10) or q.box('ssl',0,.03,*sorted((sd*.0225,sd*.0245)),z-.05,z+.05) for z in(.22,.95,1.62,h-.20)]
def dleaf(w=.985,h=2.065,win=0,kn=1,kick=0,sd=1,ast=0):   # درفة فحمي سماكة 45 ملم
    t=.0225
    if win:   # شباك بيضاوي مستطيل
        a,b,z0,z1=w/2-.115,w/2+.115,1.17,1.72;O=rpoly([(a,z0,.075),(b,z0,.075),(b,z1,.075),(a,z1,.075)],7);n=len(O);c=A(((a+b)/2,(z0+z1)/2));Rr=[]
        for p in O:
            d=p-c;k=min(((w-c[0]) if d[0]>0 else c[0])/max(abs(d[0]),1e-6),((h-c[1]) if d[1]>0 else c[1]-.008)/max(abs(d[1]),1e-6));Rr.append(c+d*k)
        for x_,z_ in((0,.008),(w,.008),(w,h),(0,h)):   # نلصق أقرب نقطة بالركن
            i=min(range(n),key=lambda i:abs(math.atan2(*(Rr[i]-c)[::-1])-math.atan2(z_-c[1],x_-c[0])));Rr[i]=A((x_,z_))
        for y,f in((t,False),(-t,True)): G=[[(*(v[0],y),v[1]) for v in(O[i%n],Rr[i%n])] for i in range(n+1)];q.grid('dkf',G,flip=f,crease=None)
        q.grid('dkf',[[(O[i%n][0],-t,O[i%n][1]),(O[i%n][0],t,O[i%n][1])] for i in range(n+1)],crease=None,flip=True)
        for y in(t+.002,-t-.002): q.tube('blk',[(p[0],y,p[1]) for p in O],.005,6,closed=True)
        q.quad('gls',(b,0,z0),(a,0,z0),(a,0,z1),(b,0,z1));q.quad('gls',(a,-.001,z0),(b,-.001,z0),(b,-.001,z1),(a,-.001,z1))
        q.box('dkf',0,w,-t,t,.008,h,skip='fk')
    else: q.box('dkf',0,w,-t,t,.008,h)
    if ast: q.box('dkf',w-.012,w+.018,-t-.010 if sd>0 else t,-t if sd>0 else t+.010,.01,h-.004)
    if kick:
        for s in(-1,1): q.rb('ssl',.02,w-.02,*sorted((s*t,s*(t+.0015))),.03,.21,.0005)
    if kn: [knob(w-.075,1.0,s) for s in(-1,1)];q.box('ssl',w,w+.0008,-.012,.012,.86,1.08,skip='l')
    hinges(h,sd)
def stleaf(w=.68,h=2.03):   # باب الحمام: ألمنيوم أبيض وشرائح
    t=.022;b=.085
    for u in((0,b,.01,h),(w-b,w,.01,h),(b,w-b,.01,.01+b*1.1),(b,w-b,h-b,h)): q.rb('alw',u[0],u[1],-t,t,u[2],u[3],.004)
    z0,z1=.01+b*1.1,h-b;n=int((z1-z0)/.072);p=(z1-z0)/n
    q.box('gry',b,w-b,-.0125,.0125,z0,z1,skip='lrtb')
    for i in range(n): q.rb('slt',b,w-b,-.015,.015,z0+i*p+.0015,z0+(i+1)*p-.0015,.002,skip='lr')
    for s in(-1,1):
        x=w-b/2;o=[];q.rb('wpl',x-.019,x+.019,*sorted((s*t,s*(t+.009))),.90,1.14,.008,2);q.tube('wpl',rnd([(x,s*t,1.06),(x,s*(t+.045),1.06),(x-.125,s*(t+.045),1.055)],.02),.0095,10);q.tube('ssl',[(x,s*(t+.008),.955),(x,s*(t+.013),.955)],.008,10)
    q.box('ssl',w,w+.0008,-.010,.010,.84,1.12,skip='l');[q.cyl('alw',-.004,t+.003,z-.045,z+.045,.008,10) for z in(.25,1.05,h-.25)]
# ================= دورات المياه =================
WH=2.70
def egg(w,l,y0,z,n=28,p=2.6): # محيط بيضاوي: ظهره عند y0
    o=[]
    for t in np.linspace(0,2*math.pi,n,endpoint=False):
        c,s=math.cos(t),math.sin(t);e=2/p if s<0 else 1.;o.append((w*math.copysign(abs(c)**(2/2.3 if s<0 else 1),c),y0+l/2+l/2*math.copysign(abs(s)**e,s),z))
    return o
def toilet():   # معلق بالجدار y=0 ويتجه +y
    q.loft('cer',[egg(.050,.16,0,.075),egg(.105,.28,0,.095),egg(.140,.36,0,.15),egg(.165,.44,0,.23),egg(.180,.505,0,.32),egg(.184,.53,0,.385),egg(.182,.528,0,.402)],caps=False,crease=None)
    q.poly('cer',egg(.050,.16,0,.075)[::-1]);O=egg(.182,.528,0,.402);I=egg(.118,.31,.155,.402);q.grid('cer',[[O[i%28],I[i%28]] for i in range(29)],crease=None,flip=False)
    R=[egg(.118,.31,.155,.402),egg(.112,.295,.165,.36),egg(.095,.25,.18,.28),egg(.055,.14,.19,.205)];q.loft('cer',R,caps=False,crease=None);q.poly('bge',egg(.060,.15,.185,.215));
    a=[egg(.186,.455,.085,.404),egg(.190,.460,.083,.414),egg(.184,.450,.088,.424),egg(.126,.325,.15,.424),egg(.118,.31,.155,.416),egg(.118,.31,.155,.402)];q.loft('wtp',a,caps=False,crease=None)
    for s in(-1,1): q.tube('wtp',[(s*.085-.028,.075,.428),(s*.085+.028,.075,.428)],.012,10)
    with q.rot('x',9,(0,.07,.43)):   # الغطا مرفوع
        S_=[(x,.0,.435+(y-.0)) for x,y,_ in egg(.183,.445,0,0,p=5)];f=[(x,.052,z) for x,_,z in S_];b=[(x*.985,.068,z) for x,_,z in S_];q.loft('wtp',[f,b],caps=False,crease=None);q.poly('wtp',b[::-1] if 1 else b);q.poly('wtp',f)
    q.col(-.2,.2,-.2,.56,0,.9)
def flushp():   # لوح الطرد
    q.rb('chr',-.122,.122,0,.009,-.082,.082,.004,2);q.lathe
    for s in(-1,1):
        with q.at(s*.018,.009):
            with q.rot('x',-90): q.lathe('chr',[(.052,.0),(.040,.0055),(0,.006)],24,sx=.62,sy=.62) if s>0 else q.lathe('ssl',[(.066,.0),(.058,.0035),(0,.004)],24,sx=.8,sy=.62)
def shat():   # شطاف يواجه +y عند الأصل (المعلاق)، والمحبس عند (dx, 0, z)
    q.tube('chr',[(0,0,0),(0,.035,0)],.011,10);q.rb('chr',-.016,.016,.026,.060,-.022,.022,.006,2)
    q.tube('chr',[(0,.046,-.06),(0,.046,.05),(0,.052,.085),(0,.075,.108),(0,.088,.108)],[.009,.011,.012,.014,.017],12);q.rb('chr',-.007,.007,.060,.072,.02,.075,.003)
def cabin(k,a,b,xf0,x1,mat,back):   # حمام داخلي: y من a إلى b، x من xf0 إلى x1
    L=b-a;D=x1-xf0;yc=(a+b)/2;w=.40;uo=[0,.9,1.5,2.1][k%4]
    with q.at(x1,b,180): mw(mat,D,WH,uo=uo)
    with q.at(xf0,a,0): mw(mat,D,WH,uo=uo+.6)
    with q.at(xf0,b,-90): mw(mat,L,WH,[(L/2-w,L/2+w,0,2.10)],uo=uo+1.2)
    hb=1.08;t=.165
    with q.at(x1,a,90): mw(back,L,WH,uo=uo,z0=hb)
    with q.at(x1-t,a,90): mw(back,L,hb,uo=uo+.3)
    q.rb('bul',x1-t-.022,x1-.0005,a+.0005,b-.0005,hb,hb+.032,.012,3)
    with q.at(x1-t,yc,90):
        with q.at(0,.0): toilet()
        with q.at(0,0,0,.93): flushp()
        q.tube('chr',[(.36,0,.33),(.36,.03,.33)],.018,14);q.tube('azr',[(.36,.0,.33),(.36,.012,.33)],.024,14);q.tube('chr',[(.36,.03,.33),(.36,.055,.33)],.010,10);q.tube('chr',[(.36,.045,.33),(.36,.045,.30)],.009,10)
    xs=x1-t-.42
    with q.at(xs,b,180,1.0): shat()
    q.tube('grf',cat([(xs,b-.046,.94),(xs-.01,b-.047,.60),(xs+.015,b-.05,.24),(xs+.12,b-.07,.10),(xs+.26,b-.14,.11),(x1-t-.055,yc+.36,.22),(x1-t-.045,yc+.36,.30)],9),.0065,7)
    X,Y=xf0+.36,b-.30;q.box('ssl',X-.075,X+.075,Y-.075,Y+.075,0,.003,skip='b');q.cyl('grf',X,Y,.003,.0045,.058,24,bot=False);[q.box('dfd',X+u-.004,X+u+.004,Y+v-.013,Y+v+.013,.0045,.005,skip='b') for u in(-.034,-.012,.012,.034) for v in(-.022,.022)]
    q.cyl('brn',x1-t-.10,a+.14,0,.004,.045,18,bot=False);spot((xf0+x1)/2-.12,yc,WH,13);rvent(x1-.42,yc,WH)
M['bul']=((.60,.47,.39),None,None,1,.2,0,0)
def stfr(x,yc,w=.40,H=2.10):   # إطار الألمنيوم الثابت، يواجه الغرب، الواجهة عند x
    with q.at(x,yc,90):
        for u in((-w,-w+.05,0,H),(w-.05,w,0,H),(-w+.05,w-.05,H-.05,H)): q.rb('alw',u[0],u[1],-.030,.030,u[2],u[3],.004)
def basin(x,y,z):   # حوض بيضاوي نازل: الحافة فوق السطح
    a,b=.245,.195;E=lambda k,zz:[(x+a*k*math.cos(t),y+b*k*math.sin(t),z+zz) for t in np.linspace(0,2*math.pi,33)]
    G=[E(1.,0),E(1.005,.008),E(.975,.017),E(.925,.018),E(.885,.010),E(.86,-.004),E(.80,-.045),E(.66,-.095),E(.40,-.122),E(.12,-.128),E(.0,-.128)];q.grid('cer',A(G).transpose(1,0,2),crease=None);q.cyl('ssl',x,y,z-.1275,z-.124,.024,16,bot=False);q.cyl('dfd',x,y,z-.124,z-.1235,.014,12,bot=False);q.cyl('ssl',x,y+b*.70,z-.052,z-.050,.001,3) if 0 else None
def mixer():   # خلاط مربع، عند الأصل، الصنبور باتجاه -y
    q.rb('chr',-.022,.022,-.022,.022,0,.012,.004,2);q.rb('chr',-.0175,.0175,-.0175,.0175,.01,.135,.006,2);q.loft('chr',[[(sx*.0165,y,z+sz*.0085) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))] for y,z in((.0,.108),(-.06,.104),(-.125,.092),(-.132,.090))],crease=20);q.cyl('dfd',0,-.118,.081,.083,.009,10)
    with q.rot('x',-9,(0,0,.15)): q.rb('chr',-.0165,.0165,-.085,.022,.147,.160,.005,2)
    q.cyl('chr',0,0,.134,.150,.013,12)
def soap(h=.17):
    q.lathe('pnk',[(0,.002),(.027,.002),(.029,.01),(.029,h*.45),(0,h*.45)],16);q.lathe('gl2',[(.030,.0),(.030,h*.70),(.022,h*.84),(.011,h*.90)],16,crease=None);q.lathe('wtp',[(.013,h*.88),(.013,h*.97),(.006,h*.98),(.005,h*1.12),(0,h*1.12)],12);q.rb('wtp',-.010,.010,-.034,.010,h*1.12,h*1.18,.004)
def counter(L,xs):   # على جدار y=0 باتجاه +y، من x=0 (الطرف الحر) إلى L (جدار الشباك)
    d=.58;z=.86;ap=.24;yb=.30
    cs=[0]+[(a+b)/2 for a,b in zip(xs,xs[1:])]+[L];y0,y1=.0,d-.02
    for (a,b),x in zip(zip(cs,cs[1:]),xs):   # سطح مفرغ مكان الحوض
        n=48;G=[]
        for t in np.linspace(0,2*math.pi,n+1):
            c,s=math.cos(t),math.sin(t);p=A((x+.232*c,yb+.182*s));k=min((b-x if c>0 else x-a)/max(abs(c),1e-9),(y1-yb if s>0 else yb-y0)/max(abs(s),1e-9));G.append([(x+c*k,yb+s*k,z),(p[0],p[1],z)])
        for cx_,cy_ in((a,y0),(b,y0),(b,y1),(a,y1)): i=min(range(n+1),key=lambda i:math.hypot(G[i][0][0]-cx_,G[i][0][1]-cy_));G[i][0]=(cx_,cy_,z);(i in(0,n)) and (G.__setitem__(0,[(cx_,cy_,z),G[0][1]]),G.__setitem__(n,[(cx_,cy_,z),G[n][1]]))
        q.grid('grb',G,uv=[[(v[0],v[1]) for v in r] for r in G],crease=None);basin(x,yb,z)
        with q.at(x,.095,180,z): mixer()
    q.tube('grb',[(-.012,d-.02,z-.020),(L,d-.02,z-.020)],.020,14);q.tube('grb',[(0,-.0,z-.020),(0,d-.02,z-.020)],.020,14)
    q.quad('grb',(L,d-.012,z-ap),(0,d-.012,z-ap),(0,d-.012,z-.02),(L,d-.012,z-.02));q.quad('grb',(-.004,d-.012,z-ap),(-.004,0,z-ap),(-.004,0,z-.02),(-.004,d-.012,z-.02));q.quad('grb',(0,0,z-ap),(0,d-.012,z-ap),(L,d-.012,z-ap),(L,0,z-ap)) if 0 else q.quad('grb',(L,0,z-ap),(0,0,z-ap),(0,d-.012,z-ap),(L,d-.012,z-ap))
    q.rb('grb',0,L,0,.020,z,z+.115,.003);q.rb('grb',L-.020,L,.020,d-.03,z,z+.115,.003);q.col(-.02,L,0,d,.0,z+.05)
def mirrorf(L,z0=1.02,z1=1.96,n=2,b=.115):   # إطار جرانيت أسود ومرايتين، يواجه +y
    q.rb('grb',0,L,0,.028,z1-b,z1,.004);q.rb('grb',0,L,0,.028,z0,z0+.03,.003);w=(L-b*(n+1))/n
    for i in range(n+1): x=i*(w+b);q.rb('grb',x,x+b,0,.028,z0+.03,z1-b,.003)
    for i in range(n): x=b+i*(w+b);q.quad('mir',(x+w,.010,z0+.03),(x,.010,z0+.03),(x,.010,z1-b),(x+w,.010,z1-b));MIR.append((q.tag,(q.T[-1]@A((x,.010,z0+.03,1)))[:3],(q.T[-1]@A((x+w,.010,z1-b,1)))[:3]))
MIR=[]
def wlamp():   # لمبة جدار 62سم
    q.rb('wtp',-.31,.31,0,.045,-.055,.055,.004);q.rb('wtp',-.31,-.296,.045,.105,-.055,.055,.003);q.rb('wtp',.296,.31,.045,.105,-.055,.055,.003);q.rb('wtp',-.296,.296,.045,.105,.030,.055,.003);q.rb('lns',-.295,.295,.045,.100,-.052,.030,.006,2)
def dryer():   # مجفف يد مقوس
    P=[(0,-.135),(.155,-.135),(.158,-.125),(.150,-.02),(.125,.075),(.075,.130),(.02,.148),(0,.150)];n=len(P);G=[]
    for x,k in((-.133,.93),(-.128,.985),(-.10,1.),(.10,1.),(.128,.985),(.133,.93)): G.append([(x,p[0]*k,p[1]*(k if p[1]>0 else 1)) for p in P])
    q.grid('wtp',G,flip=True,crease=40);q.poly('wtp',[(-.133,p[0]*.93,p[1]*(.93 if p[1]>0 else 1)) for p in P[::-1]]);q.poly('wtp',[(.133,p[0]*.93,p[1]*(.93 if p[1]>0 else 1)) for p in P]);q.box('gry',-.05,.05,.03,.11,-.1365,-.1352,skip='t')
def plug(): socket(1);q.rb('wtp',-.020,.020,.010,.045,-.018,.022,.008,2)
def ribbin(h=.60):   # سلة مخططة بكيس أسود
    R=[]
    for z,w,d in((0,.115,.135),(h*.97,.150,.175),(h,.156,.181)):
        o=[]
        for i,t in enumerate(np.linspace(0,2*math.pi,88,endpoint=False)): c,s=sup(t,7);k=1-.022*(i%2)*(0 if z>=h*.97 else 1);o.append((w*c*k,d*s*k,z))
        R.append(o)
    q.loft('bge',R,caps=False,crease=None);O=lambda k,z:[(.150*sup(t,7)[0]*k,.175*sup(t,7)[1]*k,z) for t in np.linspace(0,2*math.pi,44,endpoint=False)];q.loft('lnr',[O(1.055,h-.075),O(1.07,h+.004),O(1.0,h+.012),O(.93,h-.02),O(.80,h*.45)],caps=False,crease=None);q.poly('lnr',O(.80,h*.45));q.col(-.17,.17,-.19,.19,0,h)
def drainp(x,y): q.box('ssl',x-.065,x+.065,y-.065,y+.065,0,.003,skip='b');q.lathe('grf',[(.050,.0035),(.046,.0035)],24,c=(x,y));q.box('dfd',x-.012,x+.012,y-.002,y+.002,.003,.0036,skip='b')
def rolb(cx,z0,z1,hw,yw=S0):   # ستارة رول نازلة: القماش يغمق قدام الحديد
    x0,x1=cx-hw,cx+hw;y=yw+.05;q.rb('wpl',x0-.02,x1+.02,yw,yw+.085,z1-.015,z1+.055,.012,2);E=[x0,cx-1.25+.05,cx-.47,cx-.29,cx+.29,cx+.47,cx+1.25-.05,x1]
    for k,(a,b) in enumerate(zip(E,E[1:])): m='rol' if k%2 else 'rld';a,b=max(a,x0),min(b,x1);q.quad(m,(b,y,z0),(a,y,z0),(a,y,min(2.10,z1)),(b,y,min(2.10,z1)));q.quad('rld',(b,y,2.10),(a,y,2.10),(a,y,z1),(b,y,z1));q.quad('rld',(a,y-.001,z0),(b,y-.001,z0),(b,y-.001,z1),(a,y-.001,z1))
    q.rb('wpl',x0,x1,y-.010,y+.010,z0-.026,z0+.002,.006,2)
def slatp(w,h):   # باب ألمنيوم مقفل مسطح يواجه +y
    for u in((-w/2-.05,-w/2,0,h+.05),(w/2,w/2+.05,0,h+.05),(-w/2,w/2,h,h+.05)): q.rb('alw',u[0],u[1],0,.030,u[2],u[3],.004)
    b=.08
    for u in((-w/2+.003,-w/2+b,.01,h-.003),(w/2-b,w/2-.003,.01,h-.003),(-w/2+b,w/2-b,.01,.01+b),(-w/2+b,w/2-b,h-b,h-.003)): q.rb('alw',u[0],u[1],0,.022,u[2],u[3],.004)
    n=int((h-2*b)/.072);p=(h-2*b-.01)/n;[q.rb('slt',-w/2+b,w/2-b,0,.015,.01+b+i*p+.0015,.01+b+(i+1)*p-.0015,.002,skip='lrk') for i in range(n)]
M['ylw']=((.940,.546,.004),None,None,1,.34,0,0);M['yl2']=((.80,.43,.003),None,None,1,.45,0,0)
def wheel(x,y,z,r,w=.022,m='blk',hub='chr',sp=0):   # عجلة محورها x
    with q.at(x,y,0,z):
        with q.rot('y',90): q.lathe(m,[(r-.022,-w/2),(r-.004,-w/2),(r,-w/4),(r,w/4),(r-.004,w/2),(r-.022,w/2),(r-.022,-w/2)],26,crease=40);q.cyl(hub,0,0,-w*.55,w*.55,r*.16,10);[q.tube(hub,[(0,0,0),(math.cos(t)*(r-.02),math.sin(t)*(r-.02),0)],.0022 if sp>10 else r*.10,5) for t in np.linspace(0,2*math.pi,sp or 5,endpoint=False)]
def caster(x,y,r=.05,z=.0): wheel(x,y,r,r,.022,'blk','gry');q.box('slv',x-.016,x+.016,y-.012,y+.012,r*1.3,r*2.05);[q.box('slv',x+s*.014-.0015,x+s*.014+.0015,y-.014,y+.014,r*.8,r*1.9) for s in(-1,1)]
def mopb():   # سطل غسيل أصفر بعصّارة وعجلات. الطول على x والملصق على +y
    R=lambda a,b,z,r=.05,dx=0:[(x+dx,y,z) for x,y in rpoly([(-a,-b,r),(a,-b,r),(a,b,r),(-a,b,r)],5)]
    q.loft('ylw',[R(.215,.115,.105),R(.225,.125,.14),R(.262,.152,.42),R(.285,.172,.425),R(.288,.175,.442),R(.262,.150,.446),R(.255,.144,.43),R(.222,.120,.15)],caps=False,crease=40);q.poly('ylw',R(.215,.115,.105)[::-1]);q.poly('yl2',R(.222,.120,.15))
    for sx in(-1,1):
        for sy in(-1,1): q.rb('ylw',*sorted((sx*.235,sx*.145)),*sorted((sy*.132,sy*.075)),.085,.15,.012,2);caster(sx*.192,sy*.105,.038);q.cyl('blk',sx*.192,sy*.105,.076,.09,.016,10)
    with q.at(.03,.1492,0,0):
        with q.rot('x',5.0,(0,0,.28)): xf('wfl',-.115,.115,.165,.395,.0015,'atx')
    D=.108   # العصارة: سلة مايلة فوق الطرف
    q.loft('ylw',[R(.105,.100,.30,.02,-D),R(.135,.132,.44,.03,-D),R(.143,.138,.565,.03,-D),R(.150,.145,.570,.03,-D),R(.150,.145,.582,.03,-D),R(.136,.131,.584,.03,-D),R(.128,.124,.44,.03,-D),R(.098,.093,.31,.02,-D)],caps=False,crease=40);q.poly('yl2',R(.098,.093,.31,.02,-D));q.poly('ylw',R(.105,.100,.30,.02,-D)[::-1])
    for i in range(5):
        for j in range(3): q.box('blk',-D-.09+i*.045-.007,-D-.09+i*.045+.007,-.1262+j*.0012,-.1252+j*.0012,.47+j*.032,.484+j*.032)
    q.tube('gry',[(.045,-.10,.47),(.045,.10,.47)],.017,12);q.rb('yl2',.03,.075,-.035,.035,.42,.50,.01,2)
    q.tube('gry',[(.045,.03,.47),(.085,.03,.53)],.021,12);q.tube('ssl',cat([(.075,.03,.515),(.16,.03,.64),(.215,.03,.74),(.285,.03,.83)],6),.0125,10);q.tube('blk',[(.27,.03,.811),(.278,.03,.821),(.375,.03,.945),(.381,.03,.953)],[.014,.020,.020,.012],12)
    q.tube('ssl',rnd([(-.290,0,.415),(-.290,.06,.37),(-.255,.196,.215),(.255,.196,.215),(.290,.06,.37),(.290,0,.415)],.03),.0035,7);q.tube('blk',[(-.06,.196,.215),(.06,.196,.215)],.011,10)
    q.col(-.30,.36,-.19,.21,0,.6)
def washroom(tg,x0,x1,dc,xb,wx,mat,bk2,hook,hx):
    q.tag=tg;ys1=NY-1.75;L1=1.28;a1=ys1-.12-L1;b1=ys1-.12;b2=a1-.14;a2=b2-L1;b3=a2-.14;a3=b3-L1;ye=a3-.14;xi=xb+.27;DWD=1.10;c1,c2,c3=(a1+b1)/2,(a2+b2)/2,(a3+b3)/2
    flo('mfl',x0,x1,S0,NY);
    with q.at(x1,NY,180): mw(mat,x1-x0,WH,[(x1-dc-DWD/2,x1-dc+DWD/2,0,2.15)])
    with q.at(x0,NY,-90): mw(mat,NY-S0,WH,uo=.6)
    with q.at(x1,ys1,90): mw(mat,NY-ys1,WH,uo=1.2)
    with q.at(xb,ys1,0): mw(mat,x1-xb,WH,uo=1.8)
    with q.at(xb,ye,90): mw(mat,ys1-ye,WH,[(c-.40-ye,c+.40-ye,0,2.10) for c in(c3,c2,c1)],uo=.3)
    with q.at(x1,ye,180): mw(mat,x1-xb,WH,uo=.9)
    with q.at(x1,S0,90): mw(mat,ye-S0,WH,uo=2.1)
    with q.at(x0,S0,0): mw(mat,x1-x0,WH,[(max(wx-1.25-x0,0),min(wx+1.25,x1)-x0,.80,2.14)],uo=1.5)
    win(wx,mat);rolb(wx,1.56,2.58,1.30)
    for c_ in(c1,c2,c3):   # كتف الباب الرخام
        for s in(-1,1): y=c_+s*.40;p=[(xb,y,0),(xi,y,0),(xi,y,2.10),(xb,y,2.10)];q.quad(mat,*(p if s>0 else [p[1],p[0],p[3],p[2]]),uv=(.1,0,.1+xi-xb,2.1))
        q.quad(mat,(xb,c_+.40,2.10),(xi,c_+.40,2.10),(xi,c_-.40,2.10),(xb,c_-.40,2.10),uv=(0,0,xi-xb,.8));stfr(xi-.035,c_)
        W_('st',tg,xi-.035,c_)
    cabin(0,a1,b1,xi,x1,mat,mat);cabin(1,a2,b2,xi,x1,mat,bk2);cabin(2,a3,b3,xi,x1,mat,mat)
    ox,oy=(x0+x1)/2-3,NY-6.6-.25;cei2(x0,x1,S0,NY,WH,ox,oy)
    xm=(x0+xb)/2
    for x,y in((dc-.35,NY-.85),(xm,NY-1.1),(xm,NY-3.0),(xm,NY-4.9),(x1-.85,(S0+ye)/2)): spot(x,y,WH,17)
    for y in(NY-2.3,NY-4.4): rvent(x0+.55,y,WH)
    sprk(xm+.2,S0+1.0,WH);sprk(xm,NY-2.1,WH);smok(xm+.1,NY-3.9,WH)
    yc=5.05;Lc=yc-S0
    with q.at(x0,yc,-90):
        counter(Lc,[Lc*(.13+.245*i) for i in range(4)]);mirrorf(Lc)
        for u in(Lc*.27,Lc*.77):
            with q.at(u,0,0,2.24): wlamp()
        for u in(Lc*.255,Lc*.50,Lc*.745):
            with q.at(u,.10,180+u*20%30-15,.86): soap()
        with q.at(-.72,0,0,1.50): sheet('dng',.50,.697)
    with q.at(dc-DWD/2-.12,NY,180):   # بجنب الباب من الداخل
        for u in(.0,.10):
            with q.at(.10+u,0,0,1.12): swt()
        with q.at(.32,0,0,1.12): plug()
        with q.at(.20,0,0,1.42): sheet('qrw',.20,.28)
        q.tube('wtp',cat([(.32,.045,1.11),(.33,.055,1.05),(.42,.02,.97),(.55,.012,.98),(.66,.02,1.06),(.72,.03,1.13)],7),.0045,6)
        with q.at(.84,0,0,1.28): dryer()
        if hook:   # علاقة زرقاء
            with q.at(1.10,0,0,1.86):
                for z in(0,.035): q.tube('nvy',[(-.24,.018,z),(.24,.018,z)],.005,8)
                [q.tube('nvy',[(s*.24,.018,0),(s*.24,.018,.035)],.005,8) for s in(-1,1)];[q.tube('chr',rnd([(x,.018,.0),(x,.024,-.03),(x,.05,-.035),(x,.055,-.01)],.012),.0035,6) for x in np.linspace(-.20,.20,6)]
    with q.at(x1-.28,ys1+.26): ribbin()
    drainp(x0+1.05,NY-.75);drainp(x0+.80,3.1)
    with q.at(xb+.42,(S0+ye)/2-.035,90): mopb()   # سطل الغسيل بعد الحمام الثالث
    with q.at(xb,(c1+c2)/2,90,.35): None
    # سماكات وحواجز
    for r in((xb,x1,b1,ys1),(xb,x1,b2,a1),(xb,x1,b3,a2),(xb,x1,ye,a3)): CW.append((*r,0,WH))
    for lo,hi in((a1,b1),(a2,b2),(a3,b3)): c_=(lo+hi)/2;CW.append((xb,xi,lo,c_-.40,0,WH));CW.append((xb,xi,c_+.40,hi,0,WH));CW.append((x1-.165,x1,lo,hi,0,1.12))
    BOX(tg,x0,x1,S0,NY,'N',(dc,DWD))
CW=[];ST=[];RM_={}
def W_(k,tg,x,y): ST.append((k,tg,x,y))
def BOX(tg,x0,x1,y0,y1,side,door):   # جدران الغرفة للتصادم مع فتحة الباب
    RM_[tg]=(x0,x1,y0,y1);t=.24;c,w=door;a,b=c-w/2+.05,c+w/2-.05
    for s,r in(('S',(x0-t,x1+t,y0-t,y0)),('N',(x0-t,x1+t,y1,y1+t)),('W',(x0-t,x0,y0-t,y1+t)),('E',(x1,x1+t,y0-t,y1+t))):
        if s!=side: CW.append((*r,0,2.6));continue
        if s in 'NS': CW.extend([(r[0],a,r[2],r[3],0,2.6),(b,r[1],r[2],r[3],0,2.6)])
        else: CW.extend([(r[0],r[1],r[2],a,0,2.6),(r[0],r[1],b,r[3],0,2.6)])
W1=dict(x0=27.65,x1=32.488,dc=31.875,xb=30.76,wx=29.325);W2=dict(x0=86.375,x1=90.5625,dc=89.625,xb=88.76,wx=87.625)
washroom('w1',W1['x0'],W1['x1'],W1['dc'],W1['xb'],W1['wx'],'mrw','mrb',0,0);washroom('w2',W2['x0'],W2['x1'],W2['dc'],W2['xb'],W2['wx'],'mrp','mrp',1,0)
leaf('st',stleaf);leaf('dw',lambda:dleaf(kick=1,sd=1));leaf('dc',lambda:dleaf(win=1,sd=-1))

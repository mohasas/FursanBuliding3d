# جناح المشرف العام: السكرتير + المكتب + الاجتماعات. الإحداثيات بالمتر: x شرق، y شمال (الواجهة جنوب)، z من أرضية الغرفة
import sys,os,json;H_=globals().get('HERE') or os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H_)
from ofl import *
ATL=json.load(open(H_+'/atl.json'))
# مادة: (لون، خامة، ميول، مقاس الخامة بالمتر، خشونة، معدن، قوة الميول)
M={
'wht':((.80,.815,.83),None,None,1,.75,0,0),'gyp':((.80,.80,.80),None,None,1,.8,0,0),'cei':(None,'cei',None,.6,.7,0,0),'flm':(None,'flm',None,1.6,.10,0,0),'fls':(None,'fls',None,1.2,.28,0,0),
'skb':((.62,.55,.43),None,None,1,.3,0,0),'skg':((.42,.42,.41),None,None,1,.4,0,0),'wal':(None,'wal',None,1.25,.36,0,0),'walt':(None,'walt',None,(1.1,.82),.24,0,0),'wale':(None,'walt',None,(1.1,.82),.4,0,0),
'oak':(None,'oak',None,(1.0,.5),.45,0,0),'secw':(None,'secw',None,1.1,.42,0,0),'crm':((.78,.75,.63),None,None,1,.4,0,0),'mah':((.040,.010,.008),None,None,1,.13,0,0),'jnt':((.012,.010,.009),None,None,1,.8,0,0),
'vel':(None,'vel','vel_n',(.12,.7),.85,0,.9),'grn':((.066,.103,.070),None,None,1,.38,0,0),'lea':((.120,.052,.031),None,'lea_n',.12,.42,0,.35),'qbr':(None,'qbr','qbr_n',.135,.42,0,.45),'qbk':(None,'qbk','qbk_n',.075,.45,0,.9),'qgn':(None,'qgn','qgn_n',.10,.6,0,.8),
'ble':((.020,.019,.020),None,'ple_n',.40,.44,0,.14),'bl2':((.022,.022,.024),None,'lea_n',.10,.38,0,.4),'gle':((.060,.060,.064),None,'lea_n',.10,.45,0,.4),'chr':((.75,.75,.76),None,None,1,.12,1,0),'slv':((.45,.46,.47),None,None,1,.35,1,0),'gld':((.80,.55,.18),None,None,1,.22,1,0),'brs':((.56,.42,.22),None,None,1,.32,1,0),'ltg':((.36,.235,.115),None,None,1,.45,0,0),
'blk':((.012,.012,.013),None,None,1,.6,0,0),'bkp':((.014,.014,.016),None,None,1,.22,0,0),'gry':((.23,.24,.25),None,None,1,.5,0,0),'wpl':((.74,.74,.73),None,None,1,.4,0,0),'dkf':((.030,.034,.042),None,None,1,.42,0,0),'mnt':((.62,.77,.71),None,None,1,.05,0,0),'mnd':((.62,.77,.71),None,None,1,.06,0,0),
'frs':((.62,.72,.68),'star',None,1,.12,0,0),'gls':((.75,.80,.78),None,None,1,.03,0,0),'gl2':((.86,.90,.90),None,None,1,.05,0,0),'gledge':((.10,.24,.18),None,None,1,.1,0,0),'led':((1,1,1),None,None,1,.5,0,0),'dfd':((.015,.016,.018),None,None,1,.9,0,0),
'flg':((.006,.115,.034),None,None,1,.6,0,0),'lef':((.030,.105,.022),None,None,1,.38,0,0),'lf2':((.05,.13,.06),None,None,1,.5,0,0),'trk':((.38,.28,.17),None,None,1,.85,0,0),'pot':((.020,.021,.022),None,None,1,.28,0,0),'soi':((.055,.028,.016),None,None,1,.95,0,0),'flw':((.90,.89,.83),None,None,1,.7,0,0),'yel':((.62,.55,.12),None,None,1,.7,0,0),
'blb':((.165,.275,.375),None,None,1,.8,0,0),'rol':((.60,.54,.44),None,None,1,.85,0,0),'atl':(None,'atl',None,1,.45,0,0),'atg':(None,'atl',None,1,.10,0,0),'pap':((.80,.80,.79),None,None,1,.8,0,0),'blu':((.03,.10,.42),None,None,1,.4,0,0),'red':((.30,.03,.03),None,None,1,.4,0,0),'org':((.55,.30,.08),None,None,1,.4,0,0),'con':((.45,.45,.45),None,None,1,.9,0,0),'swp':((.085,.060,.042),None,None,1,.3,0,0),'mbl':((.76,.76,.75),None,None,1,.15,0,0),'gfr':((.30,.170,.055),None,None,1,.35,.55,0),'bin':((.50,.54,.56),None,None,1,.45,0,0),'mint2':((.42,.55,.50),None,None,1,.5,0,0),
}
q=Q();q.GR={'wal':'v','walt':'u','wale':'u','oak':'u','secw':'u'}
S0,NY,NM=.375,7.375,6.75     # الجنوب، شمال السكرتير، شمال المكتب والاجتماعات
WX0,WX1,OX0,GX,MX0,MX1=.62,5.5,5.75,13.06,13.075,20.75
HC,HT=2.62,2.69                # السقف الجبسي والمربعات
def img(mat,n,a,b,c,d,crop=None):
    u0,v0,u1,v1=ATL[n][:4]
    if crop: w,h=u1-u0,v1-v0;u0,u1,v0,v1=u0+w*crop[0],u0+w*crop[1],v0+h*crop[2],v0+h*crop[3]
    q.quad(mat,a,b,c,d,uv=(u0,v0,u1,v1))
def imgf(n,x0,x1,z0,z1,y=0,mat='atl'): img(mat,n,(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1))    # يواجه +y
def imgt(n,x0,x1,y0,y1,z,mat='atl',r=0):   # على سطح، أعلى الصورة باتجاه +y
    p=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];p=p[r:]+p[:r];img(mat,n,*p)
# ================= القشرة =================
def wall(mat,L,z1,holes=(),z0=0,pan=None):   # جدار على x من 0 إلى L يواجه +y، فتحات (x0,x1,z0,z1)
    xs=sorted({0,L,*[v for h in holes for v in h[:2]]});
    if pan: n=max(1,round(L/pan));xs=sorted({*xs,*[round(L*i/n,4) for i in range(n+1)]})
    xs=[x for i,x in enumerate(xs) if i==0 or x-xs[i-1]>.03];zs=sorted({z0,z1,*[v for h in holes for v in h[2:]]});g=.0045 if pan else 0
    for a,b in zip(xs,xs[1:]):
        run=None
        for c,d in zip(zs,zs[1:]):
            if any(h[0]-1e-6<=(a+b)/2<=h[1]+1e-6 and h[2]-1e-6<=(c+d)/2<=h[3]+1e-6 for h in holes):
                if run: seg(mat,a,b,*run,g);run=None
            else: run=(run[0],d) if run else (c,d)
        if run: seg(mat,a,b,*run,g)
def seg(mat,a,b,c,d,g):
    if not g: q.quad(mat,(b,0,c),(a,0,c),(a,0,d),(b,0,d));return
    q.quad(mat,(b-g,.012,c),(a+g,.012,c),(a+g,.012,d),(b-g,.012,d),g='v');q.quad('jnt',(b,0,c),(a,0,c),(a,0,d),(b,0,d))
    with q.d(.5): q.quad(mat,(a+g,.012,c),(a+g,0,c),(a+g,0,d),(a+g,.012,d),g='v');q.quad(mat,(b-g,0,c),(b-g,.012,c),(b-g,.012,d),(b-g,0,d),g='v')
def skirt(mat,L,holes=(),h=.10,t=.012,y=0):
    xs=[0]+[v for a in sorted(holes) for v in a]+[L]
    for a,b in zip(xs[::2],xs[1::2]):
        if b-a>.02: q.quad(mat,(b,y+t,0),(a,y+t,0),(a,y+t,h),(b,y+t,h));q.quad(mat,(b,y+t,h),(a,y+t,h),(a,y,h),(b,y,h));[q.quad(mat,(x,y+(t if s>0 else 0),0),(x,y+(0 if s>0 else t),0),(x,y+(0 if s>0 else t),h),(x,y+(t if s>0 else 0),h)) for x,s in((b,1),(a,-1))]
def ceiling(x0,x1,y0,y1,nx,ny,leds,dif,spr=(),smk=(),cam=None):
    cx,cy=(x0+x1)/2,(y0+y1)/2;a,b,c,d=cx-nx*.3,cx+nx*.3,cy-ny*.3,cy+ny*.3
    for p in((x0,x1,y0,c),(x0,x1,d,y1),(x0,a,c,d),(b,x1,c,d)): q.quad('gyp',(p[0],p[3],HC),(p[1],p[3],HC),(p[1],p[2],HC),(p[0],p[2],HC))
    l=.028   # حافة بارزة صغيرة ثم درجة لفوق
    for u0,v0,u1,v1 in((a,c,b,c),(b,c,b,d),(b,d,a,d),(a,d,a,c)):
        dx,dy=u1-u0,v1-v0;n=math.hypot(dx,dy);nx_,ny_=dy/n,-dx/n;e=lambda k,o:((u0,v0) if k==0 else (u1,v1));A0,A1=e(0,0),e(1,0);tx_,ty=dx/n,dy/n
        P=lambda p,s,o,z:(p[0]+nx_*o-tx_*s*o*(1 if 0 else 1),p[1]+ny_*o-ty*s*o,z)
        q.quad('gyp',P(A1,-1,l,HC-.012),P(A0,1,l,HC-.012),P(A0,1,l,HC),P(A1,-1,l,HC)) if 0 else None
        q.quad('gyp',(A1[0],A1[1],HC),(A0[0],A0[1],HC),(A0[0],A0[1],HT),(A1[0],A1[1],HT))
    q.quad('cei',(a,d,HT),(b,d,HT),(b,c,HT),(a,c,HT),uv=(0,ny*.6,nx*.6,0));bx=.012
    for u0,u1,v0,v1 in((a,b,c,c+.024),(a,b,d-.024,d),(a,a+.024,c+.024,d-.024),(b-.024,b,c+.024,d-.024)): q.box('gyp',u0,u1,v0,v1,HT-bx,HT,skip='t')
    for i,j in leds: X,Y=a+i*.6,c+j*.6;q.box('wpl',X+.004,X+.596,Y+.004,Y+.596,HT-.010,HT,skip='t');q.quad('led',(X+.018,Y+.582,HT-.0105),(X+.582,Y+.582,HT-.0105),(X+.582,Y+.018,HT-.0105),(X+.018,Y+.018,HT-.0105));LAMP.append((X+.3,Y+.3,HT-.012))
    for i,j in dif: vent(a+i*.6+.3,c+j*.6+.3)
    for x,y in spr: q.cyl('chr',x,y,HT-.012,HT,.034,16);q.cyl('chr',x,y,HT-.045,HT-.012,.009,8);q.cyl('chr',x,y,HT-.060,HT-.055,.017,10);[q.tube('chr',[(x+s*.008,y,HT-.03),(x+s*.013,y,HT-.045),(x+s*.004,y,HT-.056)],.002,5) for s in(-1,1)]
    for x,y in smk: q.lathe('wpl',[(0,HT-.052),(.022,HT-.052),(.026,HT-.034),(.044,HT-.030),(.050,HT-.018),(.050,HT-.004),(.056,HT)],24,c=(x,y));[q.box('dfd',x+math.cos(t)*.036-.004,x+math.cos(t)*.036+.004,y+math.sin(t)*.036-.004,y+math.sin(t)*.036+.004,HT-.0325,HT-.030) for t in np.linspace(0,6.28,8,endpoint=False)]
    if cam: x,y=cam;q.lathe('wpl',[(.03,HT-.045),(.052,HT-.036),(.058,HT)],20,c=(x,y));q.lathe('bkp',[(0,HT-.078),(.020,HT-.072),(.032,HT-.045)],16,c=(x,y))
LAMP=[]
def vent(x,y):   # موزع هواء مربع بشفرات متدرجة
    z=HT;q.box('dfd',x-.27,x+.27,y-.27,y+.27,z-.004,z-.002,skip='tlrfk');sq=lambda r,z:[(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z),(x-r,y-r,z)]
    def ring(r0,z0,r1,z1): q.grid('gyp',[sq(r0,z0),sq(r1,z1)],crease=20)
    ring(.298,z-.010,.262,z-.012);ring(.262,z-.012,.236,z-.003)
    for k in range(5): r=.226-k*.042;ring(r,z-.018,r-.030,z-.005);ring(r-.003,z-.004,r,z-.018)
    q.box('gyp',x-.026,x+.026,y-.026,y+.026,z-.014,z-.004,skip='t')
def frame(x0,x1,h,w=.085,t=.022,mat='dkf',dep=.13):   # إطار باب، الوجه على +y
    for a,b,c,d in((x0-w,x0,0,h+w),(x1,x1+w,0,h+w),(x0,x1,h,h+w)): q.rb(mat,a,b,-.004,t,c,d,.005)
    q.quad(mat,(x0,-dep,0),(x0,t,0),(x0,t,h),(x0,-dep,h));q.quad(mat,(x1,t,0),(x1,-dep,0),(x1,-dep,h),(x1,t,h));q.quad(mat,(x0,t,h),(x1,t,h),(x1,-dep,h),(x0,-dep,h))
def win(cx,mat,hw=1.25,z0=.80,z1=2.14,dep=.17):   # شباك 3 فوق 3، الجدار على y=S0
    x0,x1=cx-hw,cx+hw;y=S0;yf=S0-dep
    q.quad(mat,(x0,y,z0),(x1,y,z0),(x1,yf,z0),(x0,yf,z0)) if 0 else q.quad('mbl' if mat=='wht' else mat if mat[:2]=='mr' else 'wal',(x0,yf,z0),(x1,yf,z0),(x1,y,z0),(x0,y,z0))
    q.quad(mat,(x0,yf,z0),(x0,y,z0),(x0,y,z1),(x0,yf,z1));q.quad(mat,(x1,y,z0),(x1,yf,z0),(x1,yf,z1),(x1,y,z1));q.quad(mat,(x0,y,z1),(x1,y,z1),(x1,yf,z1),(x0,yf,z1))
    f=.075;m=.095;zm=z0+(z1-z0)*.37;W=x1-x0;a=x0+f+(W-2*f-2*m)/3;b=a+m;c=x1-f-(W-2*f-2*m)/3-m;d=c+m;k=lambda *p:q.rb('dkf',*p,.006)
    y0,y1=yf-.05,yf+.022
    k(x0,x1,y0,y1,z0,z0+f);k(x0,x1,y0,y1,z1-f,z1);k(x0,x0+f,y0,y1,z0+f,z1-f);k(x1-f,x1,y0,y1,z0+f,z1-f);k(a,b,y0,y1,z0+f,z1-f);k(c,d,y0,y1,z0+f,z1-f)
    for u,v in((x0+f,a),(b,c),(d,x1-f)): k(u,v,y0,y1,zm,zm+.075)
    u,v,s=b,c,.045;zb=zm+.075   # الدرفة الوسطى تفتح
    for p in((u,v,zb,zb+s),(u,v,z1-f-s,z1-f),(u,u+s,zb+s,z1-f-s),(v-s,v,zb+s,z1-f-s)): k(p[0],p[1],y1-.01,y1+.012,p[2],p[3])
    xm=(b+c)/2;q.rb('wpl',xm-.022,xm+.022,y1+.012,y1+.030,zb+.008,zb+.036,.004);q.rb('wpl',xm-.058,xm+.058,y1+.030,y1+.042,zb+.018,zb+.030,.004)
    for u,v,w0,w1 in((x0+f,a,z0+f,zm),(b,c,z0+f,zm),(d,x1-f,z0+f,zm),(x0+f,a,zb,z1-f),(b+s,c-s,zb+s,z1-f-s),(d,x1-f,zb,z1-f)): q.quad('glw',(v,yf-.012,w0),(u,yf-.012,w0),(u,yf-.012,w1),(v,yf-.012,w1))
    return x0,x1,z0,z1
M['glw']=((.8,.9,.92),None,None,1,.02,0,0)
def socket(n=1):   # يواجه +y عند الأصل
    q.rb('wpl',-.043*n,.043*n,0,.010,-.043,.043,.005);
    for i in range(n): c=(-.043*n+.043+.086*i);q.box('gry',c-.020,c+.020,.010,.0108,-.020,.020);[q.box('dfd',c+u-.003,c+u+.003,.0108,.0112,v-.007,v+.007) for u,v in((-.010,-.006),(.010,-.006),(0,.010))]
def switch(): q.rb('swp',-.044,.044,0,.010,-.044,.044,.005);q.rb('swp',-.028,.028,.010,.014,-.028,.028,.003)
SW=[(3.075,'wht'),(8.325,'wal'),(16.01,'wht')];hw=1.25;z0w,z1w=.80,2.14
# --- السكرتير
q.tag='sec'
D0=1.25;DW=1.13     # باب الممر: منتصفه وعرض الفتحة
q.quad('fls',(WX0,S0,0),(WX1,S0,0),(WX1,NY,0),(WX0,NY,0),uv=(0,0,WX1-WX0,NY-S0));q.quad('fls',(D0-DW/2,NY,0),(D0+DW/2,NY,0),(D0+DW/2,NY+.14,0),(D0-DW/2,NY+.14,0))
GY0,GY1,DH=5.50,6.50,2.12      # باب الزجاج في الجدار الشرقي للسكرتير
with q.at(WX0,S0,0): wall('wht',WX1-WX0,HC,[(3.075-hw-WX0,3.075+hw-WX0,z0w,z1w)]);skirt('skg',WX1-WX0)
win(3.075,'wht')
with q.at(WX1,NY,180): wall('wht',WX1-WX0,HC,[(WX1-D0-DW/2,WX1-D0+DW/2,0,DH)]);skirt('skg',WX1-WX0,[(WX1-D0-DW/2-.05,WX1-D0+DW/2+.05)])
with q.at(WX0,NY,-90): wall('wht',NY-S0,HC);skirt('skg',NY-S0)
with q.at(WX1,S0,90): wall('wht',NY-S0,HC,[(GY0-S0,GY1-S0,0,DH)]);skirt('skg',NY-S0,[(GY0-S0-.09,GY1-S0+.09)])
with q.at(WX1,(GY0+GY1)/2,90): frame(-.5,.5,DH,dep=.15)
q.box('wht',WX1-.12,WX1,GY1+.22,NY,0,HC,skip='tbrf');q.box('skg',WX1-.132,WX1,GY1+.208,NY,0,.10,skip='brf')   # بروز الركن
ceiling(WX0,WX1,S0,NY,5,9,[(0,2),(4,2),(0,6),(4,6)],[(0,1),(4,1),(0,7),(4,7)],[(2.2,1.6),(3.9,1.75),(3.95,6.35)],[(3.05,3.4)])
# --- المشرف
q.tag='sup'
q.quad('flm',(OX0,S0,0),(GX,S0,0),(GX,NM,0),(OX0,NM,0),uv=(0,0,GX-OX0,NM-S0));q.quad('flm',(WX1,GY0,0),(OX0,GY0,0),(OX0,GY1,0),(WX1,GY1,0))
PX0,PX1,PY=10.55,11.75,1.05     # العمود البارز المكسي خشب
with q.at(OX0,S0,0): wall('wal',PX0-OX0,HC,[(8.325-hw-OX0,8.325+hw-OX0,z0w,z1w)],pan=1.2);skirt('skb',PX0-OX0,h=.09,y=.012)
win(8.325,'wal')
with q.at(PX0,S0,90): wall('wal',PY-S0,HC,pan=2);skirt('skb',PY-S0,h=.09,y=.012)
with q.at(PX0,PY,0): wall('wal',PX1-PX0,HC,pan=2);skirt('skb',PX1-PX0,h=.09,y=.012)
with q.at(PX1,PY,-90): wall('wal',PY-S0,HC,pan=2);skirt('skb',PY-S0,h=.09,y=.012)
with q.at(PX1,S0,0): wall('wal',GX-PX1,HC,pan=.66);skirt('skb',GX-PX1,h=.09,y=.012)
with q.at(GX,NM,180): wall('wal',GX-OX0,HC,pan=1.22);skirt('skb',GX-OX0,h=.09,y=.012)
with q.at(OX0,NM,-90): wall('wal',NM-S0,HC,[(NM-GY1,NM-GY0,0,DH)],pan=1.25);skirt('skb',NM-S0,[(NM-GY1,NM-GY0)],h=.09,y=.012)
with q.at(OX0,(GY0+GY1)/2,-90): q.box('dkf',-.5,.5,-.12,.012,DH,DH+.001,skip='tlrfk');[q.quad('dkf',(s*.5,-.12 if s<0 else .012,0),(s*.5,.012 if s<0 else -.12,0),(s*.5,.012 if s<0 else -.12,DH),(s*.5,-.12 if s<0 else .012,DH)) for s in(-1,1)]
ceiling(OX0,GX,S0,NM,10,8,[(1,1),(5,1),(8,1),(1,6),(5,6),(8,6)],[(2,1),(6,1),(7,1),(3,6),(7,6)],[(6.35,6.3),(10.2,.9),(9.0,5.7),(7.2,1.9)],[(9.9,3.9)])
# الجدار الزجاجي: وجه المكتب ووجه الاجتماعات
MY0,MY1=5.68,6.62      # باب الاجتماعات
def gwall():
    ys=[S0,1.45,2.55,3.7,4.85,MY0]
    for a,b in zip(ys,ys[1:]): q.quad('mnt',(GX,b-.0015,0),(GX,a+.0015,0),(GX,a+.0015,HC),(GX,b-.0015,HC));q.box('gledge',GX+.001,GX+.009,b-.0015,b+.0015,0,HC,skip='tbr')
    q.quad('mnt',(GX,NM,0),(GX,MY1,0),(GX,MY1,HC),(GX,NM,HC));q.quad('mnt',(GX,MY1,2.14),(GX,MY0,2.14),(GX,MY0,HC),(GX,MY1,HC))
    u=lambda y:(y-S0)/(NM-S0);v=lambda z:z/HC
    for a,b,c,d in((S0,MY0,0,HC),(MY0,MY1,2.14,HC),(MY1,NM,0,HC)): img('atg','mnb',(MX0,a,c),(MX0,b,c),(MX0,b,d),(MX0,a,d),(u(a),u(b),v(c),v(d)))
    q.quad('gledge',(GX,MY0,0),(MX0,MY0,0),(MX0,MY0,2.14),(GX,MY0,2.14));q.quad('gledge',(MX0,MY1,0),(GX,MY1,0),(GX,MY1,2.14),(MX0,MY1,2.14));q.quad('gledge',(GX,MY1,2.14),(MX0,MY1,2.14),(MX0,MY0,2.14),(GX,MY0,2.14))
gwall();q.rb('slv',GX-.012,MX0+.012,MY1-.16,MY1+.05,2.10,2.17,.003);q.rb('slv',GX-.10,MX0+.14,MY1-.09,MY1-.01,0,.006,.002)   # ترباس فوق وماكينة أرضية
q.quad('flm',(GX,S0,0),(MX0,S0,0),(MX0,NM,0),(GX,NM,0))
# --- الاجتماعات
q.tag='mtg'
q.quad('flm',(MX0,S0,0),(MX1,S0,0),(MX1,NM,0),(MX0,NM,0),uv=(.5,.3,.5+MX1-MX0,.3+NM-S0))
with q.at(MX0,S0,0): wall('wht',MX1-MX0,HC,[(16.01-hw-MX0,16.01+hw-MX0,z0w,z1w)]);skirt('skb',MX1-MX0)
win(16.01,'wht')
with q.at(MX1,NM,180): wall('wht',MX1-MX0,HC);skirt('skb',MX1-MX0)
with q.at(MX1,S0,90): wall('wht',NM-S0,HC);skirt('skb',NM-S0)
for a,b in((15.2,15.75),(18.9,19.5)): q.box('wht',a,b,NM-.10,NM,0,HC,skip='tbf');q.box('skb',a-.012,b+.012,NM-.112,NM,0,.10,skip='bf')
ceiling(MX0,MX1,S0,NM,10,8,[(1,1),(5,1),(9,1),(1,6),(5,6),(9,6)],[(2,1),(8,1),(2,6),(6,6)],[(14.6,1.2),(19.6,1.2),(17.2,5.7)],[(16.0,3.6)],cam=(20.0,1.15))
# ================= قطع الأثاث =================
def lattice(x0,x1,z0,z1,y):   # مشربية: نجمة ثمانية ومعينات، تواجه +y
    q.quad('blk',(x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1));t=.009;b=.018
    for a in((x0,x1,z0,z0+b),(x0,x1,z1-b,z1),(x0,x0+b,z0+b,z1-b),(x1-b,x1,z0+b,z1-b)): q.box('ltg',a[0],a[1],y,y+t,a[2],a[3],skip='kb')
    w,h=x1-x0,z1-z0;P=w/3.05;R,a,h2=.29,.055,.285;S=[]
    st=[(R*(1 if k%2==0 else .765)*math.cos(math.radians(22.5*k)),R*(1 if k%2==0 else .765)*math.sin(math.radians(22.5*k))) for k in range(17)]
    S+=list(zip(st,st[1:]));bb=h2-(.5-R-a)
    for sx in(1,-1):
        for sy in(1,-1): L=[(sx*R,0),(sx*(R+a),sy*a),(sx*(R+a),sy*bb),(sx*.5,sy*h2)];S+=list(zip(L,L[1:]));S+=[((v[1],v[0]),(u[1],u[0])) for u,v in zip(L,L[1:])]
        S+=[((sx*.5,sy*h2),(sx*h2,sy*.5)) for sy in(1,-1)]
    cx,cz=(x0+x1)/2,z0+h*.5;hw_=.0068;X0,X1,Z0,Z1=x0+b*.6,x1-b*.6,z0+b*.6,z1-b*.6
    for i in range(-2,3):
        for j in range(-1,2):
            for (ax,az),(bx_,bz) in S:
                p=A((cx+(i+ax)*P,cz+(j+az)*P));r=A((cx+(i+bx_)*P,cz+(j+bz)*P));d=r-p;t0,t1=0.,1.
                for k,(l,u) in enumerate(((X0,X1),(Z0,Z1))):
                    if abs(d[k])<1e-9:
                        if not l<=p[k]<=u: t1=-1
                    else: s0,s1=sorted(((l-p[k])/d[k],(u-p[k])/d[k]));t0=max(t0,s0);t1=min(t1,s1)
                if t1-t0<=1e-3: continue
                p,r=p+d*t0,p+d*t1;e=(r-p)/np.linalg.norm(r-p);p=p-e*hw_*.45;r=r+e*hw_*.45;n=A((-e[1],e[0]))*hw_;c=[p-n,r-n,r+n,p+n]
                Y=y+t*.9;q.quad('ltg',*[(u[0],Y,u[1]) for u in c[::-1]])
                for u,v in((c[0],c[1]),(c[2],c[3])): q.quad('ltg',(v[0],y,v[1]),(u[0],y,u[1]),(u[0],Y,u[1]),(v[0],Y,v[1]))
def sofa(n=1,w=None):   # الظهر على y=0 والوجه +y
    aw=.115;w=w or {1:.94,2:1.52}[n];D=.80;x=w/2;zb=.135;ah=.60
    for sx in(-1,1):
        for yy,sy in((.10,-1),(D-.10,1)):
            c=A((sx*(x-.09),yy));e=c+A((sx*.045,sy*.05));q.loft('blk' if 0 else 'mah',[[(e[0]+u*.012,e[1]+v*.012,0) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))],[(c[0]+u*.026,c[1]+v*.026,zb+.01) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]],crease=30)
    q.rb('lea',-x+aw-.01,x-aw+.01,.02,D-.045,zb,.30,.02,2)                                       # القاعدة
    q.rb('qbr',-x+aw+.003,x-aw-.003,.14,D-.012,.285,.435,.035,3,puff={'t':.018,'f':.008},seg=4)      # المقعدة
    q.rb('lea',-x+aw-.01,x-aw+.01,0,.13,zb,.66,.025,3)
    for i in range(n):
        W=(w-2*aw)/n;a=-x+aw+W*i+.004;b=a+W-.008
        with q.rot('x',11,(0,.14,.43)): q.rb('qbr',a,b,.095,.245,.425,.825,.045,3,puff={'f':.028,'t':.012,'l':.004,'r':.004},seg=4)
    for s in(-1,1):
        a,b=sorted((s*x,s*(x-aw)));o=s*x;q.rb('lea',a+(.012 if s<0 else 0),b-(.012 if s>0 else 0),0,D,zb,ah,.022,3)
        with q.at(o-s*.012,D/2,-90*s):   # الوجه الخارجي: إطار جلد والمشربية داخله
            L=D/2;t=.012
            for u in((-L+.004,L-.004,ah-.052,ah-.003),(-L+.004,L-.004,zb+.003,zb+.034),(-L+.004,-L+.040,zb+.034,ah-.052),(L-.040,L-.004,zb+.034,ah-.052)): q.rb('lea',u[0],u[1],-.004,t,u[2],u[3],.005)
            lattice(-L+.040,L-.040,zb+.034,ah-.052,.0008)
    q.col(-x,x,0,D,0,.85)
def star(r=.32,z=.075,mat='chr'):   # قاعدة خمس أذرع بعجلات
    for k in range(5):
        a=math.radians(72*k+18);c,s=math.cos(a),math.sin(a);pr=[(.03,z+.075,.024,.018),(.12,z+.062,.022,.014),(.22,z+.040,.018,.011),(r,z+.018,.014,.009)]
        q.loft(mat,[[(c*d-s*w*math.cos(t),s*d+c*w*math.cos(t),zz+h*math.sin(t)) for t in np.linspace(0,2*math.pi,8,endpoint=False)] for d,zz,w,h in pr],flip=False)
        x,y=c*r,s*r;q.cyl('blk',x,y,z-.012,z+.016,.010,8);w=a+.9*(1 if k%2 else -1);cw,sw=math.cos(w),math.sin(w)
        for o in(-.013,.013):
            with q.at(x-sw*o,y+cw*o,math.degrees(w)):
                with q.rot('x',90): q.lathe('blk',[(0,-.009),(.020,-.009),(.027,-.005),(.027,.005),(.020,.009),(0,.009)],14,c=(.008,.028))
    q.cyl(mat,0,0,z+.045,z+.105,.036,16,b=.008);q.cyl('blk',0,0,z+.10,z+.19,.026,14);q.cyl(mat,0,0,z+.19,.40,.015,12)
def sup(t,p): c,s=math.cos(t),math.sin(t);return abs(c)**(2/p)*math.copysign(1,c),abs(s)**(2/p)*math.copysign(1,s)
def exch(h=1.14,pl='ble',arms=1,tb=4):   # كرسي جلد أسود بظهر عالي، يواجه +y
    star();q.rb('blk',-.10,.10,-.13,.11,.375,.405,.01);q.tube('chr',[(.08,0,.39),(.24,.02,.385),(.27,.02,.38)],.005,6);q.rb('blk',.26,.31,.012,.028,.374,.386,.004)
    q.rb('bl2',-.255,.255,-.245,.265,.405,.455,.022,2);q.rb('bl2',-.265,.265,-.25,.285,.445,.525,.038,3,puff={'t':.022,'f':.012},seg=4,warp=lambda p:p+np.stack([0*p[...,0],0*p[...,0],-.022*np.clip((p[...,1]-.17)/.11,0,1)**2],-1))
    Z=np.linspace(0,1,15);R=[]
    for v in Z:
        z=.475+(h-.475)*v;w=.235+.028*math.sin(math.pi*min(1,v*1.25))-.035*max(0,v-.72)/.28;y=-.225-.10*v-.035*math.sin(math.pi*v);t=.052+.016*math.sin(math.pi*v*2.2+.4)
        if v>.985: t*=.45;w*=.93
        elif v>.92: t*=.85;w*=.985
        for c_ in(.36,.70):
            if abs(v-c_)<.02: t*=.80
        pts=[]
        for a in np.linspace(0,2*math.pi,24,endpoint=False): cx,cy=sup(a,3.4);pts.append((w*cx,y+t*cy+(.045*(abs(cx)**2.5) if cy>-.2 else .03*abs(cx)**2.5),z-.02*(abs(cx)**4)*(v>.9)))
        R.append(pts)
    q.loft(pl,R,crease=None,rot=1)
    for v in(.36,.70):   # خياطة أفقية
        i=min(range(15),key=lambda k:abs(Z[k]-v));P=[A(R[i][k])+A((0,.0015,0)) for k in range(1,12)];q.tube('blk',P,.0035,5)
    if arms:
        for s in(-1,1):
            q.tube('chr',cat([(s*.255,.13,.43),(s*.305,.155,.47),(s*.318,.15,.60),(s*.310,.10,.675),(s*.306,-.05,.690),(s*.300,-.16,.685),(s*.250,-.245,.66)],5),.0115,8)
            q.loft('bl2',[[(s*.308+wx*math.cos(t),yy,zz+.020*math.sin(t)+.004) for t in np.linspace(0,2*math.pi,10,endpoint=False)] for yy,wx,zz in((-.17,.012,.700),(-.15,.026,.705),(-.02,.031,.710),(.10,.031,.706),(.155,.026,.694),(.175,.010,.686))],flip=True)
    q.col(-.32,.32,-.36,.30,0,h)
def shell(R0,mi,mo,z0,tops,rim='bl2',th=.022,lean=.16,nz=9,na=25,span=105):   # ظهر ملفوف: داخل وخارج وحافة
    A_=np.radians(np.linspace(-span,span,na));f=lambda t,v,o:None;In,Ou=[],[]
    for t in A_:
        zt=np.interp(abs(math.degrees(t)),*tops);ci,co=[],[]
        for v in np.linspace(0,1,nz): z=z0+(zt-z0)*v;k=(z-z0);rx=R0[0]+.05*k;ry=R0[1]+.03*k;y0=-lean*k*max(0,math.cos(t))**.5;c,s=math.sin(t),-math.cos(t);cx=math.copysign(abs(c)**.8,c);cy=math.copysign(abs(s)**.8,s);ci.append((rx*cx,ry*cy+y0,z));co.append(((rx+th)*cx,(ry+th)*cy+y0,z-(.004 if v==1 else 0)))
        In.append(ci);Ou.append(co)
    q.grid(mi,In,flip=True,crease=None);q.grid(mo,Ou,crease=None);tp=[((A(a[-1])+A(b[-1]))/2) for a,b in zip(In,Ou)];q.tube(rim,tp,th*.62,7);q.grid(rim,[[a[0],b[0]] for a,b in zip(In,Ou)],flip=False);[q.tube(rim,[(A(a)+A(b))/2 for a,b in zip(In[k],Ou[k])],th*.6,7) for k in(0,-1)]
def visch():   # كرسي زائر أسود مبطن بخيط ذهبي على قاعدة كروم
    q.rb('qbk',-.225,.225,-.20,.255,.425,.505,.034,3,puff={'t':.016},seg=4);q.rb('bl2',-.235,.235,-.22,.25,.405,.44,.014,2)
    shell((.262,.245),'qbk','bl2',.42,((0,35,62,82,105),(.97,.955,.80,.68,.655)),lean=.20)
    P=[(-.20,-.16,.405),(-.20,.17,.405),(-.205,.225,.36),(-.215,.262,.05),(-.215,.245,.013),(-.215,.19,.013),(-.215,-.22,.013),(-.19,-.262,.013),(.19,-.262,.013),(.215,-.22,.013),(.215,.19,.013),(.215,.245,.013),(.215,.262,.05),(.205,.225,.36),(.20,.17,.405),(.20,-.16,.405)]
    q.tube('chr',rnd(P,.035),.0125,9);q.tube('chr',[(-.2,0,.402),(.2,0,.402)],.010,7);q.col(-.30,.30,-.33,.29,0,.95)
def rnd(P,r,n=5):   # مسار بأركان مدورة
    P=[A(p,float) for p in P];o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b;lu,lv=np.linalg.norm(u),np.linalg.norm(v);d=min(r,lu*.45,lv*.45);s,e=b+u/lu*d,b+v/lv*d
        for k in range(n+1): t=k/n;o.append((1-t)**2*s+2*t*(1-t)*b+t*t*e)
    o.append(P[-1]);return o
def wingch():   # كرسي رأس الطاولة الأخضر المبطن
    star();q.rb('qgn',-.27,.27,-.24,.28,.40,.52,.045,3,puff={'t':.02,'f':.01},seg=4);R=[]
    for v in np.linspace(0,1,11):
        z=.46+.72*v;w=.27+.012*math.sin(math.pi*v);y=-.24-.12*v;t=.055*(1 if v<.95 else .55);R.append([(w*sup(a,4)[0],y+t*sup(a,4)[1],z) for a in np.linspace(0,2*math.pi,24,endpoint=False)])
    q.loft('qgn',R,crease=None)
    with q.rot('x',9,(0,-.3,.95)): q.rb('qgn',-.215,.215,-.255,-.15,.90,1.14,.045,3,puff={'f':.015},seg=3)
    for s in(-1,1):
        q.ext('lea' if 0 else 'qgn',[(-.26,.48),(-.02,.48),(-.04,.70),(-.10,.86),(-.13,1.12),(-.20,1.19),(-.36,1.19)],s*.262,s*.31) if s>0 else q.ext('qgn',[(-.26,.48),(-.02,.48),(-.04,.70),(-.10,.86),(-.13,1.12),(-.20,1.19),(-.36,1.19)],-.31,-.262)
        q.rb('qgn',*sorted((s*.255,s*.335)),-.27,.25,.42,.68,.035,3,puff={'t':.01},seg=3)
    q.col(-.33,.33,-.42,.30,0,1.2)
def greych():   # كرسي رمادي بظهر عالي منحني وذراعين من نفس القالب
    star();q.rb('bl2',-.25,.25,-.22,.27,.415,.50,.035,3,puff={'t':.015},seg=4);shell((.275,.235),'gle','gle',.40,((0,28,50,72,88,105),(1.24,1.22,1.02,.74,.69,.66)),rim='gle',th=.030,lean=.13,nz=13,na=31);q.rb('gle',-.20,.20,-.16,.16,.375,.42,.02,2);q.col(-.32,.32,-.36,.30,0,1.2)
def legtab(w,d,h,mat='oak',leg=.05,top=.035,shelf=None,ov=.012):
    q.rb(mat,-w/2,w/2,-d/2,d/2,h-top,h,.004,2);a,b=w/2-ov,d/2-ov
    for sx in(-1,1):
        for sy in(-1,1): q.rb(mat,*sorted((sx*a,sx*(a-leg))),*sorted((sy*b,sy*(b-leg))),0,h-top,.004,g='z')
    ap=.06
    for sy in(-1,1): q.box(mat,-a+leg,a-leg,*sorted((sy*(b-.008),sy*(b-.026))),h-top-ap,h-top,skip='tlr')
    for sx in(-1,1): q.box(mat,*sorted((sx*(a-.008),sx*(a-.026))),-b+leg,b-leg,h-top-ap,h-top,skip='tfk')
    if shelf: q.rb(mat,-a+.01,a-.01,-b+.01,b-.01,shelf,shelf+.022,.003)
    q.col(-w/2,w/2,-d/2,d/2,0,h)
def tissue(z=0):   # علبة مناديل طرية
    q.rb('atl' if 0 else 'wpl',-.105,.105,-.055,.055,z,z+.062,.016,2)
    for s in(1,-1):
        with q.at(0,0,0 if s>0 else 180): imgf('tis',-.095,.095,z+.006,z+.056,.0556)
    img('atl','tis',(-.09,-.042,z+.0626),(.09,-.042,z+.0626),(.09,.042,z+.0626),(-.09,.042,z+.0626));G=[]
    for i in range(9):
        t=i/8*2*math.pi;G.append([((.030+.028*v)*math.cos(t)*(1+.25*math.sin(3*t+v*2)),(.012+.026*v)*math.sin(t)*(1+.3*math.cos(2*t+v)),z+.060+.075*v*(1+.28*math.sin(2*t+.6))) for v in np.linspace(0,1,5)])
    G[-1]=G[0];q.grid('flw',G,crease=None);q.grid('flw',G,flip=True,crease=None)
def wave(L=.20):   # مقبض ذهبي متموج مجدول، يواجه +y
    for s in(1,-1): q.tube('brs',[(x,.016+.006*s*math.cos(x/L*2*math.pi*1.5),s*.013*math.sin(x/L*2*math.pi)*(1 if abs(x)<L*.46 else .4)) for x in np.linspace(-L/2,L/2,19)],[.0035 if k in(0,18) else .0058 for k in range(19)],7)
    for s in(-1,1): q.cyl_y=None;q.tube('brs',[(s*L*.49,0,0),(s*L*.49,.017,0)],.006,7);q.tube('brs',[(s*L*.49,.010,0),(s*L*.49,.024,0)],[.010,.007],8)
def chan(x0,x1,z0,z1,n,mat='vel',b=.022,bot=None):   # قنوات مخمل طولية تواجه +y
    w=(x1-x0)/n
    for i in range(n):
        a=x0+i*w;K=9;G=[];U=[]
        for k in range(K):
            t=k/(K-1);h=b*math.sin(math.pi*t)**.55;zb=z0 if bot is None else bot(a+w*t)
            col=[(zb-h*.05,0)]+[(zb+b*.9*(1-math.cos(p)),h*math.sin(p)) for p in np.linspace(.25,math.pi/2,4)]+[(z1,h)];G.append([(a+w*(1-t),y,z) for z,y in col]);U.append([((1-t)*.12,z) for z,y in col])
        G=[[(a+w*(1-k/(K-1)),0,0)]*0 or g for k,g in enumerate(G)]
        # حساب القاع حسب الموضع بعد القلب
        G=[];
        for k in range(K):
            t=1-k/(K-1);x=a+w*t;h=b*max(0,math.sin(math.pi*t))**.55;zb=z0 if bot is None else bot(a+w*min(max(t,.002),.998));G.append([(x,0,zb)]+[(x,h*math.sin(p),zb+b*.9*(1-math.cos(p))) for p in(.5,1.,math.pi/2)]+[(x,h,z1)])
        U=[[(1-k/(K-1))*.12]*5 for k in range(K)];U=[[(U[k][j],G[k][j][2]+i*.13) for j in range(5)] for k in range(K)];q.grid(mat,G,uv=U,crease=None)
def keyboard(w=.44,d=.14):
    q.rb('bkp',-w/2,w/2,-d/2,d/2,0,.014,.006,2);imgt('kb',-w/2+.008,w/2-.008,-d/2+.012,d/2-.012,.0146)
def mouse(): q.lathe('bkp',[(1,.0),(1.02,.006),(.97,.016),(.82,.026),(.55,.033),(.25,.0365),(0,.0375)],22,sx=.031,sy=.054,crease=None);q.rb('gry',-.003,.003,.018,.034,.030,.036,.002)
def monitor(w=.53,h=.31,scr=None,z=.12):   # الشاشة تواجه +y
    q.rb('bkp',-.12,.12,-.09,.09,0,.012,.005);q.rb('bkp',-.030,.030,-.045,-.020,.01,z+h*.55,.004)
    with q.rot('x',4,(0,0,z)):
        q.rb('bkp',-w/2,w/2,-.024,.008,z,z+h,.005,2);a=.014
        if scr: imgf(scr,-w/2+a,w/2-a,z+.024,z+h-a,.0088,'atg')
        else: q.quad('scn',(w/2-a,.0088,z+.024),(-w/2+a,.0088,z+.024),(-w/2+a,.0088,z+h-a),(w/2-a,.0088,z+h-a))
M['scn']=((.020,.022,.024),None,None,1,.09,0,0)
def papers(n='pp1',w=.21,d=.297,t=.012,seed=1):
    rr=np.random.default_rng(seed);k=max(1,int(t/.006))
    for i in range(k):
        with q.at(rr.normal()*.004,rr.normal()*.004,rr.normal()*2.0): q.box('pap',-w/2,w/2,-d/2,d/2,t*i/k,t*(i+1)/k-.0006,skip='b' if i<k-1 else 'b')
    imgt(n,-w/2,w/2,-d/2,d/2,t+.0004)
def candy(r=.055):   # صحن حلوى زجاج بغطاء
    q.lathe('gls',[(.0,.004),(r*.6,.0),(r*.62,.006),(r*.5,.014),(r*.95,.035),(r*1.05,.055),(r,.058)],20,crease=None);q.lathe('gls',[(r*1.08,.058),(r*1.0,.075),(r*.62,.098),(r*.16,.108),(r*.10,.116),(r*.22,.126),(0,.142)],20,crease=None);q.lathe('org',[(r*.45,.018),(r*.8,.035),(r*.82,.050),(0,.062)],14,crease=None)
def bottle(h=.20,r=.031):
    q.lathe('gl2',[(0,0),(r*.9,0),(r,.008),(r,h*.36)],16);q.lathe('gl2',[(r,h*.60),(r,h*.66),(r*.85,h*.76),(r*.42,h*.86),(r*.42,h*.89)],16,crease=None);n=16;t=np.linspace(0,2*math.pi,n+1);u0,v0,u1,v1=ATL['wat'][:4]
    q.grid('atl',[[(r*1.01*math.cos(a),r*1.01*math.sin(a),z) for z in(h*.36,h*.60)] for a in t],uv=[[(u0+(u1-u0)*i/n,v) for v in(v0,v1)] for i in range(n+1)]);q.cyl('wpl',0,0,h*.885,h,r*.47,14,b=.003)
def printer(w=.40,d=.34,h=.22,mat='wpl',adf=1):
    q.rb(mat,-w/2,w/2,-d/2,d/2,0,h,.014,2);q.box('dfd',-w/2+.05,w/2-.05,d/2-.002,d/2+.0006,h*.42,h*.62,skip='k');q.box('pap',-w/2+.08,w/2-.08,d/2-.08,d/2+.03,h*.44,h*.455);q.rb('bkp',w/2-.13,w/2-.01,d/2-.01,d/2+.018,h-.055,h-.005,.004);q.box('blu',w/2-.115,w/2-.045,d/2+.018,d/2+.0184,h-.045,h-.015,skip='k')
    if adf: q.rb(mat,-w/2+.01,w/2-.02,-d/2+.01,d/2-.03,h+.002,h+.055,.012,2);q.rb('gry',-w/2+.05,w/2-.10,-d/2+.05,d/2-.05,h+.055,h+.062,.003);q.box('pap',-w/2+.08,w/2-.13,-d/2+.06,d/2-.08,h+.062,h+.066)
def phone():
    with q.rot('x',-8): q.rb('bkp',-.085,.085,-.095,.095,.008,.036,.010,2);imgt('phk',-.018,.075,-.075,.055,.0366)
    q.loft('bkp',[[(-.052+.022*math.cos(t),y,z+.014*math.sin(t)) for t in np.linspace(0,6.283,10,endpoint=False)] for y,z in((-.10,.052),(-.095,.058),(-.05,.066),(.05,.070),(.095,.068),(.10,.062))],flip=True)
def standimg(n,w,h,frame=None,t=.012,lean=12,back='blk',mat='atl',b=.012):   # لوحة تتكئ للخلف وتواجه +y
    with q.rot('x',lean):
        if frame: q.rb(frame,-w/2-b,w/2+b,-t,.004,0,h+2*b,.003);imgf(n,-w/2,w/2,b,h+b,.0046,mat)
        else: q.box(back,-w/2,w/2,-t,0,0,h,skip='b');imgf(n,-w/2,w/2,0,h,.0006,mat)
# ================= غرفة السكرتير =================
q.tag='sec'
def roller():   # ستارة رول نازلة الثلث
    x0,x1=3.075-1.36,3.075+1.36;y=S0+.05;q.rb('wpl',x0-.02,x1+.02,S0,S0+.085,2.30,2.375,.012,2);q.tube('wpl',[(x0,y,2.335),(x1,y,2.335)],.030,12);
    c=3.075;E=[x0,c-hw+.05,c-.47,c-.29,c+.29,c+.47,c+hw-.05,x1]   # القماش يبين فاتح قدام الزجاج وغامق قدام الحديد
    for k,(a,b) in enumerate(zip(E,E[1:])): m='rol' if k%2 else 'rld';q.quad(m,(b,y,1.80),(a,y,1.80),(a,y,2.33),(b,y,2.33));q.quad('rld',(a,y-.001,1.80),(b,y-.001,1.80),(b,y-.001,2.33),(a,y-.001,2.33))
    q.rb('wpl',x0,x1,y-.010,y+.010,1.775,1.803,.006,2);q.tube('wpl',[(x0-.012,y+.02,2.33),(x0-.012,y+.02,1.05)],.0022,5)
roller()
def lowcab():   # دولاب منخفض: خشب وبابين كريمي بالوسط
    w=2.06;d=.42;h=.78;q.rb('secw',-w/2,w/2,0,d,h-.03,h,.003);q.box('secw',-w/2,w/2,.01,d-.03,.04,h-.03,skip='tk');q.box('blk',-w/2+.02,w/2-.02,.04,d-.06,0,.04,skip='tb');W=w/4
    for i in range(4): a=-w/2+W*i;q.rb('crm' if i in(1,2) else 'secw',a+.003,a+W-.003,d-.03,d-.012,.045,h-.034,.002,g='z');k=a+W-.05 if i%2==0 else a+.05;q.tube('slv',[(k,d-.012,h-.21),(k,d+.012,h-.21),(k,d+.012,h-.09),(k,d-.012,h-.09)],.0045,6)
    q.col(-w/2,w/2,0,d,0,h)
with q.at(1.70,S0+.014): lowcab()
def prunit():   # وحدة الطابعات: رفوف مفتوحة يسار وثلاث أدراج
    w=1.22;d=.44;h=.71;q.rb('secw',-w/2,w/2,0,d,h-.028,h,.003)
    for a,b in((-w/2+.01,-w/2+.028),(.06,.078),(w/2-.028,w/2-.01)): q.box('secw',a,b,.01,d-.012,.05,h-.028,skip='tb',g='z')
    q.box('secw',.078,w/2-.028,.01,.02,.05,h-.028,skip='tb');q.box('secw',.078,w/2-.028,.02,d-.02,.05,.068);[q.box('secw',.078,w/2-.028,.02,d-.02,z,z+.018) for z in(.27,.48)]
    for i in range(3): z=.055+i*.207;q.rb('crm',-w/2+.012,.056,d-.03,d-.010,z,z+.200,.002);q.tube('slv',[(-.34,d-.010,z+.13),(-.34,d+.014,z+.13),(-.20,d+.014,z+.13),(-.20,d-.010,z+.13)],.0055,7)
    q.box('secw',-w/2+.028,.06,.01,d-.03,.05,.055,skip='b')
    for sx in(-.56,.02,.56):
        for y in(.06,.38): q.cyl('blk',sx,y,0,.05,.022,10)
    for z,k in((.068,3),(.288,2),(.498,2)):   # ملفات مرتبة على الرفوف
        for i in range(k):
            with q.at(.20+i*.155,.21,0,z): papers(('pp1','pp2','pp3')[i%3],.14,.24,.03+.012*i,seed=i+k)
    q.col(-w/2,w/2,0,d,0,h)
with q.at(4.66,S0+.014):
    prunit()
    with q.at(.27,.21,0,.71): printer()
    with q.at(-.22,.21,0,.71): printer(.38,.28,.14,'bkp',0);q.box('pap',-.10,.10,-.115,-.11,.13,.30)
    with q.at(.53,.30,0,.71):
        with q.at(0,0,0): q.rb('bkp',-.045,.045,-.08,.08,0,.03,.008,2);q.rb('bkp',-.042,-.004,-.09,.09,.035,.062,.012,2)
def secdesk():   # السكرتير يجلس شرق المكتب ويواجه الغرب. الأصل: وسط المكتب، المحور الطويل y
    L,W,h=1.72,.78,.75;q.rb('secw',-W/2,W/2,-L/2,L/2,h-.045,h,.003,2,g='y');q.rb('secw',-W/2+.004,W/2-.004,L/2-.045,L/2-.002,0,h-.045,.003,g='z');q.rb('crm',-W/2+.02,W/2-.02,-L/2+.004,-L/2+.030,0,h-.045,.003);q.box('secw',-W/2+.10,-W/2+.118,-L/2+.03,L/2-.045,.30,h-.045,skip='tfk',g='y')
    q.rb('bkp',-.02,.17,-.62,-.20,.02,.42,.01);[q.box('gry',.171,.1715,-.58+i*.012,-.575+i*.012,.06,.36,skip='l') for i in range(28)]
    with q.at(.10,.47): q.lathe('mint2',[(0,0),(.105,0),(.115,.01),(.135,.31),(.140,.32),(.132,.32),(.112,.02),(0,.02)],22)
    with q.m(trm(0,0,h)):
        with q.at(-.12,-.22,-90-8): monitor(.48,.29,'scr',.10)
        with q.at(.17,-.12,-90): keyboard()
        with q.at(.20,.20,-90): mouse()
        with q.at(-.20,.52,0):   # صينية أوراق شبك 3 أدوار
            for i in range(3):
                z=.018+i*.075
                for a,b in(((-.115,-.16),(.115,-.16)),((.115,-.16),(.115,.16)),((.115,.16),(-.115,.16)),((-.115,.16),(-.115,-.16))): q.tube('slv',[(*a,z+.03),(*b,z+.03)],.0035,6);q.tube('slv',[(*a,z),(*b,z)],.0022,5)
                for u in np.linspace(-.115,.115,13): q.tube('slv',[(u,-.16,z+.03),(u,-.16,z),(u,.16,z),(u,.16,z+.03)],.0009,3,caps=False)
                for v in np.linspace(-.16,.16,15): q.tube('slv',[(-.115,v,z+.03),(-.115,v,z),(.115,v,z),(.115,v,z+.03)],.0009,3,caps=False)
                with q.at(0,0,0,z+.002): papers(('pp2','pp1','pp3')[i],.20,.285,.016,seed=20+i)
            for sx in(-1,1): q.tube('slv',rnd([(sx*.122,-.17,.004),(sx*.122,-.03,.262),(sx*.122,.03,.262),(sx*.122,.17,.004)],.03),.005,8);[q.tube('slv',[(sx*.122,s*.185,.005),(sx*.122,s*.15,.005)],.006,8) for s in(-1,1)]
        with q.at(.20,.58,-90-6): q.box('pap',-.15,.13,-.12,.10,0,.003,skip='b');q.box('fol',-.12,.12,-.155,.155,.003,.006,skip='b');imgt('fol',-.12,.12,-.155,.155,.0064)
        with q.at(-.26,-.52): q.lathe('mah',[(0,0),(.032,0),(.035,.095),(.031,.095),(.028,.01),(0,.01)],16);[q.tube(c,[(x*.4,y*.4,.012),(x,y,.15)],.0035,6) for c,x,y in(('blk',.02,.01),('red',-.015,.02),('blu',0,-.024),('blk',.022,-.012),('org',-.02,-.01))]
        with q.at(-.04,-.66,14): q.box('mah',-.075,.075,-.055,.055,0,.022);q.box('pap',-.062,.062,-.045,.045,.022,.034,skip='b')
        with q.at(-.27,-.74,-90+15): q.rb('gl2',-.10,.10,-.04,.04,0,.008,.003);standimg('pp2',.19,.27,lean=10,back='pap')
        with q.at(-.13,-.60,-100): q.cyl('slv',0,0,0,.008,.038,18);q.tube('slv',[(0,0,.008),(0,-.01,.08)],.006,8);q.quad('bkp',(.036,.006,.055),(-.036,.006,.055),(-.036,-.020,.205),(.036,-.020,.205));q.rb('gry',-.037,.037,-.024,-.012,.058,.20,.003)
        with q.at(-.06,.24): candy(.05)
        with q.at(-.27,.24): q.lathe('gl2',[(0,0),(.028,0),(.030,.01),(.030,.10),(.012,.118)],16);q.cyl('wpl',0,0,.118,.142,.012,12);q.tube('wpl',[(0,0,.142),(0,0,.165),(.030,0,.162)],.005,7)
        with q.at(-.28,.08,-90): q.box('mah',-.09,.09,-.05,.05,0,.014);q.box('pap',-.07,.07,-.035,.035,.014,.040,skip='b');q.tube('gld',rnd([(-.03,0,.03),(-.03,0,.065),(-.01,0,.065),(-.01,0,.03)],.01),.002,5)
    q.col(-W/2,W/2,-L/2,L/2,0,h)
with q.at(3.30,3.55): secdesk()
with q.at(4.27,3.47,96): exch(1.12)
for y in(2.55,4.13):
    with q.at(WX0+.016,y,-90): sofa()
with q.at(WX0+.36,3.34): legtab(.60,.50,.45,'secw',.045,.028);
with q.at(WX0+.33,3.31,0,.45): candy(.052)
def darktab():   # طاولة ماهوجني بقاعدة مزدوجة
    w,d,h=.62,.62,.50;q.slab('mah',rpoly([(-w/2,-d/2,.03),(w/2,-d/2,.03),(w/2,d/2,.03),(-w/2,d/2,.03)]),[(.03,h-.055),(.008,h-.045),(0,h-.032),(.004,h-.020),(0,h-.014),(.003,h-.004),(.010,h)],bot=True)
    for s in(-1,1): q.rb('mah',-.20,.20,*sorted((s*.10,s*.17)),.05,h-.05,.008);q.rb('mah',-.27,.27,*sorted((s*.085,s*.185)),0,.055,.014,2);q.rb('mah',-.24,.24,*sorted((s*.09,s*.18)),h-.085,h-.05,.006)
    q.rb('mah',-.17,.17,-.10,.10,.16,.30,.005);q.col(-w/2,w/2,-d/2,d/2,0,h)
with q.at(WX0+.35,5.02): darktab()
with q.at(WX0+.30,5.09,0,.50): q.lathe('wpl',[(0,.0),(.016,0),(.018,.006),(.030,.045),(.033,.052),(.030,.052),(.016,.010),(0,.008)],20,crease=None)
with q.at(WX1,4.35,90,.42): socket(2)
# ================= مكتب المشرف =================
q.tag='sup'
def seat3(x,y,a,f,*k):
    with q.at(x,y,a): f(*k)
YN=NM-.028
for x in(7.62,9.10,10.58): seat3(x,YN,180,sofa)
for x in(8.36,9.84):
    with q.at(x,NM-.40): legtab(.46,.50,.47)
with q.at(8.36,NM-.40,0,.47): tissue()
seat3(11.62,NM-.42,172,visch)
for y in(2.62,4.10): seat3(OX0+.028,y,-90,sofa)
with q.at(OX0+.42,3.36): legtab(.50,.46,.47)
with q.at(OX0+.42,3.36,90,.47): tissue()
for x in(7.78,9.34): seat3(x,S0+.028,0,sofa,2)
with q.at(8.30,2.42): legtab(1.10,.68,.45,'oak',.075,.035,shelf=.13)
def sidetab():   # طاولة جنبية: رخام أبيض وإطار أسود دورين
    w,d=.36,.46
    for z in(.10,.50): q.rb('mbl',-w/2+.008,w/2-.008,-d/2+.008,d/2-.008,z,z+.016,.002);[q.box('blk',*p,z-.012,z+.004) for p in((-w/2,w/2,-d/2,-d/2+.018),(-w/2,w/2,d/2-.018,d/2),(-w/2,-w/2+.018,-d/2+.018,d/2-.018),(w/2-.018,w/2,-d/2+.018,d/2-.018))]
    for sx in(-1,1):
        for sy in(-1,1): q.box('blk',*sorted((sx*w/2,sx*(w/2-.018))),*sorted((sy*d/2,sy*(d/2-.018))),0,.516)
    q.col(-w/2,w/2,-d/2,d/2,0,.52)
with q.at(10.335,S0+.32): sidetab()
seat3(10.02,2.28,-14,visch)
def tvst():   # شاشة على حامل متحرك فضي
    q.rb('bkp',-.62,.62,-.02,.018,1.00,1.72,.008,2);q.quad('scn',(.612,.0186,1.012),(-.612,.0186,1.012),(-.612,.0186,1.712),(.612,.0186,1.712));q.rb('blk',-.30,.30,-.055,-.02,1.15,1.52,.01);q.tube('slv',[(0,-.075,.30),(0,-.075,1.50)],.026,14)
    for s in(-1,1): q.tube('slv',rnd([(0,-.075,.42),(s*.10,-.07,.30),(s*.33,.16,.055)],.05),.014,8);q.tube('slv',rnd([(0,-.075,.42),(s*.10,-.09,.30),(s*.30,-.24,.055)],.05),.014,8);[q.tube('blk',[(x,y,.028),(x+.02,y,.028)],.028,12) for x,y in((s*.33-.01,.16),(s*.30-.01,-.24))]
    q.rb('slv',-.17,.17,-.13,.05,.30,.318,.006);q.rb('blk',-.12,.12,-.10,.02,.318,.36,.006);q.rb('slv',-.15,.15,-.12,.04,.74,.752,.005);q.col(-.34,.34,-.26,.18,0,1.75)
with q.at(OX0+.60,S0+.60,-45): tvst()
def drac():   # دراسينا بجذعين في أصيص أسود بحافة ذهبية
    q.lathe('pot',[(0,0),(.145,0),(.155,.01)]+[p for i in range(9) for p in((.158+.0065*i,.02+i*.028),(.163+.0065*i,.034+i*.028))]+[(.222,.285)],36,crease=45);q.lathe('gld',[(.222,.285),(.230,.292),(.232,.335),(.226,.345),(.214,.345),(.210,.33)],36,crease=45);q.lathe('pot',[(.222,.345),(.226,.365),(.224,.395)],36);q.lathe('gld',[(.226,.392),(.234,.398),(.236,.418),(.228,.428),(.212,.428),(.206,.40),(.206,.37)],36,crease=45);q.lathe('soi',[(.208,.385),(.10,.398),(0,.392)][::-1][::-1],24,crease=None) if 0 else q.lathe('soi',[(.207,.388),(.12,.398),(0,.394)],24,crease=None);rr=np.random.default_rng(3)
    for k in range(60): a,r=rr.uniform(0,6.28),.19*math.sqrt(rr.uniform(0,1));x,y=r*math.cos(a),r*math.sin(a);q.rb('soi',x-.013,x+.013,y-.008,y+.008,.392,.408+rr.uniform(0,.006),.004)
    def trunk(x,y,z1,r,sw):
        zs=np.linspace(.38,z1,26);q.tube('trk',[(x+sw*math.sin((z-.38)*2),y+sw*.5*(z-.38),z) for z in zs],[r*(1+.10*(i%2)-.12*i/26) for i in range(26)],11);return x+sw*math.sin((z1-.38)*2),y+sw*.5*(z1-.38)
    t1=trunk(-.035,.02,1.17,.030,.03);t2=trunk(.075,-.03,.80,.022,-.02)
    def leaf(p,a,L,up,w=.030,droop=1.0):
        c,s=math.cos(a),math.sin(a);n=9;G=[[],[],[]];X=0;Z=0;th=up
        for i in range(n):
            u=i/(n-1);ww=w*(math.sin(math.pi*min(1,.12+u*.88))**.7)*(1-.25*u);z0=p[2]+Z;ax=X
            for g,(o,dz) in zip(G,((-ww,.32*ww),(0,0),(ww,.32*ww))): g.append((p[0]+c*ax-s*o,p[1]+s*ax+c*o,z0+dz))
            X+=L/(n-1)*math.cos(th);Z+=L/(n-1)*math.sin(th);th-=droop*(.14+.26*u)
        q.grid('lef',G,crease=None);q.grid('lef',G,flip=True,crease=None)
    with q.d(.6):
        for (tx_,ty),z1,N,L0 in((t1,1.17,44,.50),(t2,.80,8,.20)):
            for i in range(N):
                u=i/N;leaf((tx_,ty,z1-.05+.13*u),i*2.399+rr.uniform(-.2,.2),L0*(1.08-.45*u)*rr.uniform(.85,1.1),.35+1.05*u+rr.uniform(-.1,.1),.034 if N>10 else .016,rr.uniform(.9,1.25))
    q.col(-.20,.20,-.20,.20,0,1.3)
with q.at(6.62,NM-.36): drac()
def flag():   # علم على سارية: القماش متدلي بثنيات
    q.lathe('chr',[(0,0),(.135,0),(.135,.012),(.05,.030),(.022,.040),(.018,.07)],28);q.cyl('chr',0,0,.06,2.12,.0125,12);q.lathe('chr',[(.0125,2.12),(.024,2.135),(.012,2.15),(.020,2.17),(.030,2.20),(.018,2.235),(0,2.285)],16,crease=None);n=56;K=22;G=[]
    for j in range(K):
        v=j/(K-1);z=2.05-1.52*v;R=.020+.105*v**.8;ring=[]
        for i in range(n): t=2*math.pi*i/n;f=1+.42*math.sin(7*t+1.5*v)*min(1,v*2.5)+.12*math.sin(3*t+2);ring.append((.012+.030*v+R*f*math.cos(t)*.95,.75*R*f*math.sin(t),z+(.055*math.cos(2*t+.5) if j==K-1 else 0)*1.0))
        G.append(ring)
    q.loft('flg',G[::-1],caps=False,flip=False,crease=None);b=G[-1];fr=[[(x*1.02,y*1.02,z-.052) for x,y,z in b],b];q.loft('pap',fr,caps=False,crease=None);q.loft('pap',fr,caps=False,flip=True,crease=None);q.poly('flg',[(x*.96,y*.96,z+.03) for x,y,z in G[-1]][::-1]);q.col(-.10,.14,-.12,.12,0,2.2)
with q.at(GX-.25,5.30,100): flag()
def oframe():   # إطار ذهبي مزخرف وحشوة زخرفية (بدل الصورة)، يواجه +y
    w,h=.48,.70;b=.062;ring=lambda i,y:[(sx*(w/2-i),y,sz*(h/2-i)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))];q.grid('gfr',[ring(0,0),ring(0,.016),ring(.010,.024),ring(.022,.016),ring(.034,.026),ring(.050,.018),ring(b,.008)],flip=False,crease=25);imgf('fri',-w/2+b,w/2-b,-h/2+b,h/2-b,.0075,'atg')
    P=[(x,z) for x in np.linspace(-w/2+.034,w/2-.034,13) for z in(-h/2+.033,h/2-.033)]+[(x,z) for z in np.linspace(-h/2+.034,h/2-.034,19)[1:-1] for x in(-w/2+.033,w/2-.033)]
    for i,(x,z) in enumerate(P):
        c=abs(abs(x)-(w/2-.034))<.03 and abs(abs(z)-(h/2-.034))<.03;r=.022 if c else .0125
        with q.at(x,.022,0,z):
            with q.rot('x',-90): q.lathe('gfr',[(r,-.004),(r*.9,.004),(r*.5,.0065),(r*.35,.004),(0,.008)],10 if c else 7,crease=None)
for o in(-.52,0,.52):
    with q.at(GX-.002,3.70+o,90,1.98): oframe()
def corbel(w,h,d,mat='wale'):   # كتف منحني: البروز على +y
    q.ext(mat,[(0,0)]+[(d*t,h*(1-(1-t**1.6)**.6) ) for t in np.linspace(.12,.86,8)]+[(d*.86,h*.86),(d,h*.90),(d,h),(0,h)],-w/2,w/2)
def credenza():   # الدولاب الخلفي: عمودين مخمل وأدراج خضراء، الظهر على y=0 والوجه +y
    d=.42
    for s in(-1,1):
        with q.at(s*1.05,0):
            q.rb('wale',-.215,.215,0,d-.03,0,.10,.006);q.box('grn',-.17,.17,.005,d-.075,.10,1.06,skip='tbf')
            with q.at(0,d-.076,0): chan(-.17,.17,.10,1.055,3)
            for t in(-1,1): q.rb('wale',*sorted((t*.17,t*.212)),0,d-.04,.10,1.055,.003,g='z')
            q.slab('walt',rpoly([(-.255,0,.0),(.255,0,.0),(.255,d+.035,.012),(-.255,d+.035,.012)],3),[(.022,1.050),(.012,1.058),(.004,1.072),(0,1.080),(0,1.108),(.005,1.114)],bot=True)
            for t in(-1,1):
                with q.at(t*.191,d-.040,0,.92): corbel(.040,.13,.055)
    q.rb('wale',-.84,.84,0,d-.05,0,.09,.004);q.box('wale',-.84,.84,.005,d-.06,.09,.80,skip='tb');q.rb('walt',-.84,.84,0,d-.005,.80,.845,.005,2)
    for i in range(4): a=-.834+.417*i;q.rb('grn',a+.003,a+.414,d-.062,d-.040,.11,.785,.003)
    for i in range(4):
        with q.at(-.834+.417*i+.208,d-.040,0,.70): wave(.19)
    q.col(-1.30,1.30,0,d+.03,0,1.1)
with q.at(GX-.004,3.70,90):
    credenza();z=1.114
    with q.at(1.05,.20,0,z):    # الدرع الذهبي في علبته (يمين الناظر من المكتب = شمال)
        q.rb('blk',-.16,.16,-.02,.17,0,.035,.004);q.rb('blk',-.16,.16,-.045,-.015,0,.33,.004)
        with q.rot('x',6): imgf('shd',-.135,.135,.045,.315,.012,'atg')
    with q.at(-1.05,.18,0,z): standimg('ce5',.24,.32,'gry',b=.014);q.rb('gry',-.13,.13,-.14,.02,0,.006,.002)
    z=.845
    with q.at(.62,.20,0,z): q.rb('blk',-.145,.145,-.04,.13,0,.032,.004);q.rb('blk',-.145,.145,-.06,-.03,0,.36,.004);imgf('pl1',-.125,.125,.045,.33,-.012,'atg');[q.box('gld',-.012,.012,-.030,-.024,zz,zz+.03) for zz in(.335,)]
    with q.at(.36,.10,0,z): standimg('ce1',.25,.36,'oak',lean=8,b=.018)
    with q.at(.16,.17,4,z): standimg('pl2',.17,.23,'blk',lean=10,b=.01,mat='atg')
    with q.at(.04,.07,0,z): standimg('ce2',.30,.215,lean=9)
    with q.at(-.30,.07,0,z): standimg('ce3',.30,.215,lean=9)
    with q.at(-.30,.17,-6,z): standimg('pl2',.15,.20,'mah',lean=12,b=.012,mat='atg')
    with q.at(-.50,.14,0,z): q.rb('mah',-.07,.07,-.03,.03,0,.02,.004);q.rb('gl2',-.068,.068,-.012,.012,.02,.30,.003);imgf('shk',-.062,.062,.03,.29,.0128,'atg')
    with q.at(-.68,.10,0,z): standimg('ce4',.20,.27,'blk',b=.01)
    with q.at(-.66,.23,0,z): standimg('pl3',.15,.20,'org',lean=14,b=.020,mat='atg');q.box('flg',-.1,.1,.006,.0065,.0,.0)
    with q.at(.60,.0): pass
seat3(12.03,3.62,90,exch,1.18)
# --- المكتب الكبير: الأصل وسط الحافة الخلفية (جهة كرسي المشرف)، +y للغرب باتجاه الزوار
def bigdesk():
    h=.77;O=rpoly([(1.38,.0,.02),(1.38,.56,.05),(1.03,.775,.05),(.985,.80,.02),(.985,.90,.055),(-.985,.90,.055),(-.985,.80,.02),(-1.03,.775,.05),(-1.38,.56,.05),(-1.38,.0,.02)],6)
    q.slab('walt',O,[(.022,h-.062),(.008,h-.058),(.004,h-.050),(.004,h-.034),(.0,h-.030),(0,h-.008),(.007,h)],bot=True,crease=40)
    B=rpoly([(.98,.36,.02),(1.18,.40,.12),(1.05,.74,.10),(.92,.86,.06),(-.92,.86,.06),(-1.05,.74,.10),(-1.18,.40,.12),(-.98,.36,.02)],6)
    q.slab('wale',B,[(0,0),(0,.070),(.006,.080),(.018,.084),(.022,.100),(.028,.104)],crease=40)
    for s in(-1,1):
        with q.at(s*.90,.725,0,.10): q.rb('wale',-.036,.036,-.05,.035,0,h-.16,.003,g='z')
        with q.at(s*.90,.76,0,h-.20): corbel(.072,.138,.075)
        q.rb('grn',*sorted((s*.335,s*.866)),.715,.742,.10,h-.062,.003);q.box('wale',*sorted((s*.335,s*.866)),.700,.715,.10,h-.062,skip='tbf')
        # جناح المخمل: قنوات قاعها مدرج بقوس
        a=A((s*.925,.735));b=A((s*1.335,.50));L=np.linalg.norm(b-a);ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        def f3(x,L=L): u=min(max(abs(x)/L,0),.9999)*3;k=int(u);t=u-k;return .115+.42*(k/3)**1.35+.15*(1-math.sqrt(max(0,1-t*t)))
        with q.m(trm(*a)@rotm('z',ang if s>0 else ang-180)): x0=0 if s>0 else -L;chan(x0,x0+L,.1,h-.062,3,b=.030,bot=f3);bk(L,f3,h-.062,x0)
        # وحدة أدراج تواجه المشرف (-y)
        x0,x1=sorted((s*.62,s*1.10));q.box('wale',x0,x1,.06,.60,.05,h-.062,skip='t',g='z')
        with q.at((x0+x1)/2,.06,180):
            w=(x1-x0)/2-.018
            for i,(z0,z1) in enumerate(((.555,.70),(.40,.545))):
                q.rb('grn',-w,w,0,.018,z0,z1,.003)
                with q.at(0,.018,0,(z0+z1)/2): wave(.18)
            if s>0: q.box('dfd',-w,w,-.0,.004,.08,.385,skip='b')
            else: q.rb('bkp',-w+.04,w-.10,-.02,.006,.07,.39,.006);[q.box('gry',-w+.06,w-.12,.006,.0066,.10+i*.012,.105+i*.012,skip='k') for i in range(20)]
    q.rb('wale',-.335,.335,.690,.752,.10,h-.062,.003,g='z')
    q.col(-1.33,1.33,.02,.86,0,h)
def bk(L,f,z1,x0=0): xs=np.linspace(x0,x0+L,25);q.poly('grn',[(x,-.002,f(x)+.004) for x in xs]+[(x0+L,-.002,z1),(x0,-.002,z1)]);q.poly('grn',([(x,-.006,f(x)+.004) for x in xs]+[(x0+L,-.006,z1),(x0,-.006,z1)])[::-1])
DX,DY=11.47,3.62
with q.at(DX,DY,90): bigdesk()
def wing():   # لسان الاجتماعات أمام المكتب: ينتهي بشكل مدور
    h=.62;w=.36;e=[(w*math.copysign(abs(math.cos(t))**.62,math.cos(t)),1.24+.24*abs(math.sin(t))**.62) for t in np.linspace(0,math.pi,17)];O=A([(-w,0),(w,0)]+[(x,y) for x,y in e])
    q.slab('walt',O,[(.020,h-.050),(.006,h-.046),(.002,h-.038),(.002,h-.026),(0,h-.022),(0,h-.007),(.006,h)],bot=True,crease=40)
    e=[(.30*math.copysign(abs(math.cos(t))**.7,math.cos(t)),1.10+.27*abs(math.sin(t))**.7) for t in np.linspace(0,math.pi,15)];q.slab('wale',A([(-.30,.74),(.30,.74)]+e),[(0,0),(0,.055),(.006,.064),(.018,.068),(.024,.085),(.030,.088)],crease=40)
    q.rb('wale',-.15,.15,1.10,1.17,.088,h-.05,.006,2,g='z');q.rb('wale',-.022,.022,0,1.10,.16,h-.05,.003);q.rb('wale',-.19,.19,1.07,1.20,h-.075,h-.05,.006);q.col(-.35,.35,0,1.46,0,h)
with q.at(DX-.86,DY,90):
    wing()
    with q.at(0,.42,0,.62):   # سلة ورد أبيض بحلقة ذهبية
        q.lathe('flw',[(0,0),(.085,0),(.095,.01),(.125,.085),(.128,.10),(.118,.10),(0,.085)],26);q.lathe('gld',[(.1285,.092),(.133,.096),(.133,.104),(.127,.108)],26);q.tube('gld',rnd([(-.125,0,.09),(-.145,0,.44),(.145,0,.44),(.125,0,.09)],.03),.004,7);rr=np.random.default_rng(8)
        def rose(x,y,z,r):
            for k,(n,o) in enumerate(((5,1.),(4,.72),(3,.45))):
                for i in range(n):
                    a=2*math.pi*i/n+k*.6;G=[]
                    for u in np.linspace(-1,1,5):
                        t=a+u*(math.pi/n)*1.25;G.append([(x+r*o*f*math.cos(t),y+r*o*f*math.sin(t),z+zz*r*(1.15-.12*abs(u)*2)) for f,zz in((.18,-.55),(.75,-.35),(.98,.15),(1.02 if k==0 else .85,.62))])
                    q.grid('flw',G,crease=None);q.grid('flw',G,flip=True,crease=None)
        with q.d(.7):
            for i in range(22): a=i*2.4;rd=.025+.150*math.sqrt(i/22);rose(rd*math.cos(a),rd*math.sin(a),.265-rd*.85+rr.uniform(-.012,.012),rr.uniform(.031,.042))
            for i in range(46):
                a=i*2.4+.8;L=rr.uniform(.12,.22);up=rr.uniform(.2,1.2);b=(.07*math.cos(a),.07*math.sin(a),.12);c=A((math.cos(a)*math.cos(up),math.sin(a)*math.cos(up),math.sin(up)));sd=A((-math.sin(a),math.cos(a),0));G=[[tuple(A(b)+c*L*u+sd*o*.024*math.sin(math.pi*min(1,u+.06))+A((0,0,.012*abs(o)-.05*u*u))) for u in np.linspace(0,1,6)] for o in(-1,0,1)];m='lf2' if i%3 else 'lef';q.grid(m,G,crease=None);q.grid(m,G,flip=True,crease=None)
            G=[[(-.02+o*.055*math.sin(math.pi*min(1,u+.05)),-.06-.02*abs(o),.14+.27*u) for u in np.linspace(0,1,7)] for o in(-1,0,1)];q.grid('lef',G,crease=None);q.grid('lef',G,flip=True,crease=None)
            for i in range(26): a=i*1.7;r=rr.uniform(.12,.175);q.lathe('flw' if i%4 else 'yel',[(0,-.007),(.007,0),(0,.007)],6,c=(r*math.cos(a),r*math.sin(a))) if 0 else None
        for i in range(24):
            a=i*2.1;r=rr.uniform(.115,.165);z=rr.uniform(.10,.20)
            with q.at(r*math.cos(a),r*math.sin(a),0,z): q.lathe('flw' if i%4 else 'yel',[(0,-.006),(.0065,0),(0,.007)],6)
    with q.at(.02,.78,6,.62): tissue()
    for x,y in((-.10,.98),(.10,.99)):
        with q.at(x,y,0,.62): bottle()
    with q.at(-.22,.80,0,.62): candy(.050)
# أغراض سطح المكتب (نفس إحداثيات المكتب: x+ شمال؟ بعد الدوران 90: +x محلي = +y شمال)
with q.at(DX,DY,90,.77):
    with q.at(-.10,.30):   # حصيرة خضراء وأوراق
        q.slab('mt2',rpoly([(-.36,-.21,.04),(.36,-.21,.04),(.36,.21,.04),(-.36,.21,.04)]),[(0,0),(0,.003)],top=False);O=rpoly([(-.36,-.21,.04),(.36,-.21,.04),(.36,.21,.04),(-.36,.21,.04)]);u0,v0,u1,v1=ATL['mat'][:4];imgt('mat',-.348,.348,-.198,.198,.0033);q.poly('mt2',[(x,y,.003) for x,y in O])
        for x,a,n in((-.22,4,'pp1'),(.03,-3,'pp3'),(.24,-5,'pp1')):
            with q.at(x,.0,180+a,.0035): papers(n,.21,.297,.006,seed=int(abs(x)*100))
        with q.at(.02,-.03,180,.010): mouse()
        with q.at(.24,-.01,178,.010): q.rb('nbk',-.075,.075,-.105,.105,0,.018,.004);q.box('pap',-.072,.077,-.102,.102,.003,.015,skip='tb');imgt('nbk',-.072,.072,-.102,.102,.0184)
    with q.at(-.02,.66):   # طقم مكتب ماهوجني بأعمدة ذهبية
        q.rb('mah',-.24,.24,-.075,.075,0,.018,.005);q.rb('red',-.11,.02,-.06,.05,.018,.0195,.0005)
        q.slab('mah',rpoly([(-.075,.052,.004),(.075,.052,.004),(.075,.064,.004),(-.075,.064,.004)]),[(0,.018),(0,.055)],top=False);q.poly('mah',[(x,.064,z) for x,z in [(-.075,.055)]+[(-.075*math.cos(t),.055+.034*math.sin(t)) for t in np.linspace(.0,math.pi,11)][1:-1]+[(.075,.055)]][::-1]);q.poly('mah',[(x,.052,z) for x,z in [(-.075,.055)]+[(-.075*math.cos(t),.055+.034*math.sin(t)) for t in np.linspace(.0,math.pi,11)][1:-1]+[(.075,.055)]]);t_=np.linspace(0,math.pi,11);q.grid('mah',[[(-.075*math.cos(t),.052,.055+.034*math.sin(t)),(-.075*math.cos(t),.064,.055+.034*math.sin(t))] for t in t_],flip=False,crease=None)
        for x in(-.088,.088): q.lathe('gld',[(0,.018),(.013,.018),(.013,.024),(.008,.028),(.010,.045),(.008,.062),(.013,.066),(.013,.074),(0,.080)],14,c=(x,.058))
        with q.at(-.15,-.005,2,.018): papers('pp2',.13,.09,.030,seed=5)
        with q.at(-.15,-.005,0,.048): [q.tube('gld',rnd([(x,.02,0),(x,.02,.022),(x+.018,.02,.022),(x+.018,.02,0)],.008),.0018,5) for x in(-.03,.015)]
        q.rb('gry',.03,.09,-.035,.015,.018,.030,.004);q.rb('gry',.035,.085,-.03,.01,.036,.044,.003);q.box('pap',.12,.21,-.05,.03,.018,.020,skip='b')
    with q.at(.31,.64): [q.box('oak',*p) for p in((-.075,.075,-.05,.05,0,.006),(-.075,.075,-.05,-.043,.006,.038),(-.075,.075,.043,.05,.006,.038),(-.075,-.068,-.043,.043,.006,.038),(.068,.075,-.043,.043,.006,.038))];[q.tube(c,[(-.06,y,.016+.004*i),(.055,y+.01,.018+.004*i)],.0045,7) for i,(c,y) in enumerate((('blu',-.02),('blk',.0),('blk',.018),('slv',-.03),('bkp',.028)))]
    with q.at(-.40,.62): candy(.055)
    with q.at(-.36,.76): bottle(.17,.027)
    with q.at(-.86,.46,180+28): monitor(.54,.32)
    with q.at(-.70,.20,180+20): keyboard(.45,.15)
    with q.at(-1.12,.22,180+30): q.rb('gl2',-.08,.08,-.035,.035,0,.006,.002);standimg('cal',.15,.245,lean=6,back='pap')
    with q.at(-1.00,.10,200): tissue()
    with q.at(-1.12,.38,30): q.rb('blk',-.025,.025,-.075,.075,0,.012,.003);q.rb('blk',-.022,.022,-.07,.075,.03,.052,.006)
M['rld']=((.27,.24,.20),None,None,1,.85,0,0);M['mt2']=((.155,.215,.135),None,None,1,.7,0,0);M['nbk']=((.075,.078,.085),None,None,1,.8,0,0);M['fol']=((.02,.30,.10),None,None,1,.4,0,0)
def retcab():   # الجناح الجانبي: سطح جوز، جانب مخمل، رف مفتوح وأدراج؛ الوجه +y (شمال)
    w,d,h=1.18,.52,.75;q.rb('walt',-w/2-.02,w/2,-.01,d+.02,h-.045,h,.006,2);q.rb('wale',-w/2,w/2-.02,.02,d-.03,0,.09,.004);q.box('wale',-w/2,w/2-.02,.005,d-.02,.09,h-.045,skip='tbf')
    with q.at(w/2-.02,d-.02,0): chan(-.34,-.02,.09,h-.048,3)
    a,b=-w/2+.02,w/2-.38;q.box('wale',a-.02,a,d-.035,d,.09,h-.045,skip='tb',g='z');q.box('wale',b,b+.022,d-.035,d,.09,h-.045,skip='tb',g='z');q.box('wale',a,b,.05,d,.40,.42);q.quad('dfd',(b,.06,.42),(a,.06,.42),(a,.06,h-.045),(b,.06,h-.045));[q.quad('wale',(x,.06 if s>0 else d-.03,.42),(x,d-.03 if s>0 else .06,.42),(x,d-.03 if s>0 else .06,h-.045),(x,.06 if s>0 else d-.03,h-.045)) for x,s in((a+.001,1),(b-.001,-1))]
    q.rb('grn',a+.003,b-.003,d-.024,d-.004,.095,.395,.003)
    with q.at((a+b)/2,d-.004,0,.31): wave(.20)
    for i,(c,hh,r) in enumerate((('org',.10,.024),('gls',.12,.022),('gld',.09,.020),('gls',.10,.026),('red',.11,.018),('gls',.085,.028),('bkp',.13,.020))): q.rb(c,*(lambda x:(x-r,x+r))(a+.07+i*.092),d-.16-r+(i%2)*.05,d-.16+r+(i%2)*.05,.42,.42+hh*.72,.005);q.cyl('gld' if i%2 else 'bkp',a+.07+i*.092,d-.16+(i%2)*.05,.42+hh*.72,.42+hh,r*.42,10,b=.002)
    q.col(-w/2,w/2,0,d,0,h)
with q.at(12.10,1.70,0):
    retcab()
    with q.at(-.26,.23,0,.75): printer(.38,.32,.19,'wpl',0)
    with q.at(.12,.27,8,.75): phone()
    with q.at(.02,.40,0,.75): q.rb('oak',-.03,.03,-.03,.03,0,.075,.003)
    for x,n,s,t in((.33,'pp2',31,.055),(.49,'pp1',32,.075)):
        with q.at(x-.02,.25,3 if x<.4 else -4,.75): papers(n,.15 if x>.4 else .16,.24,t,seed=s)
def pbin():   # سلة بدواسة رمادي وأبيض
    q.rb('bin',-.125,.125,-.15,.15,.02,.40,.03,3);q.rb('gry',-.130,.130,-.155,.155,.395,.47,.035,3,puff={'t':.012},seg=3);q.rb('gry',-.12,.12,-.145,.145,0,.03,.01);q.rb('gry',-.05,.05,.14,.20,.03,.045,.006)
with q.at(11.60,4.05,90): pbin()
def pict(n,w,h,b=.028,mat='wpl',t=.022): q.rb(mat,-w/2,w/2,0,t,-h/2,h/2,.004);imgf(n,-w/2+.012,w/2-.012,-h/2+.012,h/2-.012,t+.0006,'atl')
for x,n,w,h,z in((6.70,'mosq',.60,.55,1.72),(8.42,'kis',.60,.86,1.72),(10.25,'har',.74,.565,1.72)):
    with q.at(x,NM-.012,180,z): pict(n,w,h)
with q.at((PX0+PX1)/2-.05,PY+.012,0,1.66): pict('dome',.56,.62,mat='gfr' if 0 else 'swp')
with q.at(PX0+.22,PY+.10,0):   # كاميرا على حامل
    q.cyl('blk',0,0,0,.012,.075,20,b=.003);q.cyl('blk',0,0,.012,1.22,.007,8);q.rb('bkp',-.045,.045,-.012,.022,1.225,1.262,.009,2)
    with q.rot('x',-90,(0,.022,1.243)): q.cyl('blk',0,.022,1.243,1.248,.010,12)
for y in(5.12,5.24):
    with q.at(OX0+.012,y,-90,1.12): switch()
with q.at(OX0+.012,1.62,-90,1.12): switch();q.box('wpl',-.03,.03,.014,.0146,-.012,.012) if 0 else None
with q.at(8.40,NM-.012,180,1.18): switch()
def vblind(x0,x1,z0,z1,n,op,y,dirn=1):   # ستارة شرائح طولية
    w=.089
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n;a=math.radians(op+7*math.sin(i*1.9));c,s=math.cos(a)*w/2,math.sin(a)*w/2;G=[]
        for k in range(5): u=k/2-1;G.append([(x+u*c-(1-u*u)*.006*math.sin(a),y+u*s+(1-u*u)*.006,z) for z in(z0,z1)])
        q.grid('blb',G,crease=None,flip=True);q.grid('blb',G,crease=None);q.box('wpl',x-.004,x+.004,y-.004,y+.004,z0-.012,z0,skip='t')
    q.rb('wpl',min(x0,x1)-.02,max(x0,x1)+.02,y-.022,y+.022,z1,z1+.035,.005)
yb=S0+.085
vblind(8.325-1.40,8.325-1.12,.62,2.32,9,68,yb);vblind(8.325+1.12,8.325+1.40,.62,2.32,9,68,yb);q.rb('wpl',8.325-1.42,8.325+1.42,yb-.022,yb+.022,2.32,2.355,.005)
# ================= غرفة الاجتماعات =================
q.tag='mtg'
TX,TY=17.05,3.45
def bigtab():   # طاولة ماهوجني طويلة منتفخة الجوانب، المحور x
    L,W0,W1,h=4.6,.56,.74,.755;f=lambda x:W1-(W1-W0)*(abs(x)/(L/2))**2;xs=np.linspace(-L/2+.02,L/2-.02,25);O=A([(x,-f(x)) for x in xs]+[(L/2,-W0+.05),(L/2,W0-.05)]+[(x,f(x)) for x in xs[::-1]]+[(-L/2,W0-.05),(-L/2,-W0+.05)])
    q.slab('mah',O,[(.045,h-.085),(.045,h-.052),(.012,h-.046),(.0,h-.036),(.0,h-.012),(.010,h)],bot=True,crease=40)
    for x in(-1.72,-.02,1.68):
        for s in(-1,1): q.rb('mah',x-.045,x+.045,*sorted((s*.20,s*.47)),0,h-.085,.006,2);q.rb('mah',x-.055,x+.055,*sorted((s*.16,s*.52)),h-.125,h-.085,.004)
        q.box('mah',x-.02,x+.02,-.20,.20,.12,h-.085,skip='tfk')
    q.rb('mah',-1.70,1.66,-.018,.018,.30,h-.09,.003)
    for x in(-1.70,-.57,.57,1.70):
        for s in(-1,1): e=f(x);y0,y1=sorted((s*(e-.075),s*(e-.075-.33)));q.box('lpd',x-.235,x+.235,y0,y1,h,h+.0022,skip='b')
    for x in(-1.13,0,1.13): q.box('jnt',x-.0015,x+.0015,-f(x)+.012,f(x)-.012,h,h+.0006,skip='b')
    for x in(-.85,.85): [q.box('ltg',a,b,c,d,h,h+.0008,skip='b') for a,b,c,d in((x-.24,x+.24,-.052,-.049),(x-.24,x+.24,.049,.052),(x-.24,x-.237,-.049,.049),(x+.237,x+.24,-.049,.049))]
    for x in(-1.42,-.86,-.28,.28,.86,1.42):
        for s in(-1,1): q.lathe('wpl',[(.034,h),(.033,h+.004),(.012,h+.005),(.010,h+.001),(0,h+.001)],18,c=(x,s*.155));q.cyl('dfd',x,s*.155,h+.0011,h+.0014,.010,10,bot=False)
    with q.at(-1.98,.0,-88,h): papers('pp1',.21,.297,.004)
    q.col(-L/2,L/2,-W1+.05,W1-.05,0,h)
M['lpd']=((.030,.033,.038),None,'lea_n',.10,.5,0,.3)
with q.at(TX,TY): bigtab()
for x in(-1.70,-.57,.57,1.70):
    seat3(TX+x,TY-1.12,(4*x)%7-3,exch,1.12);seat3(TX+x,TY+1.12,180+(5*x)%8-4,exch,1.12)
seat3(TX-2.74,TY+.02,-90,wingch);seat3(TX+2.78,TY-.10,90+14,greych);seat3(MX1-.52,1.55,75,exch,1.12)
vblind(16.01-1.34,16.01+1.34,.66,2.32,34,13,S0+.10)
def fridge(): q.rb('wpl',-.24,.24,0,.46,.03,.82,.014,2);q.rb('wpl',-.24,.24,.462,.50,.035,.815,.012,2);q.rb('slv',.17,.20,.50,.525,.52,.72,.006);[q.cyl('blk',x,y,0,.03,.02,8) for x in(-.2,.2) for y in(.05,.42)];q.col(-.24,.24,0,.5,0,.82)
with q.at(MX0+.36,S0+.03):
    fridge()
    with q.at(.02,.22,0,.82): q.cyl('mah',0,0,0,.02,.045,18,b=.003);q.lathe('gld',[(0,.02),(.018,.024),(.012,.05),(.028,.075),(.038,.10),(.022,.135),(.028,.15),(0,.19)],18,crease=None)
for x in(17.6,): 
    with q.at(x,NM,180,.32): socket(2)
with q.at(MX1,3.6,90,.32): socket(2)
# ================= الدرف (تتحرك في الموقع) =================
LEAF={}
def leaf(k,fn):
    global q
    o=q;q=Q();q.GR=o.GR;q.tag=k;fn();LEAF[k]=q;q=o
def tubeh(x,z,s,L=.42): q.tube('chr',rnd([(x,0,z-L/2+.03),(x,s*.050,z-L/2+.03),(x,s*.050,z-L/2),(x,s*.050,z+L/2),(x,s*.050,z+L/2-.03),(x,0,z+L/2-.03)],.004),.0135,12)
def gleaf(w,h,mat,sgn=1):   # الدرفة من x=0 (المفصل) إلى w، وسط السماكة y=0
    t=.005;W=w;uv=lambda a,b:(a,b)
    for y,s in((t,1),(-t,-1)):
        P=[(W,y,.008),(0,y,.008),(0,y,h),(W,y,h)] if s>0 else [(0,y,.008),(W,y,.008),(W,y,h),(0,y,h)];q.quad(mat,*P,uv=((W,0,0,h/2) if s>0 else (0,0,W,h/2)))
    q.box('gledge',0,W,-t,t,.008,h,skip='fk')
    for z0,z1 in((.0,.055),(h-.055,h)): q.rb('slv',.0,.165,-.013,.013,z0+.004,z1,.003)
    q.rb('slv',W-.075,W+.0,-.014,.014,.96,1.12,.004)
    for s in(-1,1): tubeh(W-.13,1.05,s);q.tube('chr',[(W-.036,s*.014,1.04),(W-.036,s*.022,1.04)],.012,12)
leaf('gsup',lambda:gleaf(.985,2.10,'frs'));leaf('gmtg',lambda:gleaf(.93,2.12,'mnd'))

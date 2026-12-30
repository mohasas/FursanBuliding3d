# الدور الأرضي من الداخل (النسخة السابعة): الممر والاستقبالات والغرف والأدراج، وتحت الساحات الكراج والمسرح والمصلى
# يشتغل داخل نفس مساحة build7 (يستعمل Geo و Fr و wall و fbox ...). توزيع الغرف مبني على ترتيب المقاطع وعلى نوافذ الواجهة، والمقاسات تقديرية
D7='D:/Downloads/Fursan_School/v8';UVA=json.load(open(D7+'/tex/atlas.json',encoding='utf8'));Ri=random.Random(77)
MI=dict(
 wmar=((.90,.905,.905),.10,'ct:wmar:2.4'),wmarw=((.90,.905,.90),.14,'ct:wmarw:2.4'),gmar=((.055,.135,.11),.10,'ct:gmar:2.4'),bmar=((.87,.78,.68),.16,'ct:bmar:2.4'),medal=((.45,.45,.45),.10,'cs:medal:4.0'),
 lam=((.62,.56,.49),.35,'ct:lam:2.2'),wpap=((.74,.74,.73),.6,'ct:wpap:2.0'),carp=((.47,.53,.60),.95,'ct:carp:1.7'),carr=((.52,.10,.10),.95,'ct:carr:1.6'),
 iwall=((.90,.90,.895),.75,'plain'),iceil=((.90,.90,.89),.9,'ceil'),gyp=((.92,.92,.915),.85,'plain'),cgr=((.70,.71,.735),.75,'plain'),cbei=((.70,.575,.39),.65,'plain'),pbl=((.80,.835,.86),.75,'plain'),
 ptile=((.86,.855,.83),.13,'ftile'),dkd=((.165,.17,.185),.42,'plain'),dkf=((.115,.12,.13),.42,'plain'),grd=((.66,.665,.67),.45,'plain'),mah=((.40,.135,.07),.30,'wood'),mahd=((.24,.075,.04),.30,'plain'),
 pouf=((.185,.022,.070),.38,'plain'),poufd=((.22,.035,.09),.45,'plain'),steelp=((.70,.71,.72),.30,'plain',.55),chrome=((.80,.81,.82),.14,'plain',.9),mirr=((.86,.88,.88),.02,'plain',1.0),
 blkm=((.035,.036,.04),.07,'plain'),blkt=((.04,.042,.046),.14,'gwall'),terz=((.44,.45,.47),.22,'gfloor'),terw=((.40,.41,.435),.25,'gtile'),
 epox=((.50,.515,.525),.16,'epox'),gwl=((.86,.86,.85),.8,'plain'),yelc=((.95,.62,.05),.5,'plain'),ylin=((.93,.78,.10),.5,'plain'),duct=((.62,.635,.64),.38,'plain',.6),pipr=((.45,.10,.07),.5,'plain'),pipw=((.84,.83,.80),.5,'plain'),slab=((.80,.80,.79),.9,'plain'),curbt=((.60,.56,.48),.8,'ftile'),
 wdp=((.47,.315,.205),.35,'wood'),wdl=((.61,.485,.385),.4,'wood'),wdd=((.20,.10,.065),.3,'wood'),leat=((.45,.21,.11),.4,'plain'),leatd=((.30,.13,.07),.45,'plain'),dgw=((.15,.19,.155),.4,'plain'),
 btab=((.05,.19,.66),.25,'plain'),purc=((.42,.05,.25),.4,'plain'),redc=((.66,.05,.07),.4,'plain'),teal=((.10,.45,.47),.35,'plain'),wtop=((.93,.93,.92),.22,'plain'),blk2=((.055,.055,.06),.5,'plain'),
 sofb=((.07,.23,.40),.7,'plain'),sofo=((.76,.27,.07),.7,'plain'),sofr=((.52,.05,.07),.7,'plain'),sofg=((.22,.23,.25),.7,'plain'),sofl=((.50,.58,.10),.7,'plain'),blin=((.36,.58,.66),.7,'plain'),blin2=((.27,.47,.55),.7,'plain'),shad=((.90,.76,.52),.8,'plain'),
 sweep=((.60,.60,.585),.72,'plain'),paver=((.50,.40,.30),.85,'ftile'),acw=((.88,.88,.87),.35,'plain'),cloth=((.90,.90,.885),.8,'plain'),purcl=((.21,.035,.18),.8,'plain'),lat=((.115,.06,.04),.4,'plain'),gwood=((.74,.49,.22),.35,'wood'),glowp=((1,.80,.48),.4,'plain'),lampo=((1,.70,.32),.3,'plain'),brass=((.72,.52,.20),.25,'plain',.8),lampg=((.80,.90,1),.3,'plain'),
 frostg=((.80,.87,.85),.35,'plain'),ivor=((.84,.80,.70),.5,'plain'),greench=((.33,.45,.24),.6,'plain'),plgr=((.13,.27,.08),.5,'plain'),plgr2=((.25,.40,.12),.5,'plain'),pott=((.70,.27,.10),.6,'plain'),soil=((.16,.10,.07),.95,'plain'),
 cwhi=((.90,.90,.90),.16,'plain'),cblk=((.03,.03,.035),.12,'plain'),cgry=((.33,.34,.36),.18,'plain',.4),csil=((.68,.69,.70),.18,'plain',.4),cblu=((.04,.24,.50),.16,'plain',.2),cred=((.55,.03,.04),.16,'plain'),cbus=((.96,.60,.04),.25,'plain'),cgls=((.025,.03,.035),.05,'plain'),tyre=((.035,.035,.037),.85,'plain'),tlr=((.60,.02,.02),.2,'plain'),hlg=((.92,.93,.95),.1,'plain'),
 redm=((.70,.05,.04),.35,'plain'),curt=((.36,.025,.06),.8,'plain'),gshade=((.10,.42,.20),.7,'plain'),bedw=((.88,.90,.93),.7,'plain'),oxy=((.80,.83,.85),.35,'plain'),sblue=((.30,.60,.78),.5,'plain'),cardb=((.62,.45,.28),.85,'plain'),gener=((.16,.30,.42),.45,'plain'),atl=((.6,.5,.6),.45,'atlas'))
MAT.update(MI)
def ctmat(n):
    d=MAT[n];rgb,ro,kind=d[:3]
    if not(kind.startswith(('ct:','cs:')) or kind in('atlas','epox')):
        m=mkmat(n);E={'glowp':3.0,'lampo':14,'lampg':8}.get(n)
        if E: b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(*lin(rgb),1);b.inputs['Emission Strength'].default_value=E
        return m
    m=bpy.data.materials.new('FV_'+n);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;p=next(x for x in N if x.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=ro;m.diffuse_color=(*lin(rgb),1);p.inputs['Base Color'].default_value=(*lin(rgb),1)
    if kind=='epox': return m
    f='atlas' if kind=='atlas' else kind.split(':')[1];t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D7+'/tex/'+f+'.png',check_existing=True);L.new(t.outputs[0],p.inputs['Base Color'])
    if kind=='atlas': u=N.new('ShaderNodeUVMap');u.uv_map='tx';L.new(u.outputs[0],t.inputs[0]);return m
    sz=float(kind.split(':')[2]);g=N.new('ShaderNodeNewGeometry');oc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(oc.outputs['Object'],sp.inputs[0]);sn=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['True Normal'],sn.inputs[0])
    def mth(op,a,b=None):
        x=N.new('ShaderNodeMath');x.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L.new(v,x.inputs[i])
        return x.outputs[0]
    if kind[1]=='s':
        gx=[29.9,53.0,76.1];x=sp.outputs[0];k1=mth('GREATER_THAN',x,41.0);k2=mth('GREATER_THAN',x,64.0);c=mth('ADD',mth('ADD',gx[0],mth('MULTIPLY',k1,gx[1]-gx[0])),mth('MULTIPLY',k2,gx[2]-gx[1]));u=mth('ADD',mth('DIVIDE',mth('SUBTRACT',x,c),sz),.5);v=mth('ADD',mth('DIVIDE',mth('SUBTRACT',sp.outputs[1],8.15),sz),.5)
    else:
        isx=mth('GREATER_THAN',mth('ABSOLUTE',sn.outputs[0]),.6);isz=mth('GREATER_THAN',mth('ABSOLUTE',sn.outputs[2]),.6);u=mth('DIVIDE',mth('ADD',mth('MULTIPLY',sp.outputs[1],isx),mth('MULTIPLY',sp.outputs[0],mth('SUBTRACT',1,isx))),sz);v=mth('DIVIDE',mth('ADD',mth('MULTIPLY',sp.outputs[1],isz),mth('MULTIPLY',sp.outputs[2],mth('SUBTRACT',1,isz))),sz)
    cx=N.new('ShaderNodeCombineXYZ');L.new(u,cx.inputs[0]);L.new(v,cx.inputs[1]);L.new(cx.outputs[0],t.inputs[0]);return m
for n in MI: M[n]=ctmat(n)
class G7(Geo):
    def __init__(s): Geo.__init__(s);s.uv={}
    def tex(s,mt,pts,uv): s.uv[len(s.f)]=uv;s.poly(mt,pts)
    def tomesh(s,name):
        me=Geo.tomesh(s,name)
        if s.uv:
            l=me.uv_layers.new(name='tx').data
            for i,u in s.uv.items():
                b=me.polygons[i].loop_start
                for k,c in enumerate(u): l[b+k].uv=c
        return me
K8=1.25;ATD=0
WG={'C':G7(),'D':G7()};FG={'C':G7(),'D':G7()};IBX={'C':[],'D':[]};LMP=[];DOORS=[];ZN='C';FZ=.76;GZ=.76;q=FG['C'];w_=WG['C']
def zone7(z):
    global ZN,q,w_
    ZN=z;q=FG[z];w_=WG[z]
def col(x0,x1,y0,y1,z0,z1): IBX[ZN].append([round(v,3) for v in(min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1),z0,z1)])
from mathutils.bvhtree import BVHTree
FLIPS={}
def orient(t,nm):
    if not t.f or len(t.f)>6000 or nm=='curvesh': return
    T_=BVHTree.FromPolygons([V(v) for v in t.v],t.f,epsilon=0.0);n=0
    dirs=[(math.sin(a)*b,math.cos(a)*b) for b in(.12,.45,.9) for a in(.3,2.5,4.6)]
    for i,f in enumerate(t.f):
        P=[V(t.v[j]) for j in f];N=V((0,0,0))
        for k in range(len(P)): u,v=P[k],P[(k+1)%len(P)];N+=V(((u.y-v.y)*(u.z+v.z),(u.z-v.z)*(u.x+v.x),(u.x-v.x)*(u.y+v.y)))
        if N.length<1e-10: continue
        N.normalize();A=N.orthogonal().normalized();B=N.cross(A);c=P[0]*.36+P[1]*.33+P[2]*.31;o=[0,0]
        for s_,sg in enumerate((1,-1)):
            for a,b in dirs:
                d=(N*sg+A*a+B*b).normalized();p=c+d*6e-4;h=0
                while h<40:
                    r=T_.ray_cast(p,d)
                    if r[0] is None: break
                    h+=1;p=r[0]+d*6e-4
                o[s_]+=h%2
        if o[0]>=7 and o[1]<=2:
            t.f[i]=tuple(f[::-1]);n+=1
            if i in t.uv: t.uv[i]=t.uv[i][::-1]
    if n: e=FLIPS.setdefault(nm,[0,0]);e[0]+=n;e[1]+=len(t.f)
def AT(x,y,deg,fn,*a,z=None,c=0,**k):   # القطعة الخارجية تنقسم على K8 لأن الموقع يوسّع الطول والعرض   # ظهر القطعة على الجدار ووجهها +y ثم تدور. c=1 يضيف صندوق تصادم
    global q,ATD
    z=(FZ if ZN=='C' else GZ) if z is None else z;old=q;q=G7();ATD+=1;fn(*a,**k);ATD-=1;t=q;q=old;ATD or orient(t,getattr(fn,'__name__','?'));sk=1/K8 if ATD==0 else 1;co,s=math.cos(math.radians(deg))*sk,math.sin(math.radians(deg))*sk;P=[(x+v[0]*co-v[1]*s,y+v[0]*s+v[1]*co,z+v[2]) for v in t.v];b0=len(q.v);q.v+=P
    for i,(f,mi,sm) in enumerate(zip(t.f,t.m,t.sm)):
        if i in t.uv: q.uv[len(q.f)]=t.uv[i]
        q.f.append(tuple(b0+j for j in f));q.m.append(q.mi(t.names[mi]));q.sm.append(sm)
    if c and P: X,Y,Z_=zip(*P);col(min(X)+.03,max(X)-.03,min(Y)+.03,max(Y)-.03,min(Z_),max(Z_))
def cy(mt,a,b,r,r2=None,n=10,cap=True): q.cyl(mt,a,b,r,r2,n,cap)
def tube(mt,P,r,n=8):
    for a,b in zip(P,P[1:]): q.cyl(mt,a,b,r,None,n,False)
def pic(k,cx,y,z0,w=None,h=None,fr=None,ft=.02):   # لوحة من الأطلس ووجهها +y
    u0,v0,u1,v1,W,H=UVA[k];w=w or W;h=h or H;q.tex('atl',[(cx+w/2,y,z0),(cx-w/2,y,z0),(cx-w/2,y,z0+h),(cx+w/2,y,z0+h)],[(u0,1-v1),(u1,1-v1),(u1,1-v0),(u0,1-v0)])
    if fr:
        for e in((cx-w/2-.03,cx-w/2,z0-.03,z0+h+.03),(cx+w/2,cx+w/2+.03,z0-.03,z0+h+.03),(cx-w/2,cx+w/2,z0-.03,z0),(cx-w/2,cx+w/2,z0+h,z0+h+.03)): bx(fr,e[0],e[1],max(0,y-.02),y+ft,e[2],e[3])
def fpic(k,x,y,z,w,h,deg):   # ملصق على الأرض
    u0,v0,u1,v1,_,_=UVA[k];c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg));q.tex('atl',[(x+a*c-b*s,y+a*s+b*c,z) for a,b in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))],[(u0,1-v1),(u1,1-v1),(u1,1-v0),(u0,1-v0)])
SF={'S':lambda x0,x1,y0,y1,z:Fr((0,y0,z),(1,0,0),(0,1,0)),'N':lambda x0,x1,y0,y1,z:Fr((0,y1,z),(1,0,0),(0,-1,0)),'W':lambda x0,x1,y0,y1,z:Fr((x0,0,z),(0,1,0),(1,0,0)),'E':lambda x0,x1,y0,y1,z:Fr((x1,0,z),(0,1,0),(-1,0,0))}
def wcol(F,u0,u1,z0,z1,holes,t=.14):   # تصادم الجدار ما عدا فتحات الأبواب
    ds=sorted((u-w/2,u+w/2,z+h) for u,z,w,h in holes);a=u0;S_=[]
    for d0,d1,top in ds: S_.append((a,d0,z0,z1));S_.append((d0,d1,top,z1));a=d1
    S_.append((a,u1,z0,z1))
    for s0,s1,b0,b1 in S_:
        if s1-s0>.02 and b1-b0>.02: p=F.p(s0,0,b0);r=F.p(s1,-t,b1);col(p.x,r.x,p.y,r.y,p.z,r.z)
def iwallf(F,mt,u0,u1,z0,z1,doors=(),wins=(),t=.14): wall(w_,F,mt,u0,u1,z0,z1,[(u,z,w,h,'hole') for u,z,w,h in list(doors)+list(wins)]);wcol(F,u0,u1,z0+F.O.z*0,z1,doors,t)
def flr(mt,x0,x1,y0,y1,z): w_.poly(mt,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)])
def cei(mt,x0,x1,y0,y1,z): w_.poly(mt,[(x0,y0,z),(x0,y1,z),(x1,y1,z),(x1,y0,z)])
def room(x0,x1,y0,y1,z,h,wm,fm='ptile',cm='iceil',D=(),W=(),no='',sk='ivor'):
    # D أبواب: (جهة,موضع,عرض[,ارتفاع]) ، W نوافذ: (جهة,موضع,عرض,z,ارتفاع)
    flr(fm,x0,x1,y0,y1,z);cei(cm,x0,x1,y0,y1,z+h)
    for s in 'SNWE':
        if s in no: continue
        F=SF[s](x0,x1,y0,y1,z);a,b=(x0,x1) if s in 'SN' else (y0,y1);ds=[(d[1],0,d[2],d[3] if len(d)>3 else 2.15) for d in D if d[0]==s];ws=[(v[1],v[3],v[2],v[4]) for v in W if v[0]==s];mm=wm[s] if isinstance(wm,dict) and s in wm else wm['*'] if isinstance(wm,dict) else wm;iwallf(F,mm,a,b,0,h,ds,ws)
        if sk:
            c=a
            for u,_,w,_h in sorted(ds)+[(b+.0,0,0,0)]:
                if u-w/2-c>.05: fbox(q,F,sk,c,u-w/2-.0,0,.014,0,.10)
                c=u+w/2
def led(x,y,z,s=.48,e=22,fr='gyp'):
    LMP.append((ZN,x,y,z-.03,s*.9,s*.9,e,(1,.985,.95)));bx('led',x-s/2,x+s/2,y-s/2,y+s/2,z-.014,z-.004)
    for a in((x-s/2-.025,x-s/2,y-s/2-.025,y+s/2+.025),(x+s/2,x+s/2+.025,y-s/2-.025,y+s/2+.025),(x-s/2,x+s/2,y-s/2-.025,y-s/2),(x-s/2,x+s/2,y+s/2,y+s/2+.025)): bx(fr,*a,z-.022,z)
def vent(x,y,z):
    bx('acgrill',x-.22,x+.22,y-.22,y+.22,z-.004,z-.002)
    for k in range(5):
        e=.24-.046*k;zq=z-.026+.004*k
        for a in((x-e,x+e,y-e,y-e+.030),(x-e,x+e,y+e-.030,y+e),(x-e,x-e+.030,y-e+.03,y+e-.03),(x+e-.030,x+e,y-e+.03,y+e-.03)): bx('gyp',*a,zq,zq+.010)
def spot(x,y,z,e=9): cy('gyp',(x,y,z-.012),(x,y,z),.075,n=16);cy('led',(x,y,z-.016),(x,y,z-.012),.055,n=14);LMP.append((ZN,x,y,z-.03,.12,.12,e,(1,.95,.87)))
def sprk(x,y,z): cy('chrome',(x,y,z),(x,y,z-.05),.012,n=6);cy('chrome',(x,y,z-.05),(x,y,z-.058),.026,n=8)
# ---------- الأبواب: حلق ثابت هنا، والدرف متحركة في الموقع
LW=dict(dk=.78,gy=.80,gp=.80,mah=1.04,ds=.78,fw=.90,wt=.62,fg=.80,bk=.80,ww=.78);D1,D2=.90,1.66
def door(ax,x,y,kind,n=1,sw=1,t=.2,lock=0,name='',z=None,fm='dkf',h=2.1,sgn=None,side=1,hinge=0,op=88,grp=None):
    z=(FZ if ZN=='C' else GZ) if z is None else z;lw=LW[kind];h={'mah':2.5}.get(kind,h);W=lw*n+.10;U=(1,0,0) if ax=='x' else (0,1,0);N_=(0,1,0) if ax=='x' else (-1,0,0);F=Fr((x,y,z),U,N_);d=t/2+.03
    for a,b,z0,z1 in((-W/2,-W/2+.05,0,h),(W/2-.05,W/2,0,h),(-W/2,W/2,h,h+.05)): fbox(q,F,fm,a,b,-d,d,z0,z1,True)
    for s in(-1,1):   # بروز حول الحلق
        n0,n1=sorted((s*(d-.012),s*(d+.006)))
        for a,b,z0,z1 in((-W/2-.06,-W/2+.05,0,h),(W/2-.05,W/2+.06,0,h),(-W/2-.06,W/2+.06,h,h+.11)): fbox(q,F,fm,a,b,n0,n1,z0,z1,True)
    for e in range(n):
        lf=(e==0)!=bool(hinge) if n==1 else e==0;u=-lw*n/2 if lf else lw*n/2;p=F.p(u,0,0);b0=0 if ax=='x' else 90;cl=b0 if lf else b0+180;opn=cl+(op*sw if lf else -op*sw)*(1 if ax=='x' else -1);DOORS.append(dict(p=[round(p.x,3),round(p.y,3),round(z+.01,3)],k=kind,c=round(math.radians(cl),4),o=round(math.radians(opn),4),g=grp if grp is not None else len(set(d_['g'] for d_ in DOORS)) if e==0 else DOORS[-1]['g'],lk=lock,n=name,zn=ZN,ax=ax,b=[round(v,3) for v in((x-lw*n/2,x+lw*n/2,y-.08,y+.08) if ax=='x' else (x-.08,x+.08,y-lw*n/2,y+lw*n/2))]+[round(z,3),round(z+h,3)]))
    if sgn:   # لوحة الغرفة بجنب الباب: side=1 على جهة +N
        px=F.p(W/2+.36,side*(t/2+.004),1.62);AT(px.x,px.y,{('x',1):0,('x',-1):180,('y',1):90,('y',-1):-90}[(ax,side)],lambda:(pic(sgn,0,.012,0),pic('qr',0,.008,-.40)),z=z+1.62)
def leafgeo(k):   # الدرفة: المفصل عند الأصل وتمتد مع +x
    global q
    old=q;q=G7();w,h=LW[k],{'mah':2.48}.get(k,2.08);m={'dk':'dkd','gy':'grd','gp':'grd','mah':'mah','wt':'cwhi','fg':'frostg','bk':'lat','ww':'cwhi','g8':'grd','ds':'dkd','fw':'steelp'}[k];t=.022
    if k=='dk':   # شباك بيضاوي
        a,b,z0,z1=w/2-.13,w/2+.13,1.18,1.80
        for e in((0,a,0,h),(b,w,0,h),(a,b,0,z0),(a,b,z1,h)): bx(m,e[0],e[1],-t,t,e[2],e[3])
        for sx,sz in((a,z0),(b,z0),(a,z1),(b,z1)):
            dx=.07 if sx==a else -.07;dz=.07 if sz==z0 else -.07
            for y in(-t,t):
                P=[(sx,y,sz),(sx+dx,y,sz),(sx+dx*.3,y,sz+dz*.3),(sx,y,sz+dz)];q.poly(m,P if (dx*dz>0)==(y<0) else P[::-1])
        for y in(-t-.004,t+.004): tube('chrome',[(a+.07,y,z0),(b-.07,y,z0),(b-.02,y,z0+.02),(b,y,z0+.07),(b,y,z1-.07),(b-.02,y,z1-.02),(b-.07,y,z1),(a+.07,y,z1),(a+.02,y,z1-.02),(a,y,z1-.07),(a,y,z0+.07),(a+.02,y,z0+.02),(a+.07,y,z0)],.008,5)
        q.poly('glassC',[(a,0,z0),(b,0,z0),(b,0,z1),(a,0,z1)])
        for s in(-1,1): cy('chrome',(w-.07,s*t,1.0),(w-.07,s*(t+.05),1.0),.012,n=8);cy('chrome',(w-.07,s*(t+.03),1.0),(w-.07,s*(t+.075),1.0),.030,.026,n=14);cy('chrome',(w-.07,s*t,.88),(w-.07,s*(t+.012),.88),.022,n=12)
    elif k=='fw':
        bx('chrome',0,w,-.02,.02,0,.10);bx('chrome',0,w,-.02,.02,2.18,2.26);q.poly('glassC',[(.01,0,.1),(w-.01,0,.1),(w-.01,0,2.18),(.01,0,2.18)]);[bx('frostg',.06+.0*i,w-.06,-.004,.004,.35+.30*i,.50+.30*i) for i in range(6)];[cy('blk2',(w-.14,y,.86),(w-.14,y,1.26),.018,n=9) for y in(-.05,.05)]
    elif k=='mah':
        for e in((0,.12,0,h),(w-.12,w,0,h),(.12,w-.12,0,.16),(.12,w-.12,h-.14,h)): bx(m,e[0],e[1],-.03,.03,e[2],e[3])
        for i in range(8): z0=.16+(h-.30)/8*i;bx(m,.12,w-.12,-.02,.02,z0+.008,z0+(h-.30)/8-.008);bx('mahd',.12,w-.12,-.012,.012,z0-.008,z0+.008)
        for s in(-1,1): cy('chrome',(w-.16,s*.085,.75),(w-.16,s*.085,1.95),.016,n=10);[cy('chrome',(w-.16,s*.03,z_),(w-.16,s*.085,z_),.010,n=8) for z_ in(.85,1.85)]
    elif k=='fg':
        u0,v0,u1,v1,_,_=UVA['frost']
        for y,o in((-.006,1),(.006,-1)): P=[(0,y,0),(w,y,0),(w,y,h),(0,y,h)];U_=[(u0,1-v1),(u1,1-v1),(u1,1-v0),(u0,1-v0)];q.tex('atl',P if o>0 else P[::-1],U_ if o>0 else U_[::-1])
        bx('chrome',0,w,-.012,.012,0,.07);bx('chrome',0,w,-.012,.012,h-.05,h)
        for s in(-1,1): cy('chrome',(w-.08,s*.05,.8),(w-.08,s*.05,1.3),.014,n=10);[cy('chrome',(w-.08,s*.006,z_),(w-.08,s*.05,z_),.009,n=8) for z_ in(.85,1.25)]
    else:
        bx(m,0,w,-t,t,0,h)
        for s in(-1,1):
            if k=='gy' and s<0: bx('steelp',.10,w-.08,-t-.07,-t-.035,1.0,1.05);bx('cwhi',.10,.32,-t-.075,-t,.985,1.065);bx('cwhi',w-.16,w-.06,-t-.06,-t,.985,1.065);continue
            hx=w-.075;bx('metal',hx-.022,hx+.022,min(s*t,s*(t+.008)),max(s*t,s*(t+.008)),.90,1.14);cy('metal',(hx,s*t,1.05),(hx,s*(t+.05),1.05),.010,n=8);cy('metal',(hx,s*(t+.05),1.05),(hx-.13,s*(t+.05),1.05),.010,n=8)
        if k=='wt':
            for s in(-1,1):
                for i in range(18): z_=.18+i*.10;bx('board',.09,w-.12,min(s*t,s*(t+.004)),max(s*t,s*(t+.004)),z_,z_+.085)
        if k=='bk':   # باب المصلى: أسود بنقش ذهبي
            for s in(-1,1):
                for i in range(3):
                    for j in range(7):
                        x_,z_=.20+.275*i,.22+.27*j;y=s*(t+.003);P=[(x_-.11,y,z_),(x_,y,z_-.12),(x_+.11,y,z_),(x_,y,z_+.12)];q.poly('gwood',P if s<0 else P[::-1]);P=[(x_-.06,y*1.12,z_),(x_,y*1.12,z_-.065),(x_+.06,y*1.12,z_),(x_,y*1.12,z_+.065)];q.poly('lat',P if s<0 else P[::-1])
    g_=q;q=old;return g_
# ================= الأثاث
def pouf(w=1.12,d=.62,h=.44,n=8):   # كنب عنابي مقوّس مصمت لين الأرض بدون فراغ
    def rg(v):   # v مقدار تدوير الحافة العلوية
        O=[((-w/2+w*i/n)*(1-2*v/w),d-.13*(2*i/n-1)**2-v) for i in range(n+1)];I=[(x*.80,y-.46+.03*(1-(2*i/n-1)**2)+2*v) for i,(x,y) in enumerate(O)];return O+I[::-1]
    A,B=rg(0),rg(.022);N=len(A)
    for z0,z1,P,Q in((0,h-.022,A,A),(h-.022,h,A,B)):
        for i in range(N): a,b,c,e=P[i],P[(i+1)%N],Q[(i+1)%N],Q[i];q.poly('pouf',[(*b,z0),(*a,z0),(*e,z1),(*c,z1)])
    for i in range(n): a,b,c,e=B[i],B[i+1],B[N-2-i],B[N-1-i];q.poly('pouf',[(*e,h),(*c,h),(*b,h),(*a,h)])
def seat3(n=3):   # كراسي حديد انتظار
    W=n*.58
    for i in range(n):
        x=-W/2+.02+i*.58;S_=[(x,.62,.42),(x,.20,.40),(x,.12,.46),(x,.02,.86)]
        for a,b in zip(S_,S_[1:]):
            for s in(0,1): P=[(a[0],a[1],a[2]-s*.012),(a[0]+.54,a[1],a[2]-s*.012),(b[0]+.54,b[1],b[2]-s*.012),(b[0],b[1],b[2]-s*.012)];q.poly('steelp',P if s==0 else P[::-1])
            for e in(0,.54): both('steelp',[(a[0]+e,a[1],a[2]),(b[0]+e,b[1],b[2]),(b[0]+e,b[1],b[2]-.012),(a[0]+e,a[1],a[2]-.012)])
        for a in(S_[0],S_[-1]): both('steelp',[(a[0],a[1],a[2]),(a[0]+.54,a[1],a[2]),(a[0]+.54,a[1],a[2]-.012),(a[0],a[1],a[2]-.012)])
        for k in range(5): bx('metal',x+.06,x+.48,.24+.07*k,.262+.07*k,.4115+.003*k,.4155+.003*k)
        cy('chrome',(x,.62,.42),(x+.54,.62,.42),.012,n=6)
    bx('metal',-W/2,W/2,.30,.36,.34,.39)
    for x in(-W/2+.29,W/2-.29): tube('chrome',[(x,.02,.02),(x,.24,.10),(x,.33,.34),(x,.42,.10),(x,.66,.02)],.018,8)
    for x in(-W/2,W/2): tube('chrome',[(x,.12,.46),(x,.16,.63),(x,.54,.64),(x,.60,.60),(x,.58,.42)],.014,7)
def plant(h=1.5,pot='cwhi',r=.17,ph=.42,n=34,sd=1,sp=.55):
    R=random.Random(sd);cy(pot,(0,0,0),(0,0,ph),r*.72,r,n=18);cy('soil',(0,0,ph-.03),(0,0,ph-.02),r*.93,n=16);T_=h-ph;cy('bark',(0,0,ph-.03),(.02,0,ph+T_*.55),.022,.014,n=7);cy('bark',(.03,.02,ph-.03),(-.05,.04,ph+T_*.4),.016,.010,n=6)
    for i in range(n):
        a=R.random()*6.28;t0=R.uniform(.22,.62);z=ph+T_*t0;L=sp*R.uniform(.7,1.15);up=R.uniform(.1,.75)*T_*.42;c,s=math.cos(a),math.sin(a);wd=.030*R.uniform(.8,1.3);P=[]
        for k in range(5): t=k/4;P.append((c*L*t,s*L*t,z+up*2.2*t*(1-t*.62)-.16*t*t*L))
        m='plgr' if R.random()<.62 else 'plgr2'
        for k in range(4):
            w0=wd*[.5,1,1,.7,.05][k];w1=wd*[.5,1,1,.7,.05][k+1];a0,a1=P[k],P[k+1];Q=[(a0[0]-s*w0,a0[1]+c*w0,a0[2]),(a0[0]+s*w0,a0[1]-c*w0,a0[2]),(a1[0]+s*w1,a1[1]-c*w1,a1[2]),(a1[0]-s*w1,a1[1]+c*w1,a1[2])];q.poly(m,Q,True)
def recdesk(L=3.0):   # كاونتر الاستقبال: خشب غامق بشرائط فضية وجوانب بيضاء
    bx('wdd',-L/2,L/2,.55,1.18,.0,.08);bx('wdd',-L/2+.32,L/2-.32,1.0,1.14,.08,.86)
    for i in range(4): bx('board',-L/2+.42,L/2-.42,1.14,1.148,.22+.16*i,.238+.16*i)
    bx('chrome',-L/2+.32,L/2-.32,1.05,1.12,.90,1.10);bx('wdd',-L/2-.04,L/2+.04,.84,1.22,1.10,1.15);bx('wdd',-L/2+.28,L/2-.28,1.0,1.17,.86,.90)
    for s in(-1,1):
        x0,x1=sorted((s*L/2,s*(L/2-.32)));bx('cwhi',x0,x1,.10,1.12,.08,1.10);[bx('coolr',x0-.002,x1+.002,.10,1.122,.08+.25*k,.086+.25*k) for k in range(1,4)];bx('wdd',x0-.03,x1+.03,.08,1.16,1.10,1.15)
    bx('wdd',-L/2+.32,L/2-.32,.30,1.0,.72,.76);AT(.5,.62,180,monitor,z=.76);bx('blk2',-.55,-.35,.5,.7,.76,.82)
def monitor(): bx('blk2',-.12,.12,.10,.26,0,.012);bx('blk2',-.02,.02,.10,.13,.01,.16);bx('blk2',-.27,.27,.13,.16,.12,.45);pic('monit',0,.163,.14,.50,.29);bx('blk2',-.22,.22,.34,.47,0,.018);bx('blk2',.28,.33,.36,.44,0,.022)
def gdesk():   # طاولة الحارس خشب فاتح مائل
    q.mesh('wdl',[(-.85,0,0),(.85,0,0),(.85,.5,0),(-.85,.5,0),(-.95,-.02,.78),(.95,-.02,.78),(.95,.74,.78),(-.95,.74,.78)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);bx('wdl',-.97,.97,-.04,.76,.78,.82);cy('btl',(.5,.4,.82),(.5,.4,1.02),.032,n=10);bx('kred',-.5,-.3,.3,.45,.82,.86)
def execch(c='blk2',arm='blk2'):   # كرسي مكتب
    for k in range(5): a=k*1.2566;tube('chrome',[(0,0,.09),(math.cos(a)*.30,math.sin(a)*.30,.055)],.016,6);cy('blk2',(math.cos(a)*.30-.015,math.sin(a)*.30,.028),(math.cos(a)*.30+.015,math.sin(a)*.30,.028),.028,n=8)
    cy('chrome',(0,0,.07),(0,0,.40),.028,n=10);bx(c,-.26,.26,-.25,.25,.40,.50);P=[(-.24,.48),(-.27,.75),(-.30,1.02),(-.36,1.20)]
    for (y0,z0),(y1,z1) in zip(P,P[1:]): w0,w1=(.24,.25);q.mesh(c,[(-w0,y0,z0),(w0,y0,z0),(w0,y0+.09,z0),(-w0,y0+.09,z0),(-w1,y1,z1),(w1,y1,z1),(w1,y1+.09,z1),(-w1,y1+.09,z1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],True)
    for s in(-1,1): tube('chrome',[(s*.27,-.12,.46),(s*.31,-.12,.66),(s*.31,.14,.66),(s*.27,.16,.48)],.013,6);bx(arm,s*.31-.03,s*.31+.03,-.14,.16,.66,.69)
def visch(c='blk2'):   # كرسي زائر
    for s in(-1,1): tube('chrome',[(s*.24,-.22,.86),(s*.24,-.18,.44),(s*.24,.22,.44),(s*.24,.24,.02),(s*.24,-.22,.02)],.013,6)
    bx(c,-.23,.23,-.18,.24,.43,.48);bx(c,-.23,.23,-.25,-.20,.52,.90)
def sofa(L=1.9,c='leat',arm='lat',d=.82):
    n=max(1,round(L/.64));bx(c,-L/2+.12,L/2-.12,.06,d-.04,.14,.34);a=(L-.28)/n
    for i in range(n): x=-L/2+.14+a*i;bx(c,x+.01,x+a-.01,.20,d,.34,.47);bx(c,x+.01,x+a-.01,.06,.27,.44,.84)
    for s in(-1,1):
        x0,x1=sorted((s*L/2,s*(L/2-.13)));bx(c,x0,x1,.04,d,.12,.60);
        if arm:
            y=s*(L/2+.003)
            for i in range(4):
                for j in range(2): yy,zz=.16+.17*i,.24+.18*j;P=[(y,yy-.07,zz),(y,yy,zz-.07),(y,yy+.07,zz),(y,yy,zz+.07)];q.poly(arm,P if s>0 else P[::-1])
    for x in(-L/2+.08,L/2-.08):
        for y in(.12,d-.08): bx('lat',x-.025,x+.025,y-.025,y+.025,0,.14)
def ctable(w=.9,d=.5,h=.42,top='wdl',leg='wdl'): bx(top,-w/2,w/2,-d/2,d/2,h-.05,h);[bx(leg,x-.035,x+.035,y-.035,y+.035,0,h-.05) for x in(-w/2+.05,w/2-.05) for y in(-d/2+.05,d/2-.05)];bx(leg,-w/2+.05,w/2-.05,-d/2+.05,d/2-.05,.14,.16)
def odesk(L=1.6,m='wdl',lat=False):   # مكتب موظف: الواجهة +y والموظف خلفه
    bx(m,-L/2,L/2,0,.75,.72,.76);bx(m,-L/2,-L/2+.05,.02,.73,0,.72);bx(m,L/2-.05,L/2,.02,.73,0,.72);bx(m,-L/2+.05,L/2-.05,.62,.65,.18,.72);bx(m,L/2-.48,L/2-.06,.04,.55,.10,.70);[bx('chrome',L/2-.32,L/2-.22,.028,.04,.22+.19*i,.235+.19*i) for i in range(3)]
    if lat:
        for i in range(int((L-.2)/.16)): x=-L/2+.16+.16*i;[q.poly('ivor',[(x+.06,.653,z),(x,.653,z-.06),(x-.06,.653,z),(x,.653,z+.06)][::-1]) for z in(.28,.42,.56)]
    AT(-.25,.60,180,monitor,z=.76);[bx('board',L/2-.42,L/2-.12,.30,.52,.78+.07*k,.785+.07*k) for k in range(3)];[bx('cwhi',L/2-.40,L/2-.14,.32,.50,.785+.07*k,.80+.07*k) for k in range(3)];bx('mgreen',-.02,.28,.48,.70,.761,.766);cy('blk2',(-L/2+.18,.5,.76),(-L/2+.18,.5,.86),.04,n=10);[cy(Ri.choice(['kred','lblue','blk2']),(-L/2+.17+.01*i,.5,.8),(-L/2+.15+.02*i,.5,.93),.004,n=5) for i in range(4)]
def cab(w=1.2,h=.8,d=.42,m='wdl',n=3): bx(m,-w/2,w/2,0,d,0,h);[bx('lat',-w/2+w/n*i-.003,-w/2+w/n*i+.003,d,d+.002,.05,h-.03) for i in range(1,n)];[bx('chrome',-w/2+w/n*(i+.5)-.05,-w/2+w/n*(i+.5)+.05,d,d+.018,h-.16,h-.145) for i in range(n)]
def shelf(w=1.0,h=1.8,d=.32,nz=5,m='cwhi',fill=.7):
    for x in(-w/2,w/2-.02): bx(m,x,x+.02,0,d,0,h)
    bx(m,-w/2,w/2,0,.012,0,h)
    for k in range(nz+1): z=k*(h-.02)/nz;bx(m,-w/2,w/2,0,d,z,z+.02)
    for k in range(nz):
        x=-w/2+.05;z=k*(h-.02)/nz+.02
        while x<w/2-.08 and Ri.random()<fill+.25: t=Ri.uniform(.025,.06);bx(Ri.choice(['kred','lblue','mgreen','sn2','cwhi','blk2','spurple','teal']),x,x+t,.03,d-.05,z,z+Ri.uniform(.18,min(.30,(h/nz)*.85)));x+=t+.004
def tv(w=1.65,h=.95,z=1.2): bx('blk2',-w/2,w/2,.03,.09,z,z+h);bx('screenb',-w/2+.025,w/2-.025,.09,.094,z+.04,z+h-.025)
def blinds(w,h,cl=.62,m='blin',side=1):   # ستارة شرائح عمودية، cl نسبة الإغلاق
    bx('gyp',-w/2-.05,w/2+.05,.02,.10,h,h+.07);n=int(w/.085)
    for i in range(n):
        f=i/n
        if f>cl and f<.94: continue
        x=-w/2+w*f;x=x*side;q.poly(m if i%3 else m+'2' if m=='blin' else m,[(x-.036,.045,.0),(x+.036,.075,.0),(x+.036,.075,h),(x-.036,.045,h)][::-1]);q.poly(m,[(x-.036,.044,.0),(x+.036,.074,.0),(x+.036,.074,h),(x-.036,.044,h)])
def roller(w,h,drop=.45,m='shad'): cy('gyp',(-w/2,.06,h+.02),(w/2,.06,h+.02),.03,n=8);bx(m,-w/2+.02,w/2-.02,.055,.062,h*(1-drop),h+.02);bx('gyp',-w/2+.02,w/2-.02,.045,.072,h*(1-drop)-.03,h*(1-drop))
def wreveal(x,w=2.35,z0=1.35,h=1.55,yw=.3): 
    F=Fr((x,yw,0),(1,0,0),(0,1,0));a,b=-w/2,w/2
    for P in([(a,0,z0),(b,0,z0),(b,-.10,z0),(a,-.10,z0)],[(a,-.10,z0+h),(b,-.10,z0+h),(b,0,z0+h),(a,0,z0+h)],[(a,-.10,z0),(a,-.10,z0+h),(a,0,z0+h),(a,0,z0)],[(b,0,z0),(b,0,z0+h),(b,-.10,z0+h),(b,-.10,z0)]): fpoly(w_,F,'gyp',P)
    fbox(q,F,'wmarw',a-.03,b+.03,-.10,.05,z0-.03,z0)
def ropes(n=2,L=1.3):
    for i in range(n+1): x=(i-n/2)*L;cy('chrome',(x,0,0),(x,0,.02),.15,n=18);cy('chrome',(x,0,.02),(x,0,.94),.022,n=10);cy('chrome',(x,0,.94),(x,0,1.0),.035,.02,n=10)
    for i in range(n): x=(i-n/2)*L;tube('curt',[(x+L*t/8,0,.88-.34*4*(t/8)*(1-t/8)) for t in range(9)],.02,7)
def rollup(k): u0,v0,u1,v1,W,H=UVA[k];bx('steelp',-.42,.42,-.10,.10,0,.07);pic(k,0,.02,.07);q.poly('cwhi',[(-.40,.018,.07),(.40,.018,.07),(.40,.018,2.07),(-.40,.018,2.07)]);cy('steelp',(-.41,.02,2.08),(.41,.02,2.08),.012,n=6);cy('steelp',(0,-.03,.07),(0,.0,2.08),.008,n=5)
def alarm(z=1.95): bx('redm',-.055,.055,0,.06,z,z+.11);bx('tlr',-.03,.03,.06,.075,z+.03,z+.08)
def callp(z=1.25): bx('redm',-.05,.05,0,.04,z,z+.10);bx('cwhi',-.032,.032,.04,.043,z+.025,z+.07)
def extg(z=1.25): AT(0,.02,0,_ext,z=z-1.15)
_ext=exting
def hosecab(w=.95,h=.78,z=.95): bx('steelp',-w/2,w/2,0,.10,z,z+h);bx('chrome',-.004,.004,.10,.104,z+.02,z+h-.02);[cy('chrome',(x,.10,z+h/2),(x,.115,z+h/2),.035,n=14) for x in(-.09,.09)];pic('fdep',-w/4+.0,.104,z+h/2-.17,.34,.34)
def cam_(): cy('cwhi',(0,.05,0),(0,.05,-.05),.05,n=12);cy('blk2',(0,.05,-.05),(0,.05,-.09),.045,.02,n=12)
def curtain(w,h,x0=0,folds=9,tie=True):   # ستارة مربوطة
    N=folds*4;P0=[]
    for lv,(z,k) in enumerate(((h,1),(h*.78,.92),(h*.5,.66),(h*.34,.42),(h*.24,.55),(0,.72))):
        P0.append([(x0+w*(i/N-.0)*k if tie else x0+w*i/N,.07+.035*math.sin(i*math.pi/2)*(1 if lv else .7),z) for i in range(N+1)])
    for a,b in zip(P0,P0[1:]):
        for i in range(N): q.poly('curt',[a[i],a[i+1],b[i+1],b[i]],True);q.poly('curt',[(p[0],p[1]-.012,p[2]) for p in(b[i],b[i+1],a[i+1],a[i])],True)
    cy('brass',(x0-.02,.07,h*.34),(x0+w*.44,.09,h*.34),.02,n=7)
# فصول
def sdesk(top='wtop'):   # طاولة طالب بحافة سوداء
    P=[(-.33,.0),(.33,.0),(.37,.20),(.30,.44),(-.30,.44),(-.37,.20)];z=.72;q.poly(top,[(*p,z) for p in P]);n=len(P);[q.poly('blk2',[(*P[i],z-.02),(*P[(i+1)%n],z-.02),(*P[(i+1)%n],z),(*P[i],z)]) for i in range(n)];q.poly('blk2',[(*p,z-.02) for p in P][::-1]);bx('blk2',-.12,.12,.35,.365,z,z+.002)
    for s in(-1,1): tube('coolr',[(s*.24,.10,z-.02),(s*.26,.16,.04)],.020,7);tube('coolr',[(s*.26,-.06,.02),(s*.26,.42,.02)],.020,7)
def schair(c='purc'):   # كرسي طالب
    S_=[(.20,.44,.19),(-.02,.42,.21),(-.17,.45,.20),(-.21,.60,.19),(-.25,.80,.155),(-.255,.86,.11)]
    for (y0,z0,w0),(y1,z1,w1) in zip(S_,S_[1:]):
        for s in(0,1): P=[(-w0,y0,z0-s*.014),(w0,y0,z0-s*.014),(w1,y1,z1-s*.014),(-w1,y1,z1-s*.014)];q.poly(c,P if s==0 else P[::-1],True)
        for x_ in(-1,1): both(c,[(x_*w0,y0,z0),(x_*w1,y1,z1),(x_*w1,y1,z1-.014),(x_*w0,y0,z0-.014)])
    for y_,z_,w_ in(S_[0],S_[-1]): both(c,[(-w_,y_,z_),(w_,y_,z_),(w_,y_,z_-.014),(-w_,y_,z_-.014)])
    q.poly('blk2',[(-.05,-.224,.70),(.05,-.224,.70),(.04,-.232,.75),(-.04,-.232,.75)][::-1]);q.poly('blk2',[(-.05,-.243,.70),(.05,-.243,.70),(.04,-.251,.75),(-.04,-.251,.75)])
    for s in(-1,1): tube('coolr',[(s*.17,.18,.43),(s*.20,.22,.02)],.012,6);tube('coolr',[(s*.17,-.12,.43),(s*.20,-.24,.02)],.012,6)
def kidney(c='btab'):
    n=22;P=[];R0,R1=.34,.98
    for i in range(n+1): a=math.radians(200*i/n-10);P.append((math.cos(a)*R1,math.sin(a)*R1*.86))
    Q=[(math.cos(math.radians(190-200*i/n))*R0,math.sin(math.radians(190-200*i/n))*R0*.8) for i in range(n+1)];z=.70
    for i in range(n): a,b=P[i],P[i+1];c0,c1=Q[n-i],Q[n-i-1];q.poly(c,[(*a,z),(*b,z),(*c1,z),(*c0,z)]);q.poly('blk2',[(*a,z-.03),(*b,z-.03),(*b,z),(*a,z)]);q.poly('blk2',[(*c1,z-.03),(*c0,z-.03),(*c0,z),(*c1,z)]);q.poly('blk2',[(*c0,z-.03),(*c1,z-.03),(*b,z-.03),(*a,z-.03)])
    for e,f in((P[0],Q[n]),(P[n],Q[0])): both('blk2',[(*e,z-.03),(*f,z-.03),(*f,z),(*e,z)])
    for a in(12,65,115,168): x,y=math.cos(math.radians(a))*.80,math.sin(math.radians(a))*.68;cy('btab',(x,y,0),(x,y,z-.03),.022,n=9)
    pic_t=lambda x,y,d:fpic('ppr',x,y,z+.003,.21,.297,d);pic_t(.55,.45,20);pic_t(-.5,.5,-30)
def wboard(w=1.8,h=1.15,z=.95): bx('steelp',-w/2-.03,w/2+.03,0,.025,z-.03,z+h+.03);bx('wtop',-w/2,w/2,.025,.028,z,z+h);bx('steelp',-w/2,w/2,.025,.08,z-.03,z-.01);[bx(c,x,x+.12,.045,.06,z-.01,z+.005) for x,c in((-.3,'kred'),(-.1,'lblue'),(.1,'blk2'))]
def gboard(w=1.3,h=.9,z=1.1): bx('steelp',-w/2-.03,w/2+.03,0,.02,z-.03,z+h+.03);bx('mgreen',-w/2,w/2,.02,.023,z,z+h);[pic('ppr',x,.026,z+y) for x,y in((-.42,.45),(-.15,.5),(.18,.42),(.45,.5),(-.35,.08),(.3,.06))]
def wshelf(): shelf(.75,.62,.28,2,'cwhi',.8)
# عيادة
def bed():
    bx('coolr',-.45,.45,.05,2.0,.30,.36);bx('bedw',-.44,.44,.08,1.97,.42,.56);bx('cwhi',-.30,.30,.14,.52,.56,.66);bx('sblue',-.44,.44,1.1,1.95,.56,.575);[cy('coolr',(x,y,0),(x,y,.42),.02,n=8) for x in(-.42,.42) for y in(.10,1.95)]
    for y in(.04,2.0): tube('coolr',[(-.45,y,.3),(-.45,y,.95),(.45,y,.95),(.45,y,.3)],.018,8);tube('coolr',[(-.45,y,.7),(.45,y,.7)],.010,6)
def trol3():
    for z in(.25,.55,.85): bx('coolr2' if z<.8 else 'coolr',-.40,.40,.02,.48,z,z+.025);[cy(Ri.choice(['cwhi','btl','sn5','orangej','sblue']),(x,Ri.uniform(.12,.38),z+.025),(x,.25,z+Ri.uniform(.09,.19)),Ri.uniform(.02,.05),n=10) for x in(-.3,-.17,-.02,.12,.27)]
    [cy('coolr',(x,y,.06),(x,y,.98),.014,n=7) for x in(-.40,.40) for y in(.02,.48)];[cy('blk2',(x-.012,y,.035),(x+.012,y,.035),.035,n=10) for x in(-.40,.40) for y in(.02,.48)]
def screen3(n=3,w=.75):
    x=0;a=0
    for i in range(n):
        ang=math.radians(18 if i%2 else -18);x1,a1=x+math.cos(ang)*w,a+math.sin(ang)*w;tube('chrome',[(x,a,.08),(x,a,1.8),(x1,a1,1.8),(x1,a1,.08)],.014,7);m=8
        for k in range(m):
            t0,t1=k/m,(k+1)/m;f=.03*(1 if k%2 else -1);p=lambda t,o:(x+(x1-x)*t,a+(a1-a)*t+o);A,B_=p(t0,-f),p(t1,f);q.poly('cloth',[(*A,.35),(*B_,.35),(*B_,1.74),(*A,1.74)]);q.poly('cloth',[(*B_,.35),(*A,.35),(*A,1.74),(*B_,1.74)])
        x,a=x1,a1
def gcab(): bx('cwhi',-.45,.45,0,.40,0,1.85);[bx('screenb',x0,x1,.40,.403,.75,1.72) for x0,x1 in((-.36,-.06),(.06,.36))];bx('blk2',-.03,.03,.40,.43,.88,.98)
def oxyc(): cy('oxy',(0,.15,0),(0,.15,1.05),.10,n=18);cy('oxy',(0,.15,1.05),(0,.15,1.18),.10,.03,n=18);cy('mgreen',(0,.15,1.0),(0,.15,1.06),.102,n=18);cy('brass',(0,.15,1.18),(0,.15,1.27),.02,n=8)
# حمام
def basins(L=3.2,n=3):
    bx('blkm',-L/2,L/2,0,.62,.72,.90);bx('blkm',-L/2,L/2,0,.03,.90,1.05);m=26
    for i in range(n):
        cx=-L/2+L*(i+.5)/n;C=[(math.cos(2*math.pi*k/m),math.sin(2*math.pi*k/m)) for k in range(m)];lv=[(.24,.17,.905),(.225,.158,.925),(.20,.138,.915),(.13,.085,.82),(.02,.015,.80)]
        for (a0,b0,z0),(a1,b1,z1) in zip(lv,lv[1:]): q.mesh('cwhi',[(cx+c*a0,.33+s*b0,z0) for c,s in C]+[(cx+c*a1,.33+s*b1,z1) for c,s in C],[(k,(k+1)%m,m+(k+1)%m,m+k) for k in range(m)],True)
        tube('chrome',[(cx,.08,.90),(cx,.08,1.05),(cx,.13,1.10),(cx,.22,1.08)],.016,8);cy('pinkc',(cx+.32,.14,.90),(cx+.32,.14,1.04),.030,n=10);cy('cwhi',(cx+.32,.14,1.04),(cx+.32,.14,1.09),.010,n=6)
    bx('blkm',-L/2,L/2,0,.045,1.12,2.20);bx('mirr',-L/2+.12,L/2-.12,.045,.048,1.22,2.10)
def wc():
    m=20;C=[(math.cos(2*math.pi*k/m),math.sin(2*math.pi*k/m)) for k in range(m)];lv=[(.10,.16,.18,.10),(.16,.30,.25,.20),(.19,.36,.29,.40),(.185,.355,.285,.415),(.13,.36,.21,.41),(.05,.36,.08,.26)]
    for a,b in zip(lv,lv[1:]): q.mesh('cwhi',[(c*a[0],a[1]+s*a[2],a[3]) for c,s in C]+[(c*b[0],b[1]+s*b[2],b[3]) for c,s in C],[(k,(k+1)%m,m+(k+1)%m,m+k) for k in range(m)],True)
    q.mesh('cwhi',[(c*.185,.08+.02*s,.62+s*.20) for c,s in C]+[(c*.185,.05+.02*s,.62+s*.20) for c,s in C],[tuple(range(m))[::-1],*[(k,(k+1)%m,m+(k+1)%m,m+k) for k in range(m)]]);bx('chrome',-.12,.12,0,.012,1.0,1.16);tube('steelp',[(.32,.02,.75),(.34,.07,.55),(.32,.06,.35),(.30,.03,.62)],.007,5);cy('chrome',(.32,.02,.75),(.32,.09,.80),.012,n=7)
def dryer(): bx('cwhi',-.13,.13,0,.14,1.20,1.45);bx('chrome',-.05,.05,.03,.11,1.18,1.20)
# معمل
def hext(c='wtop'):
    P=[(math.cos(math.radians(60*k))*.78,math.sin(math.radians(60*k))*.78) for k in range(6)];q.poly(c,[(*p,.75) for p in P]);q.poly(c,[(*p,.72) for p in P][::-1]);[q.poly('blk2',[(*P[k],.72),(*P[(k+1)%6],.72),(*P[(k+1)%6],.75),(*P[k],.75)]) for k in range(6)];[cy('cwhi',(p[0]*.8,p[1]*.8,0),(p[0]*.8,p[1]*.8,.72),.022,n=7) for p in P]
def stool(c='btab'): [tube('blk2',[(0,0,.08),(math.cos(k*1.2566)*.26,math.sin(k*1.2566)*.26,.04)],.014,5) for k in range(5)];cy('chrome',(0,0,.06),(0,0,.46),.022,n=8);cy(c,(0,0,.46),(0,0,.52),.17,.175,n=18)
def both(m,P): q.poly(m,P);q.poly(m,P[::-1])
def curvesh():   # رف أبيض مقوّس مفتوح للغرفة
    n=10;R0=2.0;p=lambda a,r,z_:(math.cos(a)*r,math.sin(a)*r-R0+.45,z_)
    for i in range(n):
        a0,a1=[math.radians(60+60*(i+k)/n) for k in(0,1)]
        for z in(.02,.34,.66,.98):
            for F in([(a0,R0-.42,z+.03),(a0,R0,z+.03),(a1,R0,z+.03),(a1,R0-.42,z+.03)],[(a0,R0,z),(a1,R0,z),(a1,R0,z+.03),(a0,R0,z+.03)],[(a1,R0-.42,z),(a1,R0,z),(a0,R0,z),(a0,R0-.42,z)],[(a0,R0-.42,z),(a1,R0-.42,z),(a1,R0-.42,z+.03),(a0,R0-.42,z+.03)]): q.poly('cwhi',[p(*v) for v in F])
        both('cwhi',[p(a0,R0-.40,.02),p(a1,R0-.40,.02),p(a1,R0-.40,1.0),p(a0,R0-.40,1.0)])
    for a in(60,75,90,105,120): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));[both('cwhi',[(c*r+s*o,s*r-c*o-R0+.45,z) for r,z in((R0-.42,0),(R0,0),(R0,1.01),(R0-.42,1.01))]) for o in(-.012,.012)];both('cwhi',[(c*R0+s*o,s*R0-c*o-R0+.45,z) for o,z in((-.012,0),(.012,0),(.012,1.01),(-.012,1.01))])
def robot(c='kred',s=1):
    bx(c,-.07*s,.07*s,-.09*s,.09*s,.03,.09*s);bx('coolr',-.05*s,.05*s,-.05*s,.05*s,.09*s,.13*s);bx('screenb',-.03*s,.03*s,-.03*s,.03*s,.13*s,.134*s);[cy('blk2',(x*s,y*s,.03),((x+.025*(1 if x>0 else -1))*s,y*s,.03),.03*s,n=10) for x in(-.075,.075) for y in(-.05,.05)]
def fieldt(): bx('blk2',-1.03,1.03,-.58,.58,.70,.74);[bx('blk2',a,b,c,d,.74,.80) for a,b,c,d in((-1.03,1.03,-.58,-.55),(-1.03,1.03,.55,.58),(-1.03,-1.0,-.55,.55),(1.0,1.03,-.55,.55))];fpic('field',0,0,.745,2.0,1.1,0);[tube('wdl',[(x,-.45,.70),(x+.12*(1 if x>0 else -1),-.5,0)],.028,6) or tube('wdl',[(x,.45,.70),(x+.12*(1 if x>0 else -1),.5,0)],.028,6) for x in(-.75,.75)];AT(-.3,.1,30,robot,'kred',1.2,z=.72);AT(.45,-.15,-40,robot,'btab',1.2,z=.72)
def bins2(c,x=0): bx(c,-.2,.2,0,.3,0,.16)
# مسرح
def rtable():   # طاولة مستديرة بمفرش
    n=32
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;f=lambda i_:.86+.035*(1 if i_%2 else -1);r0,r1=f(i),f(i+1);q.poly('ivor',[(math.cos(a0)*r0,math.sin(a0)*r0,.02),(math.cos(a1)*r1,math.sin(a1)*r1,.02),(math.cos(a1)*.80,math.sin(a1)*.80,.74),(math.cos(a0)*.80,math.sin(a0)*.80,.74)],True);q.poly('purcl',[(math.cos(a0)*.815,math.sin(a0)*.815,.62),(math.cos(a1)*.815,math.sin(a1)*.815,.62),(math.cos(a1)*.805,math.sin(a1)*.805,.752),(math.cos(a0)*.805,math.sin(a0)*.805,.752)],True)
    q.poly('purcl',[(math.cos(2*math.pi*i/n)*.805,math.sin(2*math.pi*i/n)*.805,.752) for i in range(n)])
def cchair():   # كرسي بغطاء أبيض
    P=[(-.22,-.20),(.22,-.20),(.23,.24),(-.23,.24)];Q=[(-.26,-.27),(.26,-.27),(.27,.28),(-.27,.28)]
    for k in range(4): q.poly('cloth',[(*Q[k],.01),(*Q[(k+1)%4],.01),(*P[(k+1)%4],.46),(*P[k],.46)])
    q.poly('cloth',[(*p,.46) for p in P]);n=8;A_=[(-.20+.40*i/n,.46+.0) for i in range(n+1)];z=lambda x:.90+.08*math.cos(x/.2*1.4)
    for i in range(n): x0,x1=-.20+.40*i/n,-.20+.40*(i+1)/n;q.poly('cloth',[(x0,-.17,.46),(x1,-.17,.46),(x1,-.24,z(x1)),(x0,-.24,z(x0))][::-1],True);q.poly('cloth',[(x0,-.27,.02),(x1,-.27,.02),(x1,-.29,z(x1)),(x0,-.29,z(x0))],True);q.poly('cloth',[(x0,-.24,z(x0)),(x1,-.24,z(x1)),(x1,-.29,z(x1)),(x0,-.29,z(x0))][::-1],True)
def ltable(L=3.6,d=.75): bx('cloth',-L/2,L/2,0,d,.03,.76);[bx('ivor',-L/2+L/12*i,-L/2+L/12*i+.01,d,d+.006,.03,.75) for i in range(1,12)]
def mic(): cy('blk2',(0,0,0),(0,0,.02),.06,n=14);tube('blk2',[(0,0,.02),(0,0,.14),(.0,.05,.22)],.007,6);cy('blk2',(0,.05,.22),(0,.09,.27),.017,.022,n=9)
def micst(h=1.45): [tube('blk2',[(0,0,.12),(math.cos(a)*.3,math.sin(a)*.3,.01)],.009,5) for a in(.3,2.4,4.5)];tube('blk2',[(0,0,.1),(0,0,h),(.0,.35,h+.14)],.010,6);cy('blk2',(0,.35,h+.14),(0,.46,h+.17),.02,.026,n=9)
def lectern(): bx('chrome',-.28,.28,.05,.45,0,.03);[cy('chrome',(x,.25,.03),(x,.25,1.05),.02,n=8) for x in(-.22,.22)];q.poly('frostg',[(-.24,.30,.12),(.24,.30,.12),(.24,.30,1.0),(-.24,.30,1.0)][::-1]);q.poly('frostg',[(-.24,.295,.12),(.24,.295,.12),(.24,.295,1.0),(-.24,.295,1.0)]);q.mesh('wdd',[(-.32,.02,1.04),(.32,.02,1.04),(.32,.46,1.18),(-.32,.46,1.18),(-.32,.02,1.07),(.32,.02,1.07),(.32,.46,1.21),(-.32,.46,1.21)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
def spkr(z=2.3): bx('blk2',-.11,.11,.05,.24,z,z+.34);cy('coolr2',(0,.24,z+.12),(0,.243,z+.12),.08,n=16);cy('coolr2',(0,.24,z+.26),(0,.243,z+.26),.035,n=12)
def split(z=2.35): bx('cwhi',-.50,.50,0,.22,z,z+.30);bx('coolr',-.46,.46,.20,.223,z+.02,z+.06)
# مصلى
def lattice(w,h,s=.17,m='lat',t=.018,y=.0,z0=0):
    nx,nz=max(1,round(w/s)),max(1,round(h/s));sx,sz=w/nx,h/nz
    for i in range(nx):
        for j in range(nz):
            cx,cz=-w/2+sx*(i+.5),z0+sz*(j+.5);R_=[(cx+math.cos(math.radians(45*k+22.5))*sx*.36,y,cz+math.sin(math.radians(45*k+22.5))*sz*.36) for k in range(8)]
            for k in range(8): a,b=R_[k],R_[(k+1)%8];dx,dz=b[0]-a[0],b[2]-a[2];L=math.hypot(dx,dz);nx_,nz_=-dz/L*t/2,dx/L*t/2;q.poly(m,[(a[0]+nx_,y,a[2]+nz_),(a[0]-nx_,y,a[2]-nz_),(b[0]-nx_,y,b[2]-nz_),(b[0]+nx_,y,b[2]+nz_)][::-1])
            for ax_,az_ in((1,0),(0,1)): 
                for s_ in(-1,1): P=[(cx+ax_*s_*sx*.5+(t/2)*az_*e*1.0,y,cz+az_*s_*sz*.5+(t/2)*ax_*e) for e in(-1,1)]+[(cx+ax_*s_*sx*.33+(t/2)*az_*e,y,cz+az_*s_*sz*.33+(t/2)*ax_*e) for e in(1,-1)];n_=(P[1][0]-P[0][0])*(P[2][2]-P[0][2])-(P[1][2]-P[0][2])*(P[2][0]-P[0][0]);q.poly(m,P if n_<0 else P[::-1])
def mihrab():   # محراب خشب بقوس وزخرفة مضاءة من الخلف، ومنبر صغير
    W_,H_=4.4,2.72;bx('lat',-W_/2,W_/2,0,.05,0,H_);bx('lat',-W_/2-.06,W_/2+.06,0,.34,H_,H_+.09)
    for x0,x1 in((-2.2,-1.62),(.98,1.12),(2.1,2.2),(-.72,-.62)): bx('lat',x0,x1,.05,.30,0,H_)
    for cx,w in((1.61,.98),(-1.17,.90)): bx('glowp',cx-w/2,cx+w/2,.05,.06,.10,H_-.05);AT(cx,.26,0,lattice,w,H_-.15,.20,'lat',.030,z=.10)
    n=20;r=.62;zc=1.62;cx=.18   # القوس
    A_=[(cx+math.cos(math.pi*i/n)*r,zc+math.sin(math.pi*i/n)*r*1.12) for i in range(n+1)]
    for i in range(n):
        a,b=A_[i],A_[i+1];o=lambda p:(cx+(p[0]-cx)*1.20,zc+(p[1]-zc)*1.20);q.poly('gwood',[(a[0],.31,a[1]),(b[0],.31,b[1]),(o(b)[0],.31,o(b)[1]),(o(a)[0],.31,o(a)[1])]);q.poly('lat',[(a[0],.31,a[1]),(a[0],-.30,a[1]),(b[0],-.30,b[1]),(b[0],.31,b[1])],True)
    for s in(-1,1): x=cx+s*r;x0,x1=sorted((x,x+s*.13));bx('gwood',x0,x1,.05,.31,0,zc);bx('lat',min(x,x-s*.004),max(x,x-s*.004),-.3,.3,0,zc)
    for i in range(16): x=cx-r+2*r*(i+.5)/16;zt=zc+math.sqrt(max(0,1-((x-cx)/r)**2))*r*1.12;bx('gwood',x-r/16+.004,x+r/16-.004,.052,.075,0,zt)
    bx('lat',cx-r*1.22,cx+r*1.22,.30,.32,2.44,2.60);bx('gwood',cx-r*1.15,cx+r*1.15,.32,.324,2.48,2.56)
    for i in range(12): x=-2.1+4.2*(i+.5)/12;P=[(x-.10,.345,H_+.045),(x,.345,H_+.015),(x+.10,.345,H_+.045),(x,.345,H_+.075)];q.poly('gwood',P[::-1])
def lantern():   # فانوس نحاسي داخل برواز مشغول
    bx('cwhi',-.30,.30,0,.012,1.32,2.22)
    for e in((-.36,-.27,1.26,2.28),(.27,.36,1.26,2.28),(-.27,.27,1.26,1.35),(-.27,.27,2.19,2.28)): bx('lat',e[0],e[1],0,.045,e[2],e[3])
    for sx in(-1,1):
        for sz in(-1,1): q.poly('lat',[(sx*.27,.03,1.77+sz*.42),(sx*.10,.03,1.77+sz*.42),(sx*.14,.03,1.77+sz*.33),(sx*.21,.03,1.77+sz*.30),(sx*.27,.03,1.77+sz*.20)][::(1 if sx*sz<0 else -1)])
    bx('brass',-.022,.022,.012,.03,1.42,2.10);tube('brass',[(0,.03,2.02),(0,.13,2.07),(0,.15,2.0)],.010,6);n=12
    for a,b,m in(((.02,1.98),(.055,1.93),'brass'),((.055,1.93),(.062,1.90),'brass'),((.058,1.90),(.066,1.80),'lampo'),((.066,1.80),(.062,1.66),'lampo'),((.064,1.66),(.05,1.62),'brass'),((.05,1.62),(.012,1.55),'brass')): cy(m,(0,.15,b[1]),(0,.15,a[1]),b[0],a[0],n=n,cap=True)
    LMP.append(None)
def qshelf():   # رف مصاحف خشب أسود
    w,h=.62,.82
    for x in(-w/2,w/2-.025): bx('lat',x,x+.025,0,.28,0,h)
    for z in(.06,.40,.74): bx('lat',-w/2,w/2,0,.28,z,z+.02)
    bx('lat',-w/2,w/2,0,.012,.06,h);[bx('mgreen' if (i+j)%4 else 'kred',-w/2+.05+.048*i,-w/2+.05+.048*i+.040,.04,.22,.08+.34*j,.08+.34*j+.24) for i in range(11) for j in(0,1)];AT(0,.285,0,lattice,w-.05,.13,.12,'lat',.016,z=.76)
def rehal():   # رحل ومصحف مغلق
    for s in(-1,1): q.mesh('mahd',[(-.13,s*.01,.10),(.13,s*.01,.10),(.13,s*.17,.36),(-.13,s*.17,.36),(-.13,s*.01-s*.018,.10),(.13,s*.01-s*.018,.10),(.13,s*.17-s*.018,.375),(-.13,s*.17-s*.018,.375)],[(0,1,2,3),(3,2,1,0),(7,6,5,4),(4,5,6,7),(2,3,7,6),(0,1,5,4)]);bx('mahd',-.13,.13,s*.10-.02,s*.10+.02,0,.12)
    bx('mgreen',-.09,.09,-.125,.125,.30,.345);fpic('quran',0,0,.3465,.17,.24,0)
def plch(n=1):   # كرسي بلاستيك أبيض (متراص)
    for k in range(n):
        z=.09*k
        if k==0: [tube('cwhi',[(x*.9,y*.9,.42),(x,y,0)],.018,6) for x in(-.22,.22) for y in(-.20,.22)]
        bx('cwhi',-.23,.23,-.20,.24,.41+z,.44+z);q.mesh('cwhi',[(-.21,-.20,.44+z),(.21,-.20,.44+z),(.19,-.30,.84+z),(-.19,-.30,.84+z),(-.21,-.22,.44+z),(.21,-.22,.44+z),(.19,-.32,.84+z),(-.19,-.32,.84+z)],[(3,2,1,0),(4,5,6,7),(3,7,6,2),(0,1,5,4),(1,2,6,5),(0,4,7,3)]);[bx('cwhi',s*.24-.025,s*.24+.025,-.22,.20,.62+z,.65+z) for s in(-1,1)]
def shoes(w=2.0,n=4,cols=8):
    for x in(-w/2,w/2-.03): bx('wdd',x,x+.03,0,.34,0,n*.28+.03)
    for k in range(n+1): bx('wdd',-w/2,w/2,0,.34,k*.28,k*.28+.025)
    for i in range(cols): bx('wdd',-w/2+w/cols*i-.008,-w/2+w/cols*i+.008,0,.33,0,n*.28)
def wudu(n=7,p=.85):   # صف وضوء: جدار أسود وحنفيات ومقاعد
    L=n*p;bx('blkt',-L/2,L/2,0,.12,0,1.25);bx('blkm',-L/2,L/2,0,.16,1.25,1.29);bx('blkt',-L/2,L/2,.12,.62,0,.05);bx('coolr2',-L/2+.1,L/2-.1,.30,.38,.05,.055)
    for i in range(n): x=-L/2+p*(i+.5);tube('chrome',[(x,.12,.82),(x,.24,.82),(x,.26,.76)],.014,8);cy('chrome',(x,.17,.83),(x,.17,.89),.02,n=8);bx('blkt',x-.19,x+.19,.80,1.14,0,.40);bx('blkm',x-.21,x+.21,.78,1.16,.40,.44)
def fridge7(): bx('blk2',-.34,.34,0,.62,0,1.95);bx('lblue',-.33,.33,.62,.625,1.66,1.92);bx('screenb',-.29,.29,.62,.626,.22,1.60);[cy(c,(-.22+.11*i,.40,.28+.33*j),(-.22+.11*i,.40,.48+.33*j),.032,n=8) for j in range(4) for i,c in enumerate(['btl','orangej','btl','kred','btl'])];cy('chrome',(.25,.66,.8),(.25,.66,1.2),.012,n=7)
# كراج
def loft(m,S_,smooth=True,cap=True):
    n=len(S_[0]);vs=[p for s in S_ for p in s];q.mesh(m,vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(S_)-1) for i in range(n)],smooth)
    if cap: q.poly(m,S_[0][::-1]);q.poly(m,S_[-1])
def wheel(x,y,r,w=.22):
    s=1 if y>0 else -1;cy('tyre',(x,y-s*w,r),(x,y,r),r,n=24);cy('csil',(x,y+s*.002,r),(x,y+s*.006,r),r*.66,n=20);cy('cblk',(x,y+s*.006,r),(x,y+s*.008,r),r*.56,n=20)
    for k in range(5): a=k*1.2566;P=[(x+math.cos(a+d)*r*l,y+s*.011,r+math.sin(a+d)*r*l) for d,l in((-.35,.12),(-.12,.6),(.12,.6),(.35,.12))];q.poly('csil',P if s<0 else P[::-1])
    cy('csil',(x,y,r),(x,y+s*.014,r),r*.14,n=10)
def car(c='cwhi',k='sedan'):   # المقدمة باتجاه +x
    if k=='sedan': L,W,wr,B,Cb=4.65,1.80,.32,[(-2.33,.46,.86,.70),(-2.30,.34,.96,.80),(-2.12,.26,1.01,.87),(-1.5,.20,1.01,.90),(-.4,.18,.96,.905),(.9,.18,.95,.90),(1.5,.19,.90,.89),(1.95,.23,.83,.86),(2.20,.29,.75,.79),(2.31,.40,.66,.68)],[(-1.98,.98,.72),(-1.45,1.24,.64),(-.95,1.41,.59),(-.35,1.455,.58),(.15,1.43,.585),(.62,1.26,.63),(1.22,.94,.74)]
    elif k=='suv': L,W,wr,B,Cb=4.85,1.95,.40,[(-2.43,.55,1.06,.84),(-2.38,.40,1.15,.92),(-2.2,.32,1.17,.96),(-1.5,.28,1.17,.975),(0,.26,1.15,.98),(1.0,.26,1.14,.975),(1.75,.28,1.10,.96),(2.18,.32,1.04,.92),(2.36,.40,.96,.86),(2.44,.52,.86,.76)],[(-2.38,1.10,.86),(-2.15,1.76,.76),(-1.2,1.86,.76),(.1,1.84,.76),(1.05,1.13,.86)]
    elif k=='van': L,W,wr,B,Cb=5.0,1.88,.34,[(-2.5,.36,1.15,.92),(-2.46,.26,1.18,.94),(-1.5,.22,1.18,.94),(1.4,.22,1.16,.94),(2.2,.24,1.02,.92),(2.46,.32,.86,.86),(2.5,.42,.72,.80)],[(-2.49,1.16,.90),(-2.36,1.92,.80),(-1.9,2.02,.80),(1.1,2.0,.80),(1.55,1.86,.79),(2.32,1.06,.86)]
    else: L,W,wr,B,Cb=6.0,2.06,.38,[(-3.0,.46,1.28,1.0),(-2.96,.32,1.30,1.03),(-1.5,.28,1.30,1.03),(1.7,.28,1.26,1.03),(2.55,.30,1.12,1.0),(2.92,.38,.96,.94),(3.0,.5,.80,.86)],[(-2.99,1.29,1.0),(-2.88,2.36,.90),(-2.4,2.50,.90),(1.3,2.48,.90),(1.8,2.30,.88),(2.66,1.18,.94)]
    S_=[]
    for x,zb,zs,h in B: S_.append([(x,-h*.86,zb),(x,h*.86,zb),(x,h,zb+.12),(x,h*1.01,(zb+zs)/2),(x,h*.985,zs-.07),(x,h*.90,zs),(x,-h*.90,zs),(x,-h*.985,zs-.07),(x,-h*1.01,(zb+zs)/2),(x,-h,zb+.12)])
    loft(c,S_);zs0=[b for b in B];zs=lambda x:next((a[2]+(b[2]-a[2])*(x-a[0])/(b[0]-a[0]) for a,b in zip(B,B[1:]) if a[0]<=x<=b[0]),B[-1][2])
    base=B[len(B)//2][3]*.92;T_=[(x,z,h) for x,z,h in Cb];low=lambda x:zs(x)-.02
    for (x0,z0,h0),(x1,z1,h1) in zip(T_,T_[1:]):   # زجاج جانبي وسقف
        up0=up1=abs(z1-z0)/(x1-x0)<.32
        for s in(-1,1):
            P=[(x0,s*base,low(x0)),(x1,s*base,low(x1)),(x1,s*h1,z1),(x0,s*h0,z0)];q.poly('cgls',P if s<0 else P[::-1])
        if up0 and up1: q.poly(c,[(x0,-h0,z0),(x1,-h1,z1),(x1,h1,z1),(x0,h0,z0)],True);[q.poly(c,(lambda P:P if s<0 else P[::-1])([(x0,s*h0*1.0,z0),(x0,s*(h0+.012),z0-.07),(x1,s*(h1+.012),z1-.07),(x1,s*h1,z1)][::-1])) for s in(-1,1)]
        else: q.poly('cgls',[(x0,-h0,z0),(x1,-h1,z1),(x1,h1,z1),(x0,h0,z0)],True)
    for f in((.30,) if k in('sedan','suv') else (.02,.26,.50,.72)):   # أعمدة النوافذ
        xa=T_[1][0]+(T_[-2][0]-T_[1][0])*(f if k not in('sedan','suv') else .48)
        for s in(-1,1): h=.02;P=[(xa-.05,s*(base+.006),low(xa)),(xa+.05,s*(base+.006),low(xa)),(xa+.05,s*(T_[len(T_)//2][2]+.012),T_[len(T_)//2][1]-.05),(xa-.05,s*(T_[len(T_)//2][2]+.012),T_[len(T_)//2][1]-.05)];q.poly(c,P if s<0 else P[::-1])
    xf,xr=B[-1][0],B[0][0];ax=L*.30;hw=B[len(B)//2][3]
    for s in(-1,1):
        for x in(ax,-ax): wheel(x,s*(hw+.012),wr);cy('cblk',(x,s*(hw-.02),wr+.02),(x,s*(hw+.008),wr+.02),wr*1.16,n=22)
        zl=B[-2][2]-.10;q.mesh('hlg',[(xf-.10,s*B[-2][3]*.98,zl-.10),(xf-.10,s*B[-2][3]*.98,zl+.02),(xf+.01,s*B[-1][3]*.62,zl-.02),(xf+.01,s*B[-1][3]*.62,zl-.12)],[(0,1,2,3),(3,2,1,0)]);zt=B[0][2]-.16;x0,x1=sorted((s*B[0][3]*.72,s*B[0][3]*1.02));bx('tlr',xr-.012,xr+.05,x0,x1,zt-.10,zt+.08);bx(c,.62 if k!='van' else 1.5,.76 if k!='van' else 1.62,min(s*hw,s*(hw+.17)),max(s*hw,s*(hw+.17)),low(.7)+.04,low(.7)+.16)
        bx('cblk',-ax+wr*1.2,ax-wr*1.2,min(s*hw*.98,s*(hw+.006)),max(s*hw*.98,s*(hw+.006)),B[3][1]+.02,B[3][1]+.10)
    bx('cblk',xf-.02,xf+.012,-B[-1][3]*.55,B[-1][3]*.55,B[-1][2]-.12,B[-1][2]-.02);bx('cblk',xf-.03,xf+.008,-B[-1][3]*.8,B[-1][3]*.8,B[-1][1]+.02,B[-1][1]+.10)
    AT(xf+.014,0,-90,lambda:pic('car_p',0,0,B[-1][1]+.02),z=0);AT(xr-.014,0,90,lambda:pic('car_p',0,0,B[0][1]+.12),z=0)
    if k in('bus','van'): t='bus_t' if k=='bus' else 'van_t';[AT(-.6,s*(hw+.016),0 if s>0 else 180,lambda:pic(t,0,0,.86 if k=='bus' else .74),z=0) for s in(-1,1)]
def bay(x0,x1,y0,y1,z,n,p,num0=None,sg=1):   # خطوط مواقف
    for i in range(n+1): x=x0+p*i;bx('ylin',x-.05,x+.05,y0,y1,z+.002,z+.005)
    for i in range(n):
        if num0 is not None and num0+i<=30: fpic('n%d'%(num0+i),x0+p*(i+.5),(y0+.45 if sg>0 else y1-.45),z+.006,.42,.42,0 if sg>0 else 180)
def tubel(x,y,z,ax='x',L=1.25,e=16): 
    a,b=((L/2,.07) if ax=='x' else (.07,L/2));bx('cwhi',x-a-.02,x+a+.02,y-b-.02,y+b+.02,z,z+.05);bx('lampg',x-a,x+a,y-b,y+b,z-.022,z);LMP.append((ZN,x,y,z-.04,2*a,2*b,e,(.90,.96,1)));[cy('blk2',(x+(a*.8*s if ax=='x' else 0),y+(b*.8*s if ax!='x' else 0),z+.05),(x+(a*.8*s if ax=='x' else 0),y+(b*.8*s if ax!='x' else 0),3.94),.006,n=4) for s in(-1,1)]
def gcol(x,y,s=.3,z0=GZ,z1=3.96):   # عمود الكراج بقاعدة صفراء
    F_=[Fr((x,y-s,0),(1,0,0),(0,-1,0)),Fr((x,y+s,0),(1,0,0),(0,1,0)),Fr((x-s,y,0),(0,1,0),(-1,0,0)),Fr((x+s,y,0),(0,1,0),(1,0,0))]
    for F in F_: wall(w_,F,Paint(lambda u,z:'coolr' if z<z0+.12 else 'yelc' if z<z0+.95 else 'gwl',(),(z0+.12,z0+.95)),-s,s,z0,z1)
    col(x-s,x+s,y-s,y+s,z0,z1)
def rduct(x0,x1,y,z,w=.7,h=.4,ax='x'):
    f=(lambda a,b,c,d,e,g_:bx('duct',a,b,c,d,e,g_)) if ax=='x' else (lambda a,b,c,d,e,g_:bx('duct',c,d,a,b,e,g_));f(x0,x1,y-w/2,y+w/2,z,z+h);k=x0+1.2
    while k<x1: f(k-.02,k+.02,y-w/2-.03,y+w/2+.03,z-.03,z+h+.03);k+=1.2
exec(compile(open(D7+'/in7b.py',encoding='utf8').read(),'in7b','exec'))

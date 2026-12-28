# مبنى مدارس الفرسان - النسخة الثانية (متر، X شرق، Y شمال). مبنية من صور الدرون والساحات
import bpy,math,random,json,os
from mathutils import Vector as V
D='D:/Downloads/Fursan_School/v4'
D5='D:/Downloads/Fursan_School/v7'
random.seed(7);SN='Fursan_V2'
S=bpy.data.scenes.get(SN) or bpy.data.scenes.new(SN);bpy.context.window.scene=S
for o in [o for o in bpy.data.objects if o.get('fv')]: bpy.data.objects.remove(o)
for c in [c for c in bpy.data.collections if c.name.startswith('FV_')]: bpy.data.collections.remove(c)
for blk in (bpy.data.meshes,bpy.data.curves,bpy.data.materials,bpy.data.cameras,bpy.data.lights,bpy.data.worlds):
    for m in [m for m in blk if m.name.startswith('FV_')]: blk.remove(m)
COL={}
def coll(n):
    if n not in COL: c=bpy.data.collections.new('FV_'+n);S.collection.children.link(c);COL[n]=c
    return COL[n]
def link(o,c): o['fv']=1;coll(c).objects.link(o);return o
def lin(c): return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
# ---------- الخامات. kind: نوع التفاصيل، ويستعمله الموقع أيضا
MAT=dict(  # اسم:(لون, خشونة, نوع, معدن)
 white=((.80,.795,.785),.8,'plaster'),grayw=((.60,.59,.58),.8,'plaster'),wallw=((.80,.795,.80),.85,'plaster'),wall2=((.60,.585,.60),.85,'plaster'),
 coral=((.86,.47,.33),.7,'siding'),coralp=((.90,.57,.40),.75,'plaster'),lime=((.90,.86,.52),.5,'fin'),purple=((.80,.70,.78),.5,'fin'),
 limew=((.87,.84,.53),.8,'plaster'),creamw=((.90,.77,.48),.8,'plaster'),taupe=((.575,.54,.555),.85,'panel'),beige=((.85,.82,.805),.85,'panel'),
 creamo=((.93,.80,.59),.8,'plaster'),plime=((.89,.89,.60),.75,'plaster'),nwall=((.60,.605,.635),.85,'plaster'),
 roof=((.66,.655,.645),.95,'roof'),cope=((.76,.77,.76),.7,'plain'),cap=((.60,.625,.61),.6,'plain'),
 granite=((.67,.67,.68),.35,'gtile'),gdark=((.10,.105,.11),.25,'gwall'),marble=((.90,.90,.89),.15,'marble'),mtrim=((.07,.11,.09),.15,'plain'),terrazzo=((.86,.855,.84),.4,'speck'),
 paver=((.55,.545,.54),.9,'paver'),conc=((.80,.79,.765),.88,'conc'),curb=((.74,.73,.71),.88,'conc'),grass=((.40,.55,.16),.95,'grass'),turf=((.40,.54,.215),.95,'turf'),
 green=((.30,.47,.365),0.3,'court'),red=((.565,.185,.24),0.32,'court'),lw=((.94,.94,.92),.6,'plain'),ly=((.93,.80,.30),.6,'plain'),
 fabric=((.80,.75,.67),.9,'fabric'),steelc=((.90,.88,.80),.45,'plain'),tilered=((.45,.22,.17),.7,'plain'),
 frame=((.27,.28,.29),.45,'plain'),sash=((.36,.37,.38),.4,'plain'),grille=((.93,.93,.92),.45,'plain'),door=((.70,.69,.68),.42,'plain'),dwood=((.22,.10,.07),.4,'plain'),
 metal=((.74,.75,.76),.35,'plain',.7),shutter=((.66,.675,.665),.45,'shutter'),acbox=((.86,.86,.84),.5,'plain'),acgrill=((.16,.16,.17),.6,'plain'),tank=((.86,.90,.96),.35,'plain'),
 blk=((.05,.05,.055),.4,'plain'),yel=((.96,.74,.05),.45,'plain'),wood=((.78,.57,.36),.55,'wood'),net=((.10,.48,.25),.8,'plain'),netw=((.92,.92,.92),.8,'plain'),rim=((.82,.16,.07),.4,'plain'),board=((.95,.95,.96),.2,'plain'),
 letters=((.97,.97,.97),.35,'plain'),lorange=((.70,.24,.05),.5,'plain'),flag=((.0,.42,.20),.7,'plain'),lampw=((1,.98,.92),.3,'plain'),
 glassA=((.05,.16,.36),.05,'glass'),glassB=((.06,.16,.33),.05,'glass'),glassD=((.05,.07,.08),.05,'glass'),
 steeld=((.40,.415,.43),.42,'plain',.35),spurple=((.40,.15,.47),.45,'plain'),sgreen=((.56,.72,.22),.45,'plain'),asph=((.36,.345,.33),.92,'asph'),mosaic=((.89,.89,.88),.35,'mosaic'),greige=((.57,.56,.575),.86,'plaster'),spink=((.50,.17,.40),.45,'plain'),sorange=((.80,.26,.06),.45,'plain'),tcap=((.87,.87,.87),.7,'plain'),kgreen=((.01,.21,.085),.7,'plain'),
 gsid=((.60,.61,.61),.75,'siding'),wpan=((.70,.69,.71),.85,'panel'),taupel=((.50,.515,.55),.8,'panel'),beigel=((.52,.53,.56),.8,'panel'),pad=((.25,.29,.36),.7,'plain'),byel=((.93,.85,.50),.8,'plaster'),bframe=((.66,.615,.645),.8,'plaster'),louv=((.83,.83,.82),.45,'plain'),kdark=((.22,.22,.23),.8,'plain'),leaf=((.17,.29,.08),.55,'plain'),leaf2=((.28,.40,.12),.55,'plain'),bark=((.42,.36,.28),.9,'plain'),orange=((.93,.27,.05),.4,'plain'),gold=((.62,.44,.10),.35,'plain',.5),glassC=((.45,.55,.55),.03,'clear'),dblue=((.42,.56,.70),.7,'plain'),
 ctile=((.86,.875,.885),.16,'ctile'),ftile=((.74,.735,.72),.2,'ftile'),ceil=((.84,.84,.83),.9,'ceil'),cbeige=((.86,.82,.72),.45,'plain'),mbeige=((.74,.66,.52),.2,'marble'),cwhite=((.89,.88,.85),.4,'plain'),fblk=((.045,.047,.05),.3,'plain'),fblue=((.05,.10,.30),.3,'plain'),fsky=((.35,.62,.82),.35,'plain'),btl=((.55,.72,.86),.12,'plain'),bcap=((.10,.35,.75),.4,'plain'),coolr=((.42,.44,.47),.5,'plain'),coolr2=((.30,.32,.35),.5,'plain'),crt=((.88,.87,.85),.75,'plain'),crtb=((.25,.48,.72),.6,'plain'),bask=((.16,.10,.08),.6,'plain'),kred=((.62,.04,.05),.2,'plain'),pinkc=((.78,.25,.58),.4,'plain'),sn1=((.80,.13,.12),.35,'plain'),sn2=((.93,.72,.12),.35,'plain'),sn3=((.20,.42,.74),.35,'plain'),sn4=((.42,.18,.50),.35,'plain'),sn5=((.50,.30,.16),.35,'plain'),rowg=((.86,.92,.84),.6,'plain'),screenb=((.02,.022,.026),.06,'plain'),alud=((.09,.10,.11),.35,'plain'),led=((1,.98,.94),.4,'plain'),
 cwh=((.785,.785,.795),.82,'plaster'),cwh2=((.55,.58,.645),.82,'plaster'),cmv=((.625,.61,.645),.82,'plaster'),gfl=((.62,.625,.635),.22,'gfloor'),barr=((.66,.29,.27),.5,'plain'),binc=((.80,.70,.54),.6,'plain'),soff=((.47,.47,.50),.85,'plaster'),goldp=((.80,.70,.52),.4,'plain'),mbrick=((.62,.25,.55),.5,'plain'),lbrick=((.66,.80,.27),.5,'plain'),sgreen2=((.46,.62,.17),.45,'plain'),spink2=((.42,.12,.34),.45,'plain'),binb=((.12,.25,.62),.5,'plain'),bing=((.16,.42,.22),.5,'plain'),cgrey=((.655,.65,.68),.8,'panel'),cgrey2=((.55,.58,.645),.8,'panel'),cgrey3=((.755,.755,.77),.8,'panel'),nwall2=((.47,.50,.56),.8,'plaster'),brown=((.45,.33,.22),.8,'plain'),htile=((.87,.88,.885),.15,'htile'),ytile=((.93,.80,.38),.18,'htile'),hwall=((.69,.715,.755),.75,'plain'),gdoor=((.60,.615,.625),.4,'plain'),gdoor2=((.52,.535,.545),.4,'plain'),linen=((.79,.75,.67),.5,'plain'),orangej=((.95,.48,.05),.25,'plain'),purpj=((.42,.03,.13),.2,'plain'),mgreen=((.07,.30,.13),.45,'plain'),lblue=((.18,.42,.75),.45,'plain'),silv=((.60,.62,.645),.3,'plain'),redl=((.72,.14,.14),.6,'plain'),crt2=((.58,.76,.88),.7,'plain'),coolrb=((.36,.44,.54),.45,'plain'),peach=((.80,.64,.50),.5,'plain'),fblue2=((.04,.16,.45),.3,'plain'),orange2=((.88,.30,.20),.45,'plain'),lime2=((.70,.90,.12),.35,'plain'))
M={}
def mkmat(n):
    d=MAT[n];rgb,ro,kind=d[:3];m=bpy.data.materials.new('FV_'+n);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links
    p=next(x for x in N if x.type=='BSDF_PRINCIPLED');c=lin(rgb);p.inputs['Roughness'].default_value=ro;p.inputs['Metallic'].default_value=d[3] if len(d)>3 else 0;m.diffuse_color=(*c,1)
    def node(t,**k):
        x=N.new('ShaderNode'+t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def mth(op,a,b=None,cc=None):
        x=node('Math',operation=op)
        for i,v in enumerate((a,b,cc)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L.new(v,x.inputs[i])
        return x.outputs[0]
    if kind=='glass':
        p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=.55;p.inputs['Coat Weight'].default_value=1;p.inputs['Emission Color'].default_value=(1,.62,.3,1);p.inputs['Emission Strength'].default_value=0;return m
    if kind=='clear':
        p.inputs['Base Color'].default_value=(*c,1);p.inputs['Alpha'].default_value=.10;p.inputs['Metallic'].default_value=0;return m
    if kind=='fabric':
        N.clear();o=node('OutputMaterial');mx=node('MixShader');a=node('BsdfDiffuse');t=node('BsdfTranslucent');a.inputs[0].default_value=(*c,1);t.inputs[0].default_value=(*c,1);mx.inputs[0].default_value=.42
        L.new(a.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);return m
    if kind=='plain':
        p.inputs['Base Color'].default_value=(*c,1)
        if n=='led': p.inputs['Emission Color'].default_value=(1,.98,.94,1);p.inputs['Emission Strength'].default_value=5
        if n in('letters','lampw'): p.inputs['Emission Color'].default_value=(1,.95,.86,1);p.inputs['Emission Strength'].default_value=0
        return m
    g=node('NewGeometry');sp=node('SeparateXYZ');L.new(g.outputs['Position'],sp.inputs[0]);sn=node('SeparateXYZ');L.new(g.outputs['True Normal'],sn.inputs[0])
    isx=mth('GREATER_THAN',mth('ABSOLUTE',sn.outputs[0]),.6);isz=mth('GREATER_THAN',mth('ABSOLUTE',sn.outputs[2]),.6)
    u=mth('ADD',mth('MULTIPLY',sp.outputs[1],isx),mth('MULTIPLY',sp.outputs[0],mth('SUBTRACT',1,isx)));v=mth('ADD',mth('MULTIPLY',sp.outputs[1],isz),mth('MULTIPLY',sp.outputs[2],mth('SUBTRACT',1,isz)))
    uv=node('CombineXYZ');L.new(u,uv.inputs[0]);L.new(v,uv.inputs[1])
    nz=node('TexNoise');nz.inputs['Scale'].default_value=.6;nz.inputs['Detail'].default_value=7;L.new(g.outputs['Position'],nz.inputs['Vector'])
    r=node('ValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7;amt={'grass':.45,'turf':.2,'roof':.14,'paver':.15,'asph':.1}.get(kind,.05)
    r.color_ramp.elements[0].color=(*[x*(1-amt) for x in c],1);r.color_ramp.elements[1].color=(*[min(1,x*(1+amt*.6)) for x in c],1);L.new(nz.outputs['Fac'],r.inputs[0]);out=r.outputs[0]
    def brick(w,h,mort,col,off=.5):
        b=node('TexBrick');b.offset=off;b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=w;b.inputs['Row Height'].default_value=h;b.inputs['Mortar Size'].default_value=mort;b.inputs['Mortar Smooth'].default_value=.1;L.new(uv.outputs[0],b.inputs['Vector']);return b.outputs['Fac'],col
    TX={'plaster':('stucco',1.6,.004),'panel':('stucco',1.6,.004),'bigpanel':('stucco',2.2,.004),'gfloor':('granite',.85,0),'gtile':('granite',1.1,0),'gwall':('granite',.8,0),'speck':('granite',.9,0),'paver':('conc',2.2,.003),'conc':('conc',3,.004),'roof':('conc',3,.004),'asph':('asphalt',1.7,.006),'turf':('turf',.95,.012),'grass':('turf',.95,.012),'court':('court',1.4,.0012),'wood':('wood',1.0,.002),'fabric':('fabric',.8,.001),'siding':('stucco',2.4,.0015),'fin':('stucco',2.4,.0012)}.get(kind);NRM=None
    if TX:
        def tim(f):
            t=node('TexImage');t.image=bpy.data.images.load(D+'/tex/'+f+'.png',check_existing=True);t.image.colorspace_settings.name='Non-Color';sc=node('VectorMath');sc.operation='SCALE';sc.inputs['Scale'].default_value=1/TX[1];L.new(uv.outputs[0],sc.inputs[0]);L.new(sc.outputs[0],t.inputs[0]);return t.outputs[0]
        al=node('SeparateColor');L.new(tim(TX[0]),al.inputs[0]);k=mth('MULTIPLY',al.outputs[2],2.0);mx=node('Mix',data_type='RGBA');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.0 if kind not in('gtile','gwall','speck') else .75;L.new(out,mx.inputs[6]);cc=node('CombineColor')
        for i in range(3): L.new(k,cc.inputs[i])
        L.new(cc.outputs[0],mx.inputs[7]);out=mx.outputs[2]
        if TX[2]: bp=node('Bump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=TX[2];L.new(tim(TX[0]+'_h'),bp.inputs['Height']);NRM=bp.outputs[0]
    J=None
    if kind=='panel': J=brick(5.2,1.95,.017,(1,.97,.88) if n!='wpan' else tuple(min(1,x*1.35) for x in c),.37)
    if kind=='bigpanel': J=brick(5.0,40,.02,tuple(x*.6 for x in c),0)
    if kind=='gtile': J=brick(1.2,.6,.006,tuple(x*.55 for x in c),0)
    if kind=='gfloor': J=brick(.6,.4,.005,tuple(x*.6 for x in c),.5)
    if kind=='gwall': J=brick(.62,.42,.008,tuple(x*2.2 for x in c),0)
    if kind=='ctile': J=brick(.30,.20,.004,tuple(x*.72 for x in c),0)
    if kind=='htile': J=brick(.20,.20,.005,tuple(x*.75 for x in c),0)
    if kind=='ftile': J=brick(.60,.60,.006,tuple(x*.45 for x in c),0)
    if kind=='ceil': J=brick(.60,.60,.012,tuple(x*.6 for x in c),0)
    if kind=='marble': J=brick(1.0,1.0,.004,tuple(x*.7 for x in c),0)
    if kind=='paver': J=brick(.4,.2,.012,tuple(x*.55 for x in c))
    if kind=='conc': J=brick(2.5,2.5,.01,tuple(x*.55 for x in c),0)
    if kind=='roof': J=brick(1.2,30,.01,tuple(x*.75 for x in c),0)
    if kind=='siding': J=(mth('GREATER_THAN',mth('FRACT',mth('DIVIDE',v,.17)),.9),tuple(x*.62 for x in c))
    if kind=='shutter': J=(mth('GREATER_THAN',mth('FRACT',mth('DIVIDE',v,.12)),.85),tuple(x*.5 for x in c))
    if kind=='fin': J=(mth('GREATER_THAN',mth('FRACT',mth('DIVIDE',mth('ADD',v,.35),1.86)),.984),tuple(x*.45 for x in c))
    if J:
        mx=node('Mix',data_type='RGBA');L.new(J[0],mx.inputs[0]);L.new(out,mx.inputs[6]);mx.inputs[7].default_value=(*J[1],1);out=mx.outputs[2]
    if kind=='turf':
        mx=node('Mix',data_type='RGBA');L.new(mth('GREATER_THAN',mth('FRACT',mth('DIVIDE',u,3.8)),.5),mx.inputs[0]);L.new(out,mx.inputs[6]);mx.inputs[7].default_value=(*[x*.42 for x in c],1);out=mx.outputs[2]
    if kind=='mosaic':   # موزاييك: حصى رمادي متفرق على أبيض
        def vor(f,sc): q=node('TexVoronoi');q.feature=f;q.voronoi_dimensions='2D';q.inputs['Scale'].default_value=sc;L.new(uv.outputs[0],q.inputs['Vector']);return q
        a_=vor('F1',7.5);b_=vor('DISTANCE_TO_EDGE',7.5);sx_=node('SeparateColor');L.new(a_.outputs['Color'],sx_.inputs[0])
        mk=mth('MULTIPLY',mth('GREATER_THAN',sx_.outputs[0],.52),mth('GREATER_THAN',b_.outputs[0],.10));mx=node('Mix',data_type='RGBA');L.new(mk,mx.inputs[0]);L.new(out,mx.inputs[6]);cr=node('ValToRGB');cr.color_ramp.elements[0].color=(.13,.13,.14,1);cr.color_ramp.elements[1].color=(.42,.41,.41,1);L.new(sx_.outputs[1],cr.inputs[0]);L.new(cr.outputs[0],mx.inputs[7]);out=mx.outputs[2]
    def mul(a_,b_):
        mx=node('Mix',data_type='RGBA');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(a_,mx.inputs[6]);L.new(b_,mx.inputs[7]);return mx.outputs[2]
    if kind=='paver':
        b=node('TexBrick');b.offset=.5;b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.4;b.inputs['Row Height'].default_value=.2;b.inputs['Mortar Size'].default_value=0;b.inputs['Color1'].default_value=(.42,.42,.44,1);b.inputs['Color2'].default_value=(1.15,1.12,1.08,1);L.new(uv.outputs[0],b.inputs['Vector']);out=mul(out,b.outputs['Color'])
    if kind in('plaster','panel','siding','fin','bigpanel'):
        cx=node('CombineXYZ');L.new(mth('MULTIPLY',u,1.7),cx.inputs[0]);L.new(mth('MULTIPLY',v,.13),cx.inputs[1]);nn=node('TexNoise');nn.inputs['Scale'].default_value=1;nn.inputs['Detail'].default_value=5;nn.inputs['Roughness'].default_value=.62;L.new(cx.outputs[0],nn.inputs['Vector']);rr=node('ValToRGB');E0,E1=rr.color_ramp.elements;E0.position=.36;E1.position=.56;E0.color=(.885,.875,.86,1);E1.color=(1,1,1,1);L.new(nn.outputs['Fac'],rr.inputs[0]);out=mul(out,rr.outputs[0])
    L.new(out,p.inputs['Base Color'])
    if NRM: L.new(NRM,p.inputs['Normal'])
    return m
for n in MAT: M[n]=mkmat(n)
# ---------- مجمّع الأشكال
class Geo:
    def __init__(s): s.v=[];s.f=[];s.m=[];s.names=[];s.sm=[]
    def mi(s,n):
        if n not in s.names: s.names.append(n)
        return s.names.index(n)
    def poly(s,mt,pts,smooth=False): b=len(s.v);s.v+=[tuple(p) for p in pts];s.f.append(tuple(range(b,b+len(pts))));s.m.append(s.mi(mt));s.sm.append(smooth)
    def mesh(s,mt,vs,fs,smooth=False):
        b=len(s.v);s.v+=[tuple(p) for p in vs];k=s.mi(mt)
        for f in fs: s.f.append(tuple(b+i for i in f));s.m.append(k);s.sm.append(smooth)
    def box(s,mt,x0,x1,y0,y1,z0,z1,top=None):
        vs=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)];s.mesh(mt,vs,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);s.mesh(top or mt,vs,[(4,5,6,7)])
    def cyl(s,mt,a,b,r,r2=None,n=14,cap=True):
        a=V(a);b=V(b);r2=r if r2 is None else r2;d=(b-a).normalized();u=d.orthogonal().normalized();w=d.cross(u);R=range(n);c=[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n)) for i in R]
        vs=[a+(u*p+w*q)*r for p,q in c]+[b+(u*p+w*q)*r2 for p,q in c];s.mesh(mt,vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in R],True)
        if cap: s.poly(mt,vs[:n][::-1]);s.poly(mt,vs[n:])
    def tomesh(s,name):
        me=bpy.data.meshes.new('FV_'+name);me.from_pydata(s.v,[],s.f)
        for n in s.names: me.materials.append(M[n])
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',s.sm);me.update();return me
    def obj(s,name,c): return link(bpy.data.objects.new('FV_'+name,s.tomesh(name)),c)
CANT=[]
class Fr:
    def __init__(s,O,U,N): s.O=V(O);s.U=V(U);s.N=V(N);s.flip=(s.U.cross(V((0,0,1)))).dot(s.N)<0
    def p(s,u,n,z): return s.O+s.U*u+s.N*n+V((0,0,z))
def fpoly(g,F,mt,pts):   # نقاط (u,n,z) بترتيب عكس الساعة عند النظر من الخارج
    q=[F.p(*k) for k in pts];g.poly(mt,q[::-1] if F.flip else q)
def fquad(g,F,mt,u0,u1,z0,z1,n=0): fpoly(g,F,mt,[(u0,n,z0),(u1,n,z0),(u1,n,z1),(u0,n,z1)])
def fbox(g,F,mt,u0,u1,n0,n1,z0,z1,back=False):
    for q in ([(u0,n1,z0),(u1,n1,z0),(u1,n1,z1),(u0,n1,z1)],[(u0,n0,z0),(u0,n1,z0),(u0,n1,z1),(u0,n0,z1)],[(u1,n1,z0),(u1,n0,z0),(u1,n0,z1),(u1,n1,z1)],[(u0,n1,z1),(u1,n1,z1),(u1,n0,z1),(u0,n0,z1)],[(u0,n0,z0),(u1,n0,z0),(u1,n1,z0),(u0,n1,z0)]): fpoly(g,F,mt,q)
    if back: fpoly(g,F,mt,[(u1,n0,z0),(u0,n0,z0),(u0,n0,z1),(u1,n0,z1)])
def window(g,F,mt,u,z,w,h,st='front',dep=None):
    if st=='hole': return
    dep=dep or {'cantb':.3,'cantin':.3,'barwin':.3,'front':.22,'court':.16,'grill':.16,'door':.16,'wood':.12,'cant':.6}[st];a,b,c,d=u-w/2,u+w/2,z,z+h
    for q in ([(a,0,c),(b,0,c),(b,-dep,c),(a,-dep,c)],[(a,-dep,d),(b,-dep,d),(b,0,d),(a,0,d)],[(a,0,c),(a,-dep,c),(a,-dep,d),(a,0,d)],[(b,-dep,c),(b,0,c),(b,0,d),(b,-dep,d)]): fpoly(g,F,mt,q)
    n0,n1=-dep,-dep+.06
    if st=='door':   # باب معدني سادة: حلق رفيع، درفة أو درفتان، مقبض، ولمبة فوقه
        for q in((a-.05,a,c,d+.05),(b,b+.05,c,d+.05),(a-.05,b+.05,d,d+.05)): fbox(g,F,'door',q[0],q[1],-.02,.022,q[2],q[3])
        fquad(g,F,'gdoor2',a,b,c,d,-dep);LV=[(a+.008,u-.004),(u+.004,b-.008)] if w>1.3 else [(a+.008,b-.008)]
        for li,(l0,l1) in enumerate(LV):
            fbox(g,F,'door',l0,l1,-dep,-dep+.05,c+.012,d-.008);nn=-dep+.05;hs=1 if (li==0 and len(LV)==2) else -1;hx=(l1-.075) if hs>0 else (l0+.075)
            fbox(g,F,'metal',hx-.022,hx+.022,nn,nn+.01,c+.93,c+1.15);fbox(g,F,'metal',min(hx,hx-hs*.12),max(hx,hx-hs*.12),nn+.035,nn+.052,c+1.04,c+1.062)
            ex=l0 if hs>0 else l1
            for zz in(.25,1.1,1.95): fbox(g,F,'metal',ex-.012,ex+.012,nn,nn+.014,c+zz-.05,c+zz+.05)
        fbox(g,F,'metal',u-.13,u+.13,0,.10,d+.42,d+.54);fbox(g,F,'lampw',u-.11,u+.11,.01,.09,d+.405,d+.42)
        return
    if st=='cantb':
        for e in((a,a+.07,c,d),(b-.07,b,c,d),(a,b,c,c+.07),(a,b,d-.07,d)): fbox(g,F,'alud',e[0],e[1],-.26,-.16,e[2],e[3],True)
        nk=3 if w>2 else 1
        for i_ in range(1,nk): k_=a+(b-a)*i_/nk;fbox(g,F,'alud',k_-.05,k_+.05,-.26,-.16,c,d,True)
        zt=c+h*.27;fbox(g,F,'alud',a,b,-.26,-.16,zt-.035,zt+.035,True)
        for i_ in range(nk):
            k0,k1=a+(b-a)*i_/nk+.05,a+(b-a)*(i_+1)/nk-.05;fquad(g,F,'glassC',k0,k1,zt+.03,d-.07,-.21)
            if nk>1:
                um=(k0+k1)/2+.05;fquad(g,F,'board',um-.12,um+.12,zt+.02,zt+.37,-.15)
                for j_ in range(5): fquad(g,F,'sorange' if j_%2 else 'cap',um-.085,um+.02+.012*j_,zt+.07+j_*.052,zt+.095+j_*.052,-.146)
        m_=max(3,round(w/.30));p_=(w-.04)/m_
        for i2 in range(m_):
            um=a+.02+p_*(i2+.5)
            for sg in(-1,1):
                Zz=[0,.05,.13,.80,.88,1];X_=[um+sg*(.016+o*(p_/2-.032)) for o in(1,1,0,0,1,1)]
                for j_ in range(5): g.cyl('grille',F.p(X_[j_],-.04,c+h*Zz[j_]),F.p(X_[j_+1],-.04,c+h*Zz[j_+1]),.012,n=6,cap=False)
        for z_ in(c+.015,d-.015): g.cyl('grille',F.p(a,-.04,z_),F.p(b,-.04,z_),.013,n=6)
        return
    if st=='barwin':   # شباك مقصف الابتدائي: إطار غامق وشبك أبيض بدون مظلة
        for e in((a,a+.07,c,d),(b-.07,b,c,d),(a,b,c,c+.07),(a,b,d-.07,d)): fbox(g,F,'alud',e[0],e[1],-.24,-.14,e[2],e[3],True)
        m_=5;p_=(w-.04)/m_
        for i2 in range(m_):
            um=a+.02+p_*(i2+.5)
            for sg in(-1,1):
                Zz=[0,.05,.13,.72,.82,1];X_=[um+sg*(.016+o*(p_/2-.032)) for o in(1,1,0,0,1,1)]
                for j_ in range(5): g.cyl('grille',F.p(X_[j_],-.05,c+h*Zz[j_]),F.p(X_[j_+1],-.05,c+h*Zz[j_+1]),.012,n=6,cap=False)
        for z_ in(c+.015,d-.015): g.cyl('grille',F.p(a,-.05,z_),F.p(b,-.05,z_),.013,n=6)
        return
    if st in('cant','cantin'):   # شباك مقصف: رفوف وبضاعة وكاونتر وستارة ومظلة مخططة
        if st=='cantin':   # شباك بيع مفتوح: ألمنيوم غامق، زجاج وشبك فوق وفتحات تحت
            zt=c+.46;nk=3 if w>2.5 else 2;K3=[a+(b-a)*i/nk for i in range(nk+1)]
            for e in((a,b,c,c+.05),(a,b,d-.06,d),(a,b,zt-.03,zt+.03)): fbox(g,F,'alud',e[0],e[1],-.22,-.14,e[2],e[3],True)
            for i_,k_ in enumerate(K3): e0=a if i_==0 else b-.06 if i_==nk else k_-.035;fbox(g,F,'alud',e0,e0+(.06 if i_ in(0,nk) else .07),-.22,-.14,c,d,True)
            for i_ in range(nk):
                k0,k1=K3[i_]+.05,K3[i_+1]-.05;fquad(g,F,'glassC',k0,k1,zt+.03,d-.06,-.18);m_=max(2,round((k1-k0)/.24));p_=(k1-k0)/m_
                for i2 in range(m_):
                    um=k0+p_*(i2+.5)
                    for sg in(-1,1):
                        Zz=[0,.18,.30,.70,.82,1];X_=[um+sg*(.014+o*(p_/2-.03)) for o in(0,0,1,1,0,0)]
                        for j_ in range(5): g.cyl('grille',F.p(X_[j_],-.08,zt+(d-zt)*Zz[j_]),F.p(X_[j_+1],-.08,zt+(d-zt)*Zz[j_+1]),.008,n=5,cap=False)
        else: fquad(g,F,'wallw',a,b,c,d,-dep)
        for kz in(.42,.8) if st=='cant' else ():
            fbox(g,F,'board',a,b,-dep,-dep+.24,c+kz,c+kz+.025)
        for kz in(0,.445,.825) if st=='cant' else ():
            x=a+.06
            while x<b-.14:
                ww=random.uniform(.08,.17);fbox(g,F,random.choice(['spurple','sgreen','yel','board','rim','tank']),x,x+ww,-dep+.03,-dep+.2,c+kz,c+kz+random.uniform(.13,.28 if kz<.8 else .22));x+=ww+random.uniform(.015,.05)
        if st=='cant': fbox(g,F,'shutter',a,b,-.14,-.10,d-.22,d)
        fbox(g,F,'marble',a-.12,b+.12,-.12 if st=='cant' else 0,.30,c-.06,c)
        for q in((a-.07,a),(b,b+.07)): fbox(g,F,'spurple',q[0],q[1],0,.04,c,d+.07)
        n=11;W0=a-.18;pw=(b-a+.36)/n
        for i in range(n):
            mm=['spurple','board','sgreen','board'][i%4];x0,x1=W0+i*pw,W0+(i+1)*pw
            fpoly(g,F,mm,[(x0,.78,d+.12),(x1,.78,d+.12),(x1,.02,d+.42),(x0,.02,d+.42)]);fpoly(g,F,mm,[(x1,.78,d+.115),(x0,.78,d+.115),(x0,.02,d+.415),(x1,.02,d+.415)]);fbox(g,F,mm,x0,x1,.765,.78,d-.04,d+.12,True)
        CANT.append((F,u,d+.62));return
    if st=='wood':
        fquad(g,F,'dwood',a,b,c,d,-dep)
        for k in(a,b-.1,u-.05): fbox(g,F,'dwood',k,k+.1,n0,n1+.03,c,d)
        fbox(g,F,'dwood',a,b,n0,n1+.03,d-.1,d)
        for s in(0,1):
            m0=(a+.1 if s==0 else u+.05);m1=(u-.05 if s==0 else b-.1);mm=(m0+m1)/2
            for k in range(3): fbox(g,F,'dwood',mm-.02-.25,mm+.27,n0,n0+.03,c+.18+k*.78,c+.82+k*.78);fquad(g,F,'glassD',mm-.2,mm+.2,c+.24+k*.78,c+.76+k*.78,n0+.034)
            fbox(g,F,'metal',(u-.16 if s==0 else u+.13),(u-.13 if s==0 else u+.16),n0,n1+.08,c+.85,c+1.5)
        return
    fquad(g,F,random.choice(['glassA','glassA','glassB']),a,b,c,d,-dep)
    t=.065
    for q in [(a,b,c,c+t),(a,b,d-t,d),(a,a+t,c,d),(b-t,b,c,d)]: fbox(g,F,'frame',q[0],q[1],n0,n1,q[2],q[3])
    if st=='front' and w>1.2:
        zt=c+h*.27;fbox(g,F,'frame',a,b,n0,n1,zt-t/2,zt+t/2);k1,k2=a+w*.36,b-w*.36
        for k in(k1,k2): fbox(g,F,'frame',k-t/2,k+t/2,n0,n1,c,d)
        s0,s1,zb,ztp=k1+t/2,k2-t/2,zt+t/2,d-t
    elif w>1.0:
        zt=c+h*.27;fbox(g,F,'frame',a,b,n0,n1,zt-t/2,zt+t/2);fbox(g,F,'frame',u-t/2,u+t/2,n0,n1,c,d);s0,s1,zb,ztp=a+t,u-t/2,zt+t/2,d-t
    else: s0,s1,zb,ztp=a+t,b-t,c+t,d-t
    ang=0 if st=='grill' or random.random()<.86 else random.uniform(.22,.4);HH=ztp-zb   # درفة قلابة للخارج
    P=lambda uu,k,e:F.p(uu,n1-.01+math.sin(ang)*k*HH+e*math.cos(ang),ztp-math.cos(ang)*k*HH+e*math.sin(ang));r=.045
    if ang: q=[P(s0,1,.012),P(s1,1,.012),P(s1,0,.012),P(s0,0,.012)];g.poly('glassA',q[::-1] if F.flip else q)
    for (u0,k0,u1,k1) in [(s0,0,s0+r,1),(s1-r,0,s1,1),(s0,0,s1,r/HH),(s0,1-r/HH,s1,1)]:
        vs=[P(u0,k1,.0),P(u1,k1,.0),P(u1,k0,.0),P(u0,k0,.0),P(u0,k1,.03),P(u1,k1,.03),P(u1,k0,.03),P(u0,k0,.03)];fs=[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0)]
        g.mesh('sash',vs,[f[::-1] for f in fs] if F.flip else fs)
    if st=='grill':   # شبك أبيض بحلقات سداسية متطاولة
        n=max(2,round(w/.24));pt=w/n;bw=.011;Z=[0,.13,.24,.76,.87,1];O=[0,0,1,1,0,0]
        for i in range(n):
            um=a+pt*(i+.5)
            for sg in(-1,1):
                X=[um+sg*(.018+o*(pt/2-.036)) for o in O]
                for j in range(5):
                    z0,z1=c+h*Z[j],c+h*Z[j+1];fpoly(g,F,'grille',[(X[j]-bw,-.03,z0),(X[j]+bw,-.03,z0),(X[j+1]+bw,-.03,z1),(X[j+1]-bw,-.03,z1)])
        for z0 in(c+.02,d-.045): fbox(g,F,'grille',a,b,-.045,-.028,z0,z0+.025)
class Paint:
    def __init__(s,f,us=(),zs=()): s.f=f;s.us=us;s.zs=zs
TWO={}
def wall(g,F,mt,u0,u1,z0,z1,wins=(),st='front'):
    if isinstance(mt,str) and mt in TWO: a_m,b_m=TWO[mt];mt=Paint(lambda u,z:a_m if z<2.35 else b_m,(),(2.35,))
    W_=[tuple(w)+((st,) if len(w)==4 else ()) for w in wins if u0-.01<w[0]<u1+.01]
    us=sorted({u0,u1}|{round(w[0]+s*w[2]/2,4) for w in W_ for s in(-1,1)});zs=sorted({z0,z1}|{round(e,4) for w in W_ for e in(w[1],w[1]+w[3])})
    if isinstance(mt,Paint): us=sorted(set(us)|{e for e in mt.us if u0<e<u1});zs=sorted(set(zs)|{e for e in mt.zs if z0<e<z1})
    for i in range(len(us)-1):
        for j in range(len(zs)-1):
            cu=(us[i]+us[i+1])/2;cz=(zs[j]+zs[j+1])/2
            if any(abs(cu-w[0])<w[2]/2 and w[1]<cz<w[1]+w[3] for w in W_): continue
            fquad(g,F,mt.f(cu,cz) if isinstance(mt,Paint) else mt,us[i],us[i+1],zs[j],zs[j+1])
    for w in W_: window(g,F,mt.f(w[0],w[1]+w[3]/2) if isinstance(mt,Paint) else mt,*w)
FL=3.6;SILL=1.35;WH=1.55;CS=1.0;CWH=1.35;H=19.6;HT=23.4;W=106.0;SETB=4.6;DEP=45.0;CY=15.5;XW=15.5;MX0,MX1=45.0,61.0;MY=30.5;YR=28.0;ZC=3.45;NW=43.5;EA=10.4
rows=lambda us,ks,w=2.35,h=WH:[(u,SILL+FL*k,w,h) for u in us for k in ks]
south=lambda x,y:Fr((x,y,0),(1,0,0),(0,-1,0))
# ================= الواجهة =================
g=Geo()
def cornice(x0,x1,y0,y1,e=.35,z=H-.55): g.box('cap',x0-e*.5,x1+e*.5,y0-e,y1,z,z+.42);g.box('cap',x0-e*.5-.06,x1+e*.5+.06,y0-e-.06,y1,z+.42,z+.55,'cope')
def fin(F,mt,u,z0,z1,w=.15,d=.27):   # مقطع مشطوف
    w2=w*.62;P=[(u-w,0),(u-w,d*.55),(u-w2,d),(u+w2,d),(u+w,d*.55),(u+w,0)]
    for i in range(5): a,b=P[i],P[i+1];fpoly(g,F,mt,[(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)])
    fpoly(g,F,mt,[(p[0],p[1],z0) for p in P])
def FLD(F,us,z,n=.02):   # كشاف مربع
    for u in us: fbox(g,F,'steeld',u-.04,u+.04,0,n+.02,z+.1,z+.16);fbox(g,F,'kdark',u-.2,u+.2,n,n+.12,z-.12,z+.14,True);fbox(g,F,'lampw',u-.15,u+.15,n+.12,n+.126,z-.08,z+.1)
def block(x0,x1,mt,cols):
    F=south(x0,0);L=x1-x0;us=[c*L for c in cols];w=2.35;zt=SILL+4*FL+WH+.14;ue=sorted(e for c in us for e in(c-w/2-.36,c+w/2+.36));wall(g,F,Paint(lambda u,z:'white' if z<zt and any(abs(u-c)<w/2+.36 for c in us) else 'grayw',ue,(zt,)),0,L,0,H-.55,rows(us,range(5),w));FLD(F,[ue[1]+.15,ue[2]+.4,ue[-2]-.4,L-.5],H-.85,.30)
    # مجموعات شرائح كاملة بين النوافذ، وقصيرة فوقها
    ed=[0]+[e for c in us for e in(c-w/2-.36,c+w/2+.36)]+[L]
    for i in range(0,len(ed),2):
        a,b=ed[i],ed[i+1];n=max(1,round((b-a)/.56))
        for k in range(n): fin(F,mt,a+(b-a)*(k+.5)/n,.0,H-.55)
    for c in us:
        a,b=c-w/2-.36,c+w/2+.36;n=round((b-a)/.56)
        for k in range(n): fin(F,mt,a+(b-a)*(k+.5)/n,zt,H-.55)
    for x,N in((x0,-1),(x1,1)): wall(g,Fr((x,0,0),(0,1,0),(N,0,0)),'grayw',0,SETB,0,H-.55)
    cornice(x0,x1,0,SETB)
E5=5.5;A=[.143,.38,.665,.876];Bc=[.155,.497,.83]
block(E5,26,'lime',A);block(33.5,49,'purple',Bc);block(57,72.5,'purple',[1-b for b in Bc][::-1]);block(80,100.5,'lime',[.12,.325,.625,.86])
PF=.75   # منسوب أرضية المداخل
def recess(x0,x1,cx0,cx1,cols,pw):
    y=2.0;F=south(x0,y);L=x1-x0;c=(x0+x1)/2-x0;zc=H-.95;a,b=cx0-x0,cx1-x0;zp=PF+3.25
    for q in((0,a),(b,L)):
        if q[1]>q[0]: wall(g,F,Paint(lambda u,z:('gsid' if len(cols)==1 else 'coralp') if z>zp+.35 else ('grayw' if len(cols)==1 else 'coralp'),(),(zp+.35,)),q[0],q[1],0,zc)
    F2=south(x0,y-.12);wall(g,F2,'coralp' if len(cols)==1 else Paint(lambda u,z:'gsid' if abs(u-c)<.5 else 'coralp',(c-.5,c+.5)),a,b,zp+.35,zc,[(u-x0,SILL+FL*k,2.15,WH,'front') for u in cols for k in range(1,5)])
    for e,s in((a,0),(b,1)): fpoly(g,F2,'coralp',[(e,-.12,zp+.35),(e,0,zp+.35),(e,0,zc),(e,-.12,zc)] if s==0 else [(e,0,zp+.35),(e,-.12,zp+.35),(e,-.12,zc),(e,0,zc)])
    fpoly(g,F2,'coralp',[(a,-.12,zp+.35),(b,-.12,zp+.35),(b,0,zp+.35),(a,0,zp+.35)])
    # الرواق الرخامي الداخل
    p0,p1=max(a,c-pw/2),min(b,c+pw/2);yb=y+2.9
    if p0>a: wall(g,F,'grayw',a,p0,0,zp+.35)
    if p1<b: wall(g,F,'grayw',p1,b,0,zp+.35)
    wall(g,F,'grayw',p0,p1,zp,zp+.35);X0,X1=x0+p0,x0+p1
    g.poly('cope',[(X0,y,zp),(X0,yb,zp),(X1,yb,zp),(X1,y,zp)]);g.poly('marble',[(X0,y-.0,PF+.012),(X1,y,PF+.012),(X1,yb,PF+.012),(X0,yb,PF+.012)])
    for X,N in((X0,1),(X1,-1)):
        G=Fr((X,y,0),(0,1,0),(N,0,0));wall(g,G,'white',0,2.9,PF,zp,[(1.45,PF+1.15,1.7,1.35,'court')]);fbox(g,G,'marble',0,.55,0,.03,PF+.12,PF+1.0);fbox(g,G,'marble',.55,2.9,0,.03,PF+.12,PF+1.0);fbox(g,G,'mtrim',0,2.9,0,.05,PF,PF+.14);fbox(g,G,'mtrim',0,2.9,0,.05,PF+1.0,PF+1.1)
    G=south(X0,yb);PW=X1-X0;dw=min(2.3,PW-1);wall(g,G,'white',0,PW,PF,zp,[(PW/2,PF+.012,2.36,2.55,'hole')])
    for q in((0,PW/2-dw/2-.1),(PW/2+dw/2+.1,PW)): fbox(g,G,'marble',q[0],q[1],0,.03,PF+.12,PF+1.0);fbox(g,G,'mtrim',q[0],q[1],0,.05,PF,PF+.14);fbox(g,G,'mtrim',q[0],q[1],0,.05,PF+1.0,PF+1.1)
    for u in(PW*.22,PW*.78): g.cyl('lampw',(X0+u,yb-1.2,zp-.1),(X0+u,yb-1.2,zp),.16,n=16)
    if len(cols)==1:   # منحدر جانبي بحاجز معدني
        xr0,xr1=x1-2.05,x1-.45;yr=-5.2;g.poly('granite',[(xr0,yr,.055),(xr1,yr,.055),(xr1,-.9,PF),(xr0,-.9,PF)])
        for X in(xr0-.16,xr1): g.mesh('marble',[(X,yr,0),(X+.16,yr,0),(X+.16,-.9,0),(X,-.9,0),(X,yr,.2),(X+.16,yr,.2),(X+.16,-.9,PF+.16),(X,-.9,PF+.16)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)])
        for X in(xr0-.08,xr1+.08):
            for h in(.5,.95): g.cyl('metal',(X,yr+.1,.2+h),(X,-.9,PF+.16+h),.026,n=9)
            for k in range(5): t_=k/4;yy=yr+.1+(-1.0-yr)*t_;g.cyl('metal',(X,yy,.2+(PF-.04)*t_),(X,yy,.2+(PF-.04)*t_+.95),.024,n=9)
    PWg=X1-X0;GF=south(X0,y+.06);fbox(g,GF,'metal',0,PWg,-.03,.03,PF+.012,PF+.07);fquad(g,GF,'glassC',0,PWg,PF+.07,zp,0)   # واجهة زجاج بلا إطار
    for u in(PWg/2-1.02,PWg/2,PWg/2+1.02): fbox(g,GF,'metal',u-.09,u+.09,-.02,.02,PF+2.4,PF+2.47);fbox(g,GF,'cope',u-.004,u+.004,-.006,.006,PF+.07,zp)
    for sg in(-1,1):
        g.cyl('metal',(X0+PWg/2+sg*.09,y,PF+.75),(X0+PWg/2+sg*.09,y,PF+1.45),.016,n=10);e0,e1=sorted((sg*.14,sg*(PWg/2-.05)));fbox(g,GF,'blk',PWg/2+e0,PWg/2+e1,0,.005,PF+1.05,PF+1.11)
    for u in((.45,L-.45) if len(cols)==1 else (.28,L-.28)): fbox(g,F,'lampw',u-.13,u+.13,0,.09,PF+2.75,PF+2.87);fbox(g,F,'metal',u-.15,u+.15,0,.05,PF+2.73,PF+2.9)
    # الساحة المرتفعة والدرج
    g.box('granite',x0,x1,-.9,y,0,PF);g.box('mtrim',X0,X1,y-.12,y+.05,PF,PF+.014)
    for k in range(4): g.box('granite',x0+.45,(x1-.45 if len(cols)>1 else x1-2.21),-.9-.38*(k+1),-.9-.38*k,0,PF-.15*(k+1))
    for X in((x0+.05,x1-.45) if len(cols)>1 else (x0+.05,)):
        vs=[(X,-2.5,0),(X+.4,-2.5,0),(X+.4,-.0,0),(X,-.0,0),(X,-2.5,.45),(X+.4,-2.5,.45),(X+.4,-.9,PF+.35),(X,-.9,PF+.35),(X+.4,0,PF+.35),(X,0,PF+.35)]
        g.mesh('conc',vs,[(0,1,5,4),(1,2,8,6),(1,6,5),(0,4,7),(0,7,9),(0,9,3),(4,5,6,7),(7,6,8,9)])
    g.box('cap',x0,x1,1.66,SETB+.4,zc,zc+.3);g.box('grayw',x0,x1,1.8,SETB+.4,zc+.3,zc+.42);g.box('cap',x0,x1,1.3,SETB+.4,zc+.42,zc+.95,'cope')
recess(26,33.5,28.1,31.7,[29.9],3.6);recess(72.5,80,74.3,77.9,[76.1],3.6);recess(49,57,49.4,56.6,[51.15,54.85],5.2)
# ---------- برجا الأركان
YT=1.3
def tower(mir):
    X=(lambda x:W-x) if mir else (lambda x:x);sx=-1 if mir else 1;Fs=lambda y:Fr((X(0),y,0),(sx,0,0),(0,-1,0));F=Fs(YT);Z0,Z1=4.25,17.7
    wall(g,F,'grayw',0,E5,Z1,H-.55);wall(g,F,'grayw',4.75,E5,0,Z1);fquad(g,F,'grayw',0,4.75,3.75,Z0)
    F1=Fs(YT-.16);wall(g,F1,'coral',-.16,4.75,Z0,Z1,[(2.35,SILL+FL*k+.25,.9,1.0,'front') for k in range(1,5)])
    FW=Fr((X(0),0,0),(0,1,0),(-sx,0,0));FW1=Fr((X(-.16),0,0),(0,1,0),(-sx,0,0));wall(g,FW,'grayw',YT,8.2,0,H-.55);wall(g,FW1,'coral',YT-.16,6.5,Z0,Z1)
    for z,s in((Z0,0),(Z1,1)):   # سماكة اللوح
        for q in([(X(-.16),YT-.16),(X(4.75),YT-.16),(X(4.75),YT),(X(-.16),YT)],[(X(-.16),YT),(X(0),YT),(X(0),6.5),(X(-.16),6.5)]):
            p=[(x,y,z) for x,y in q];up=((p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]))>0;g.poly('cap',p if up==bool(s) else p[::-1])
    fpoly(g,F1,'coral',[(4.75,0,Z0),(4.75,-.16,Z0),(4.75,-.16,Z1),(4.75,0,Z1)]);fpoly(g,FW1,'coral',[(6.5,0,Z0),(6.5,-.16,Z0),(6.5,-.16,Z1),(6.5,0,Z1)])
    for z in(Z0-.3,Z1):   # إطار معدني حول اللوح المرجاني
        fbox(g,F1,'cap',-.32,4.95,-.16,.26,z,z+.3,True);fbox(g,FW1,'cap',YT-.42,6.86,-.16,.26,z,z+.3,True)
        for u in(1.3,2.9): fbox(g,F1,'steeld',u,u+.02,.26,.265,z,z+.3)
    fbox(g,FW1,'cap',6.5,6.86,-.16,.26,Z0,Z1);FLD(F,[4.4],H-.95,.2)
    a,b=sorted((X(0),X(E5)));xa,xb=sorted((X(.32),X(E5)))
    g.poly('cope',[(xa,YT,3.75),(xa,8.2,3.75),(xb,8.2,3.75),(xb,YT,3.75)]);(None if mir else wall(g,Fs(8.2),'wallw',.32,E5,0,3.75,[]))
    wall(g,Fr((X(.32),0,0),(0,1,0),(sx,0,0)),'wallw',YT,8.2,0,3.75);wall(g,Fr((X(E5),0,0),(0,1,0),(-sx,0,0)),'wallw',YT,8.2,0,3.75);fquad(g,F,'grayw',0,.32,0,3.75)
    G_=Fs(YT+.25);fbox(g,G_,'cap',.32,E5,-.06,.04,2.95,3.75,True)
    for k in range(10): fbox(g,G_,'shutter',.32,E5,.04,.07,2.97+k*.078,3.01+k*.078)
    if mir:   # مدخل المواقف: رول مرفوع وبوابة ذراع
        fbox(g,G_,'shutter',.42,E5-.1,-.06,0,2.62,2.95,True);xo=lambda q0,q1:sorted((X(q0),X(q1)))
        g.box('orange',*xo(4.75,5.1),YT-1.1,YT-.72,.02,1.12);g.box('board',*xo(4.73,5.12),YT-1.12,YT-.70,1.12,1.2);_a=math.radians(80);_p=lambda t:(X(4.8-t*math.cos(_a)),YT-.9,.98+t*math.sin(_a));g.cyl('board',_p(0),_p(3.75),.045,n=12)
        for k in range(6): g.cyl('rim',_p(.4+k*.6),_p(.6+k*.6),.05,n=12)
        g.box('orange',*xo(.98,1.06),YT-.94,YT-.86,.02,.96);g.box('conc',*xo(.55,.8),YT-1.0,YT-.7,.02,.75)
    else:
        fbox(g,G_,'shutter',.32,E5,-.06,0,.10,2.95,True)
        for k in range(22): fbox(g,G_,'cap',.42,E5-.1,0,.012,.16+k*.127,.185+k*.127)
        fbox(g,G_,'metal',.40,E5-.08,-.06,.03,.0,.12);fbox(g,G_,'metal',2.6,3.2,0,.05,.42,.47)
    g.cyl('white',(X(5.3),YT-.02,3.62),(X(5.3),YT-.3,3.62),.03,n=8);g.cyl('kdark',(X(5.3),YT-.3,3.62),(X(5.3),YT-.3,3.36),.085,.07,n=14);RF=0;fbox(g,Fs(YT+.25),'metal',.32,.42,-.05,.05,0,3.7);fbox(g,Fs(YT+.25),'metal',E5-.1,E5,-.05,.05,0,3.7)
    q0,q1=(a-(0 if mir else .3),b+(.3 if mir else 0));g.box('cap',q0,q1,YT-.35,8.2,H-.55,H-.13);g.box('cap',q0-(0 if mir else .06),q1+(.06 if mir else 0),YT-.41,8.2,H-.13,H,'cope')
tower(0);tower(1)
# ================= الكتلة العليا والأجنحة =================
P_=.75
def flat(x0,x1,y0,y1,z,mt='white',t=.22):
    g.box('roof',x0,x1,y0,y1,z-P_-.05,z-P_)
    for q in((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0+t,y1-t),(x1-t,x1,y0+t,y1-t)): g.box(mt,*q,z-P_,z);g.box('cope',q[0]-.05,q[1]+.05,q[2]-.05,q[3]+.05,z,z+.07)
F=south(1.0,SETB);wall(g,F,'white',0,W-2,H-.65,HT-P_);x=6
while x<100:
    fbox(g,F,random.choice(['wallw','grayw','door']),x,x+random.choice([1,2.2]),0,.04,H,H+2.1)
    if random.random()<.5: g.cyl('cap',(x+4,SETB-.09,H),(x+4,SETB-.09,HT-1),.06,n=8)
    x+=random.uniform(8,12)
for q in (24,41,53,65,82): fbox(g,F,'white',q,q+.6,0,.25,H-.1,HT)
for x,n in((1,-1),(W-1,1)): wall(g,Fr((x,SETB,0),(0,1,0),(n,0,0)),'white',0,8.2-SETB,H-.65,HT-P_)
flat(1.0,W-1,SETB,CY,HT)
YS=30.5;HN=H   # القسم الشمالي من الجناح أوطى بدور
def lamp(F,u,z): fbox(g,F,'metal',u-.16,u+.16,0,.12,z,z+.2);fbox(g,F,'lampw',u-.13,u+.13,.12,.13,z+.02,z+.17)
TWO.update(taupe=('cgrey2','cgrey'),beige=('cgrey2','cgrey3'),mauve=('cwh2','cmv'),lightp=('cwh2','cwh'),plimeb=('cwh2','plime'),creamb=('cwh2','creamo'))
def court_sections(F,secs,zt,skip=(),cant=(),extra=(),bar=None,z=0):
    # secs: (u0,u1,mat,[(u,عرض)],[أبواب (u,عرض)],نوافذ أرضية؟) و extra نوافذ أرضية مفردة
    for u0,u1,mt,cols,doors,gw in secs:
        wins=[(u,CS,w,CWH,'grill') for u,w in extra if u0<u<u1]
        for u,w in cols:
            for k in range(6):
                if CS+FL*k+CWH>zt-.5 or k==0 and u in skip: continue
                if k==0 and u in cant: wins.append((u,.98,2.6,1.6,'cantb'));continue
                if k==0 and bar==u: wins.append((u,.98,1.7,1.6,'barwin'));continue
                if k==0 and (not gw or any(abs(u-d)<(w+dw)/2+.1 for d,dw in doors)): continue
                wins.append((u,CS+FL*k,w,CWH,'grill' if k<2 else 'court'))
        wins+=[(u,.04,w,2.2,'hole' if u==9.4 else 'door') for u,w in doors];wall(g,F,mt,u0,u1,0,zt,wins)
def SEAT(F,spans,d=.42,mt='mosaic'):   # صبّات ممتدة
    for a,b in spans: fbox(g,F,mt,a,b,0,d,.03,.44);fbox(g,F,'cope',a-.01,b+.01,0,d+.03,.44,.48)
def wing(mir):
    X=(lambda x:W-x) if mir else (lambda x:x);sx=-1 if mir else 1;F=Fr((X(0),0,0),(0,1,0),(-sx,0,0));a,b=sorted((X(0),X(XW)))
    # الجانب الخارجي: أبيض بإطار ليموني ثم رمادي بإطار كريمي (أوطى)
    c3=[13.9,19.9,25.9];K1=range(1,5);CE=YS+2.95
    W1=rows(c3,range(1,6),2.2,1.5) if mir else rows(c3,K1,2.2,1.5)+rows(c3[1:],[5],2.2,1.4)
    wall(g,F,Paint(lambda u,z:'limew' if u<10.2 or z>HT-2.1 else 'wpan',(10.2,),(HT-2.1,)),8.2,YS,0,HT-P_,W1);fbox(g,F,'limew',8.2,YS,0,.02,HT-P_,HT);fbox(g,F,'cap',8.2,YS+.1,-.05,.32,HT,HT+.4,True)
    W2=rows([YS+3.4,41.2],range(1,5) if mir else [2,3,4],2.2,1.5)
    wall(g,F,Paint(lambda u,z:'creamw' if u<CE or z>HN-1.7 else 'taupe',(CE,),(HN-1.7,)),YS,DEP,0,HN-P_,W2);fbox(g,F,'creamw',YS,DEP,0,.02,HN-P_,HN);fbox(g,F,'cap',YS,DEP+.5,-.05,.32,HN,HN+.4,True)
    if mir:
        for u,z,w,h in W1:
            for q in((u-w/2-.3,u+w/2+.3,z-.3,z-.275),(u-w/2-.3,u+w/2+.3,z+h+.275,z+h+.3),(u-w/2-.3,u-w/2-.275,z-.3,z+h+.3),(u+w/2+.275,u+w/2+.3,z-.3,z+h+.3)): fbox(g,F,'cope',q[0],q[1],0,.012,q[2],q[3])
        u=YS+1.4;fbox(g,F,'metal',u-.5,u+.5,0,.5,7.6,8.4);g.cyl('metal',F.p(u-.5,.5,8.0),F.p(u+.5,.5,8.0),.4,n=24);fbox(g,F,'acgrill',u-.42,u+.42,.12,.86,7.55,7.62,True)
    else:   # أبواب حديد بشرائح تهوية
        hw=lambda y:4.85*(.6*(y+1)/44+.4*((y+1)/44)**2*(3-2*(y+1)/44))
        for a0,a1 in((29.6,33.2),(34.5,38.2),(39.4,42.9)):
            z0=hw(a1)+.1;z1=z0+3.05;am=(a0+a1)/2;fbox(g,F,'louv',a0,a1,0,.05,min(z0,hw(a0)),z1)
            for q in((a0-.07,a0+.02),(am-.05,am+.05),(a1-.02,a1+.07)): fbox(g,F,'louv',q[0],q[1],.05,.1,z0,z1)
            fbox(g,F,'louv',a0-.07,a1+.07,.05,.1,z1-.06,z1+.03)
            for zz0,zz1 in (((z1-1.15,z1-.12),(z0+.08,z0+.95)) if a0<30 else ((z1-1.15,z1-.12),)):
                for m0,m1 in((a0+.08,am-.08),(am+.08,a1-.08)):
                    fbox(g,F,'acgrill',m0,m1,.05,.056,zz0,zz1)
                    for k in range(int((zz1-zz0)/.085)): zq=zz0+k*.085;fpoly(g,F,'louv',[(m0,.095,zq),(m1,.095,zq),(m1,.058,zq+.062),(m0,.058,zq+.062)])
            fbox(g,F,'metal',am-.28,am+.02,.1,.13,z0+1.25,z0+1.29)
    vz=2.3 if mir else 3.9;fbox(g,F,'acgrill',17.0,17.8,0,.02,vz,vz+.7)
    for k in range(8): fbox(g,F,'louv',17.0,17.8,.02,.045,vz+.03+k*.085,vz+.08+k*.085)
    G=Fr((a,DEP,0),(1,0,0),(0,1,0));wall(g,G,'taupe',0,XW,0,HN-P_);ZO=5.2 if mir else 6.15   # الطرف الخلفي: بروز بلا نوافذ وشريط كريمي
    fbox(g,G,'taupe',0,XW,0,.5,ZO,HN-1.7);fbox(g,G,'creamw',0,XW,0,.5,HN-1.7,HN)
    q=(3.4,8.2) if not mir else (XW-8.2,XW-3.4);fbox(g,G,'creamw',q[0],q[1],-1.6,.5,HN,HN+2.4,True);FLD(G,[4.5,11.5],ZO+4.6,.62)
    wall(g,Fr((X(0),8.2,0),(sx,0,0),(0,-1,0)),'white',0,XW,H-.65,HT-P_);wall(g,Fr((a,YS,0),(1,0,0),(0,1,0)),'white',0,XW,HN-P_-.1,HT-P_)
    flat(a,b,8.2,YS,HT);flat(a,b,YS,DEP,HN)
    # وجه الساحة
    G=Fr((X(XW),CY,0),(0,1,0),(sx,0,0))
    if mir:   # الجدار الشرقي: ساحة الابتدائي
        court_sections(G,[(0,1.9,'plimeb',[(.95,.85)],[],False),(1.9,13.2,'beige',[(3.9,1.5),(9.0,2.5)],[(2.75,1.0),(11.3,1.9)],False),(13.2,15,'creamb',[],[],False)],HT-P_,extra=((4.6,1.2),))
        court_sections(G,[(15,15.3,'creamb',[],[],False),(15.3,DEP-CY,'taupe',[(18.6,2.2),(22.9,1.3)],[(22.0,1.0)],True)],HN-P_,skip=(22.9,))
        fbox(g,G,'cap',13.55,14.65,0,.05,1.05,2.0);fbox(g,G,'grayw',13.6,14.6,.05,.07,1.1,1.95)
    else:   # الجدار الغربي: ساحة الثانوي
        court_sections(G,[(0,1.9,'plimeb',[],[],False),(1.9,13.2,'lightp',[(4.6,1.6),(10.2,1.9)],[(3.4,1.75),(9.4,1.75)],False),(13.2,15,'creamb',[],[],False)],HT-P_,extra=((5.35,.9),))
        court_sections(G,[(15,15.3,'creamb',[],[],False),(15.3,DEP-CY,'lightp',[(16.6,1.9),(24.0,1.9)],[(22.2,1.3)],False)],HN-P_,extra=((24.6,.8),))
    for u in(3.0,8.6,13.0,17.2,22.5,27): lamp(G,u,7.55)
    if mir: SEAT(G,[(.45,2.1),(3.4,10.2),(12.4,21.3)])
    # درج السطح والخزانات
    q=sorted((X(13.4),X(20.6)));g.box('white',q[0],q[1],9.2,15.2,HT-P_,HT+2.4);g.box('cope',q[0]-.45,q[1]+.45,8.8,15.6,HT+2.4,HT+2.62)
    for u in(15.4,18.6):
        for v in(10.7,13.7):
            r=1.18;c=(X(u),v,HT+2.62);pr=[(1,0),(1.03,.2),(1,.42),(1.03,.84),(1,1.05),(1.03,1.45),(1,1.8),(.8,2.08),(.35,2.22),(.3,2.36),(0,2.4)];n=26
            g.mesh('tank',[(c[0]+r*p*math.cos(2*math.pi*i/n),c[1]+r*p*math.sin(2*math.pi*i/n),c[2]+z) for p,z in pr for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(10) for i in range(n)],True)
    q=sorted((X(3.5),X(7.8)));g.box('white',q[0],q[1],37,43.5,HN-P_,HN+2.4);g.box('cope',q[0]-.2,q[1]+.2,36.8,43.7,HN+2.4,HN+2.55)
    for s in(-.25,.25): g.cyl('metal',(X(12.9)+s,9.6,H-.0),(X(12.9)+s,9.6,HT+3.4),.025,n=6)
    for k in range(18): g.cyl('metal',(X(12.9)-.25,9.6,H+.4+k*.36),(X(12.9)+.25,9.6,H+.4+k*.36),.018,n=6)
wing(0);wing(1)
# ================= جدران الساحات =================
def court(mir):
    X=(lambda x:W-x) if mir else (lambda x:x);sx=-1 if mir else 1
    F=Fr((X(XW),CY,0),(sx,0,0),(0,1,0));L=MX0-XW
    ST=[(.75,1.6),(2.55,3.4),(4.35,5.2)];us_=[e for q in ST for e in q]
    court_sections(F,[(0,6.4,Paint(lambda u,z:'cwh2' if z<2.35 else 'plime' if any(a<u<b for a,b in ST) else 'cmv',us_,(2.35,)),[],[],False),(6.4,22.3,'lightp',[(8.0,1.1),(10.1,1.1),(17.6,1.1),(20.4,.75)],[(8.3,1.9)] if mir else [],False),(22.3,L,'mauve',[(28.2,1.05)],[] if mir else [(23.45,1.9)],True)],HT-P_,extra=((10.35,1.1),(17.75,1.1),(26.0,1.1)))
    fbox(g,F,'steeld',6.15,6.4,0,.12,3.3,3.55);g.cyl('metal',F.p(7.0,.02,2.9),F.p(7.0,.22,2.9),.02,n=8);g.cyl('steeld',F.p(7.0,.22,2.92),F.p(7.0,.22,2.70),.05,.12,n=16)
    for u in(6.0,9.6,14.2,19.2,21.9,27.0): lamp(F,u,3.75 if u in(14.2,21.9) else 7.4)
    SEAT(F,[(.5,7.1),(9.5,22.6),(24.7,29.0)] if mir else [(.5,22.2),(24.7,29.0)])
    G=Fr((X(MX0),CY,0),(0,1,0),(-sx,0,0));court_sections(G,[(0,YR-CY,'taupe',[(3.2,1.35),(7.7,2.35),(12.4,1.3)] if mir else [(2.6,1.35),(6.4,2.35),(10.2,2.6)],[],True)],HT-P_,skip=(3.2,12.4),cant=() if mir else (10.2,),bar=7.7 if mir else None,z=0);wall(g,G,'cgrey',YR-CY,MY-CY,ZC,HT-P_);SEAT(G,[(.5,YR-CY-.15)])
    for u in(1.4,5.6,9.9): lamp(G,u,7.55)
court(0);court(1)
# الجناح الأوسط: رواق مفتوح شمالا وفوقه الأدوار
F=Fr((MX0,MY,0),(1,0,0),(0,1,0));MW=MX1-MX0;YS0,YS1=5.7,8.3
for u0,u1,mt,cols in((0,YS0,'cgrey',[(2.9,2.1)]),(YS0,YS1,'creamo',[(7.0,1.9)]),(YS1,MW,'cgrey',[(12.6,2.1)])): wall(g,F,mt,u0,u1,ZC,HT-P_,[(u,CS+FL*k,w,CWH,'grill' if k<2 else 'court') for u,w in cols for k in range(1,6)])
AWN=46.7;KDY=23.9;KWY=21.6;OPN=1;YB_=Fr((MX0,YR,0),(1,0,0),(0,1,0))   # الجدار الراجع
wall(g,YB_,'taupe',0,MW,0,ZC,[(AWN-MX0,.98,1.2,1.5,'cantb'),(8.0,.04,1.9,2.3,'hole'),(13.0,.98,.85,1.4,'grill')])
g.poly('soff',[(MX0,YR,ZC),(MX0,MY,ZC),(MX1,MY,ZC),(MX1,YR,ZC)]);g.poly('creamo',[(MX0+YS0,MY-.7,ZC-.004),(MX0+YS0,MY,ZC-.004),(MX0+YS1,MY,ZC-.004),(MX0+YS1,MY-.7,ZC-.004)])
FC=Paint(lambda u,z:'cwh2' if z<2.35 else 'cmv',(),(2.35,))
for x in(51.3,54.4):   # عمودان عند الباب
    wall(g,Fr((x,YR+1.15,0),(1,0,0),(0,1,0)),FC,0,.32,0,ZC)
    for X_,n_ in((x,-1),(x+.32,1)): wall(g,Fr((X_,YR,0),(0,1,0),(n_,0,0)),FC,0,1.15,0,ZC)
PX0,PX1,PY1=59.35,MX1,YR+1.05   # كتلة الركن الشرقي وعليها الخزانة
wall(g,Fr((PX0,PY1,0),(1,0,0),(0,1,0)),FC,0,PX1-PX0,0,ZC);wall(g,Fr((PX0,YR,0),(0,1,0),(-1,0,0)),FC,0,PY1-YR,0,ZC);wall(g,Fr((PX1,YR,0),(0,1,0),(1,0,0)),FC,0,PY1-YR,0,ZC)
P1_=Fr((PX0,PY1,0),(1,0,0),(0,1,0));fbox(g,P1_,'cap',.38,1.32,0,.03,1.12,1.98);fbox(g,P1_,'goldp',.42,1.02,.03,.05,1.16,1.94);fbox(g,P1_,'goldp',1.03,1.28,.03,.05,1.16,1.94)
fbox(g,P1_,'binc',1.0,1.5,0,.03,2.62,3.1);[fbox(g,P1_,'binc',*e,.03,.34,2.62,3.1) for e in((1.0,1.03),(1.47,1.5))];fbox(g,P1_,'binc',1.0,1.5,.03,.34,2.62,2.65);fbox(g,P1_,'cwhite',.25,.8,.02,.3,2.78,3.05)
SEAT(YB_,[(.3,6.15),(9.9,14.25)]);fbox(g,YB_,'board',12.0,12.7,0,.03,2.72,2.96);fbox(g,YB_,'cap',12.04,12.66,.03,.034,2.75,2.93)
lamp(F,.5,ZC+.28);lamp(F,YS0-.25,ZC+.28);lamp(F,YS1+.25,ZC+.28);lamp(F,MW-.5,ZC+.28)
flat(MX0,MX1,CY,MY,HT)
# السور الشمالي المتدرّج
st=[(XW,46,8.7)];x=46;h=8.7
while x<W-XW-.1: x1=min(x+5.0,W-XW);h-=.51;st.append((x,x1,h));x=x1
for x0,x1,h in st: g.box('nwall',x0,x1,NW,NW+.3,0,h);fbox(g,Fr((x0,NW,0),(1,0,0),(0,-1,0)),'nwall2',0,x1-x0,0,.012,0,2.45)
FB9=Fr((0,NW,0),(1,0,0),(0,-1,0));fbox(g,FB9,'board',66.5,73.5,.012,.06,2.75,3.85);fbox(g,FB9,'spurple',66.5,73.5,.06,.066,2.75,2.82);fbox(g,FB9,'steelc',66.45,73.55,.0,.05,2.70,2.75)
g.box('cwh2',87,90.5,40.7,43.5,0,2.62);g.box('steeld',86.85,90.5,40.55,43.5,2.62,2.76)   # غرفة منخفضة
# مدخل الدرج في الزاوية الشمالية الغربية
RH=4.85;PX=18.95;PY=36.4;SX=XW+1.65;NS=28;TR=.3;Y0=26.3;RS=RH/NS;YL=Y0+14*TR;YU=YL+1.2;YT2=YU+14*TR
g.box('conc',XW,PX,YT2,NW,RH-.3,RH,'granite');g.box('greige',PX-.2,PX,PY,NW,RH-.36,RH+1.25);g.box('greige',SX+.1,PX-.2,PY,PY+.2,RH-.36,RH+1.25);g.box('cope',PX-.24,PX+.04,PY-.04,NW,RH+1.25,RH+1.31);g.box('cope',SX+.06,PX-.24,PY-.04,PY+.24,RH+1.25,RH+1.31);g.box('greige',PX-.42,PX,PY,PY+.42,0,RH-.36)
def flight(y0,z0,n,th=.17):   # درج بشاحط مائل من تحت
    xa,xb=XW,SX
    for k in range(n):
        ya,yb=y0+k*TR,y0+(k+1)*TR;zt=z0+(k+1)*RS;za,zb=max(0,z0+(k-.0)*RS-th),max(0,z0+(k+1)*RS-th)
        g.poly('granite',[(xa,ya,zt),(xb+.03,ya,zt),(xb+.03,yb,zt),(xa,yb,zt)]);g.poly('granite',[(xa,ya,zt-RS),(xb,ya,zt-RS),(xb,ya,zt),(xa,ya,zt)])
        g.poly('greige',[(xb,ya,za),(xb,yb,zb),(xb,yb,zt),(xb,ya,zt)]);g.poly('greige',[(xa,yb,zb),(xb,yb,zb),(xb,ya,za),(xa,ya,za)])
flight(Y0,0,14);flight(YU,14*RS,14);g.box('greige',XW,SX,YL,YU,14*RS-.2,14*RS-.01,'granite');g.box('greige',SX-.22,SX,YU-.22,YU,0,14*RS-.2)
def rail(A,B,bars=True,h=1.0):   # حاجز معدني أبيض
    A,B=V(A),V(B);up=V((0,0,h));L=(B-A).length;g.cyl('grille',A+up,B+up,.032,n=10);g.cyl('grille',A+V((0,0,.12)),B+V((0,0,.12)),.018,n=8);n=max(1,round(L/1.25))
    for i in range(n+1): p=A.lerp(B,i/n);g.cyl('grille',p,p+up,.028,n=10)
    m=round(L/.125)
    for i in range(1,m): p=A.lerp(B,i/m);g.cyl('grille',p+V((0,0,.12)),p+up,.009,n=5,cap=False)
def hrail(A,B):   # حاجز أنابيب أفقية
    A,B=V(A),V(B);n=max(1,round((B-A).length/1.3))
    for h,r_ in((.98,.027),(.72,.016),(.48,.016),(.24,.016)): g.cyl('metal',A+V((0,0,h)),B+V((0,0,h)),r_,n=9)
    for i in range(n+1): p=A.lerp(B,i/n);g.cyl('metal',p,p+V((0,0,.98)),.022,n=9)
XR=SX-.06;hrail((XR,Y0+.1,RS),(XR,YL,14*RS));hrail((XR,YL,14*RS),(XR,YU,14*RS));hrail((XR,YU,14*RS+.05),(XR,YT2+.3,RH))
g.cyl('metal',(XR,Y0+.1,RS+.98),(XR,Y0-.35,.95),.027,n=9);g.cyl('metal',(XR,Y0-.35,.95),(XR,Y0-.35,.04),.027,n=9)
def gate(F,u,z,w=2.1,h=2.4):   # باب حديدي رصاصي
    a,b=u-w/2,u+w/2
    for q in((a-.1,a,z,z+h+.1),(b,b+.1,z,z+h+.1),(a-.1,b+.1,z+h,z+h+.1)): fbox(g,F,'cap',q[0],q[1],0,.09,q[2],q[3])
    for l0,l1,hs in((a+.006,u-.005,1),(u+.005,b-.006,-1)):
        fbox(g,F,'steeld',l0,l1,0,.05,z+.01,z+h-.006);hx=(l1-.10) if hs>0 else (l0+.10);ex=l0 if hs>0 else l1
        for q in((l0+.09,l1-.09,z+.14,z+.98),(l0+.09,l1-.09,z+1.12,z+h-.14)):
            for e in((q[0],q[1],q[2],q[2]+.03),(q[0],q[1],q[3]-.03,q[3]),(q[0],q[0]+.03,q[2],q[3]),(q[1]-.03,q[1],q[2],q[3])): fbox(g,F,'steeld',e[0],e[1],.05,.066,e[2],e[3])
        fbox(g,F,'metal',hx-.02,hx+.02,.05,.115,z+.95,z+.99);fbox(g,F,'metal',hx-.02,hx+.02,.05,.115,z+1.31,z+1.35);fbox(g,F,'metal',hx-.014,hx+.014,.1,.128,z+.90,z+1.40)
        for k in(.3,1.15,2.0): fbox(g,F,'metal',ex-.02,ex+.02,.05,.08,z+k-.07,z+k+.07)
gate(Fr((XW,NW,0),(1,0,0),(0,-1,0)),1.75,RH);gate(Fr((XW,NW+.3,0),(1,0,0),(0,1,0)),1.75,RH)
# صبات السور الشمالي
g.box('mosaic',19.0,86.7,NW-.38,NW,.03,.44);g.box('cope',18.99,86.7,NW-.41,NW,.44,.48)
for i in range(12): x_=37.4+i*1.95;g.box('spink2',x_,x_+.42,NW-.392,NW-.38,.05,.42);g.box('sgreen',x_,x_+.12,NW-.396,NW-.392,.05,.13);g.box('board',x_+.10,x_+.32,NW-.396,NW-.392,.22,.27)
g.obj('Building','School')
TWO.clear()
# ================= المقصفان والصالة والممر من الداخل (مرتبة) =================
RZ1=2.95;Rc=random.Random(11);SN=['sn1','sn2','sn3','sn4','sn5']
q=Geo()
def bx(mt,x0,x1,y0,y1,z0,z1,top=None): q.box(mt,x0,x1,y0,y1,z0,z1,top)
def AT(x,y,deg,fn,*a,**k):   # يبني القطعة في مكانها: ظهرها على الجدار ووجهها +y ثم يدورها
    global q
    old=q;q=Geo();fn(*a,**k);t=q;q=old;c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg))
    for f,mi,sm in zip(t.f,t.m,t.sm): q.poly(t.names[mi],[(x+t.v[i][0]*c-t.v[i][1]*s,y+t.v[i][0]*s+t.v[i][1]*c,t.v[i][2]) for i in f],sm)
def Wl(x0,y0,x1,y1,mt,holes=()):   # جدار داخلي: يمين الاتجاه هو وجه الغرفة
    d=V((x1-x0,y1-y0,0));L=d.length;U=d/L;N=V((U.y,-U.x,0));wall(q,Fr((x0,y0,0),U,N),mt,0,L,.04,RZ1,holes);return Fr((x0,y0,0),U,N)
def floor(x0,x1,y0,y1): q.poly('ftile',[(x0,y0,.045),(x1,y0,.045),(x1,y1,.045),(x0,y1,.045)]);q.poly('ceil',[(x0,y0,RZ1),(x0,y1,RZ1),(x1,y1,RZ1),(x1,y0,RZ1)])
CLM=[]
def led(x,y):
    CLM.append((x,y));bx('led',x-.3,x+.3,y-.3,y+.3,RZ1-.012,RZ1)
    for e in((x-.33,x-.3,y-.33,y+.33),(x+.3,x+.33,y-.33,y+.33),(x-.3,x+.3,y-.33,y-.3),(x-.3,x+.3,y+.3,y+.33)): bx('board',*e,RZ1-.02,RZ1)
def vent(x,y):
    for k in range(5):
        e=.28-.055*k;zq=RZ1-.012-.004*k
        for a_ in((x-e,x+e,y-e,y-e+.028),(x-e,x+e,y+e-.028,y+e),(x-e,x-e+.028,y-e,y+e),(x+e-.028,x+e,y-e,y+e)): bx('board',*a_,zq,RZ1)
def snack(x,y,z,w,d,h,c,ci,n):
    for e in((x,x+w,y,y+.008,z,z+h*.62),(x,x+w,y+d-.008,y+d,z,z+h),(x,x+.008,y,y+d,z,z+h*.8),(x+w-.008,x+w,y,y+d,z,z+h*.8),(x,x+w,y,y+d,z,z+.008)): bx(c,*e)
    for i in range(n): t_=y+.02+(d-.04)*i/n;bx(ci[i%len(ci)],x+.02,x+w-.02,t_,t_+(d-.04)/n*.72,z+.01,z+h*.82)
def snacks(L,z,k=0,two=True,d0=.06):   # صفوف علب الحلويات على طول L
    x=.08
    while x<L-.28:
        for r_ in((0,1) if two else (0,)): snack(x,d0+r_*.27,z,.25,.24,.15,SN[(k+r_*2)%5],[SN[(k+1+r_)%5],SN[(k+3)%5]],7)
        x+=.285;k+=1
def fridge(w,d,h,body,head,nd,fill,ns=4,splash=False):
    for e in((0,.04,0,d-.05,.10,h),(w-.04,w,0,d-.05,.10,h),(0,w,0,.04,.10,h),(0,w,0,d-.05,h-.04,h)): bx(body,*e)
    bx(body,0,w,0,d,.045,.36);bx(head,0,w,0,d+.02,h-.32,h);bx('led',.05,w-.05,d-.14,d-.11,h-.35,h-.33);bx('board',.04,w-.04,.04,.05,.36,h-.32)
    for x in(.045,w-.055): bx('board',x,x+.01,.05,d-.08,.36,h-.34)
    for k in range(5): bx('acgrill',.06,w-.06,d,d+.006,.10+k*.045,.125+k*.045)
    hs=(h-.74)/ns
    for s_ in range(ns):
        zz=.38+s_*hs;bx('metal',.05,w-.05,.06,d-.10,zz,zz+.012);n=int((w-.14)/.082)
        for i in range(n):
            for j in range(3): fill(.105+i*.082,.15+j*.13,zz+.012,s_,i)
    dw=w/nd
    for i in range(nd):
        a,b=i*dw+.006,(i+1)*dw-.006
        for e in((a,a+.045,.37,h-.33),(b-.045,b,.37,h-.33),(a,b,.37,.425),(a,b,h-.38,h-.33)): bx(body,e[0],e[1],d-.05,d,e[2],e[3])
        q.poly('glassC',[(b-.045,d-.02,.425),(a+.045,d-.02,.425),(a+.045,d-.02,h-.38),(b-.045,d-.02,h-.38)]);hx=b-.03 if i==0 and nd>1 else a+.03;q.cyl('metal',(hx,d+.03,.95),(hx,d+.03,1.45),.011,n=8)
        for z in(.97,1.43): q.cyl('metal',(hx,d,z),(hx,d+.03,z),.008,n=6)
    if splash:   # رشة برتقال على الجنب والرأس بدون شعار الشركة
        for i in range(26):
            y_,z_,r_=Rc.uniform(.08,d-.1),Rc.uniform(h-1.0,h-.38),Rc.uniform(.03,.085);K=12
            for sx,X_ in((1,w+.004+.0004*i),(-1,-.004-.0004*i)): pt=[(X_,y_+math.cos(2*math.pi*k/K)*r_,z_+math.sin(2*math.pi*k/K)*r_) for k in range(K)];q.poly('orangej' if i%3 else 'sn2',pt if sx>0 else pt[::-1])
        for i in range(7): bx('sn2' if i%2 else 'sgreen',.12+.07*i,.17+.07*i,d+.02,d+.026,h-.24+.03*math.sin(i),h-.10+.03*math.sin(i))
def water(x,y,z,s_=0,i=0): q.cyl('btl',(x,y,z),(x,y,z+.17),.03,n=9);q.cyl('btl',(x,y,z+.17),(x,y,z+.20),.03,.013,n=9,cap=False);q.cyl('bcap',(x,y,z+.20),(x,y,z+.222),.015,n=9)
def cup(c,x,y,z): q.cyl(c,(x,y,z),(x,y,z+.10),.028,.038,n=11);q.cyl('btl',(x,y,z+.10),(x,y,z+.135),.04,.018,n=11)
def orig(x,y,z,s_,i):
    if s_==0: bx('mgreen',x-.034,x+.034,y-.05,y+.05,z,z+.11);bx('sgreen',x-.034,x+.034,y-.05,y+.05,z+.112,z+.21)
    elif s_<4: cup('purpj' if s_==1 and i>3 else 'orangej',x,y,z)
def nestle(x,y,z,s_,i):
    if s_<2: water(x,y,z)
    elif s_==2: cup('purpj',x,y,z)
def black2(x,y,z,s_,i):
    if i<7: water(x,y,z)
    elif s_%2: bx('mgreen',x-.03,x+.03,y-.04,y+.04,z,z+.15)
    else: bx('crt',x-.034,x+.034,y-.05,y+.05,z,z+.18)
def cabs(L,nd,top,body,door,groove=True,d=.58,h=.88):   # دواليب أرضية
    bx(body,0,L,0,d-.02,.14,h);bx('acgrill',.02,L-.02,0,d-.08,.045,.14);bx(top,-.02,L+.02,0,d+.03,h,h+.045);dw=L/nd
    for i in range(nd):
        x=i*dw;bx('metal',x,x+dw,d-.02,d-.004,.15,h-.005);n=5 if groove else 1
        for j in range(n): t0=x+.018+(dw-.036)*j/n;bx(door,t0+.003,t0+(dw-.036)/n-.003,d-.02,d,.17,h-.025)
        hx=x+dw-.07 if i%2==0 else x+.07;q.cyl('metal',(hx,d+.025,.60),(hx,d+.025,.76),.007,n=7);[q.cyl('metal',(hx,d,z),(hx,d+.025,z),.006,n=6) for z in(.60,.76)]
def wcab(L,nd,door,z0=1.62,h=.68,d=.33,glass=()):
    bx('metal',0,L,0,d,z0,z0+h)
    for i in range(nd):
        x=L/nd*i;w=L/nd
        if i in glass: bx('metal',x+.008,x+w-.008,d,d+.014,z0+.01,z0+h-.01);bx('screenb',x+.05,x+w-.05,d+.014,d+.018,z0+.05,z0+h-.05)
        else: bx(door,x+.008,x+w-.008,d,d+.018,z0+.01,z0+h-.01)
        hx=x+(w-.06 if i%2==0 else .06);q.cyl('metal',(hx,d+.04,z0+.06),(hx,d+.04,z0+.36),.006,n=6)
def microw(body='fblk',open_=False):
    bx(body,0,.53,0,.42,0,.31);bx('metal',.01,.52,.42,.428,.01,.30);bx('screenb',.03,.38,.428,.434,.035,.275);[bx('acgrill',.415+.032*i,.435+.032*i,.428,.434,.04+.045*j,.065+.045*j) for i in range(3) for j in range(5)]
    if open_: bx('screenb',-.012,0,.42,.78,.01,.30);bx(body,-.03,-.012,.42,.78,.0,.31)
def lift(z,fn,*a,**k):
    global q
    old=q;q=Geo();fn(*a,**k);t=q;q=old
    for f,mi,sm in zip(t.f,t.m,t.sm): q.poly(t.names[mi],[(t.v[i][0],t.v[i][1],t.v[i][2]+z) for i in f],sm)
def kettle(x,y,z,c): q.cyl(c,(x,y,z+.015),(x,y,z+.20),.085,.06,n=20);q.cyl('fblk',(x,y,z),(x,y,z+.017),.09,n=20);q.cyl('fblk',(x,y,z+.20),(x,y,z+.225),.058,.03,n=16);q.cyl('fblk',(x+.07,y,z+.185),(x+.13,y,z+.165),.012,n=7);q.cyl('fblk',(x+.13,y,z+.165),(x+.125,y,z+.055),.012,n=7);q.cyl('fblk',(x+.125,y,z+.055),(x+.08,y,z+.04),.012,n=7);q.cyl(c,(x-.06,y,z+.165),(x-.10,y,z+.195),.018,.012,n=8)
def fryer(c,x,y,z): q.cyl(c,(x,y,z),(x,y,z+.30),.15,.13,n=22);q.cyl(c,(x,y,z+.30),(x,y,z+.34),.13,.07,n=22);bx('fblk',x-.09,x+.09,y+.10,y+.155,z+.03,z+.15);bx('blk',x-.025,x+.025,y+.15,y+.21,z+.08,z+.11);q.cyl('metal',(x,y+.13,z+.225),(x,y+.146,z+.225),.03,n=16)
def coolbox(x,y,z,w,d,h,c='silv',l='coolr'):
    bx(c,x,x+w,y,y+d,z,z+h*.76);bx(l,x-.015,x+w+.015,y-.015,y+d+.015,z+h*.76,z+h);bx('blk',x+w/2-.07,x+w/2+.07,y+d+.015,y+d+.022,z+h*.72,z+h*.82);[bx(l,x+.03,x+w-.03,y+d,y+d+.004,z+.05+k*.045,z+.065+k*.045) for k in range(4)]
    for sx in(x-.02,x+w+.005): bx('blk',sx,sx+.015,y+d*.3,y+d*.7,z+h*.45,z+h*.52)
def cartons(nx,nz,cw=.40,cd=.30,ch=.255,pal=True,seq=('crtb','crt2','crtb','crtb')):
    if pal: bx('blk',0,nx*cw,0,cd+.02,.045,.13)
    zb=.135 if pal else .045
    for i in range(nx):
        for z in range(nz):
            blue=(i*3+z*2)%5==0;X_=i*cw+.004;z0=zb+z*ch;bx('crt2' if blue else 'crt',X_,X_+cw-.008,.01,cd,z0,z0+ch-.006);bx('sgreen' if blue else 'redl',X_+cw*.28,X_+cw*.72,cd,cd+.003,z0+.08,z0+.17);bx('mgreen',X_+.02,X_+.05,cd,cd+.003,z0+.19,z0+.23)
def trolley(w=.72,d=.44):
    for z in(.22,.54,.86): bx('coolrb',0,w,0,d,z,z+.03);[bx('coolrb',*e,z+.03,z+.065) for e in((0,w,0,.02),(0,w,d-.02,d),(0,.02,0,d),(w-.02,w,0,d))]
    for x in(.03,w-.03):
        for y in(.03,d-.03): q.cyl('silv',(x,y,.13),(x,y,.98),.022,n=10);q.cyl('blk',(x-.014,y,.092),(x+.014,y,.092),.047,n=12)
        q.cyl('coolrb',(x,.03,.98),(x,d-.03,.98),.024,n=9)
def chair(c):   # كرسي بلاستيك: المقعد باتجاه +x
    for k,(ya,za,yb,zb) in enumerate(((.20,.44,-.16,.44),(-.16,.44,-.21,.56),(-.21,.56,-.25,.82))):
        for s_ in range(6): u0,u1=-.21+.07*s_,-.14+.07*s_;c0,c1=.03*(abs(u0)/.21)**2,.03*(abs(u1)/.21)**2;pp=[(ya+(0 if k<1 else c0),u0,za+(c0 if k<1 else 0)),(ya+(0 if k<1 else c1),u1,za+(c1 if k<1 else 0)),(yb+c1*(k>0),u1,zb+c1*(k<1)),(yb+c0*(k>0),u0,zb+c0*(k<1))];q.poly(c,pp);q.poly(c,[(a_,b_,c_-.008) for a_,b_,c_ in pp[::-1]])
    for sx_ in(-.13,.15):
        for sy_ in(-.13,.13): q.cyl('metal',(sx_,sy_,.435),(sx_*1.4,sy_*1.4,.05),.011,n=8)
def wtable(L,d,h=.76,top='board',leg='metal'):
    bx(top,0,L,0,d,h-.025,h);bx('kdark',0,L,0,d,h-.03,h-.025);bx(leg,.04,L-.04,.04,d-.04,h-.07,h-.03)
    for x in(.06,L-.06):
        for y in(.06,d-.06): q.cyl(leg,(x,y,.045),(x,y,h-.03),.02,n=10);q.cyl('board',(x,y,.045),(x,y,.09),.025,n=10)
def sink(): 
    bx('metal',-.27,.27,.02,.42,.80,.815)
    for e in((-.27,.27,.02,.04),(-.27,.27,.40,.42),(-.27,-.25,.02,.42),(.25,.27,.02,.42)): bx('metal',*e,.72,.88)
    q.cyl('metal',(0,.05,.88),(0,.05,1.10),.012,n=8);q.cyl('metal',(0,.05,1.10),(0,.19,1.12),.011,n=8);q.cyl('metal',(0,.19,1.12),(0,.19,1.06),.011,n=8);q.cyl('silv',(0,.2,.45),(0,.2,.72),.022,n=9);q.cyl('silv',(0,.2,.45),(0,.0,.40),.02,n=9)
def exting(z=1.15): q.cyl('rim',(0,.10,z),(0,.10,z+.42),.075,n=20);q.cyl('blk',(0,.10,z+.42),(0,.10,z+.5),.025,n=10);bx('rim',-.10,.05,.085,.115,z+.5,z+.53);bx('board',-.05,.05,.172,.176,z+.12,z+.32);P_=[(-.04,.1,z+.47),(-.17,.1,z+.42),(-.19,.1,z+.2),(-.13,.1,z+.02)];[q.cyl('blk',P_[i],P_[i+1],.013,n=7) for i in range(3)]
def bin2(c,l,w=.42,d=.40,h=.62): bx(c,0,w,0,d,.045,h);bx(l,-.02,w+.02,-.02,d+.02,h,h+.05);bx('board',w/2-.07,w/2+.07,d,d+.003,h*.45,h*.65)
def jug(x,y,z): q.cyl('btl',(x,y,z),(x,y,z+.28),.11,n=18);q.cyl('btl',(x,y,z+.28),(x,y,z+.36),.11,.03,n=18);q.cyl('bcap',(x,y,z+.36),(x,y,z+.40),.032,n=12)
def swin(F,u,z,w,h):   # شباك سحاب أبيض بين الصالة والمطبخ
    for e in((u-w/2,u+w/2,z,z+.06),(u-w/2,u+w/2,z+h-.06,z+h),(u-w/2,u-w/2+.06,z,z+h),(u+w/2-.06,u+w/2,z,z+h),(u-.04,u+.04,z,z+h)): fbox(q,F,'board',e[0],e[1],-.18,-.10,e[2],e[3],True)
    fquad(q,F,'glassC',u-w/2+.06,u+w/2-.06,z+.06,z+h-.06,-.14)
def leafo(L,h,c='alud'):   # درفة شباك مفتوحة
    for e in((0,L,0,.05),(0,L,h-.05,h),(0,.05,0,h),(L-.05,L,0,h)): bx(c,e[0],e[1],-.02,.02,e[2],e[3])
    q.poly('glassD',[(.05,.005,.05),(L-.05,.005,.05),(L-.05,.005,h-.05),(.05,.005,h-.05)][::-1]);q.poly('glassD',[(.05,-.005,.05),(L-.05,-.005,.05),(L-.05,-.005,h-.05),(.05,-.005,h-.05)])
# ---------- مقصف الثانوي والمتوسط (الزاوية): كاونتر بيج وشبابيك سوداء
AX0,AX1,AY0,AY1=45.3,50.3,21.5,27.7;floor(AX0,AX1,AY0,AY1)
Wl(AX0,AY0,AX0,AY1,'ctile',[(25.7-AY0,.98,2.6,1.6,'hole')]);Wl(AX0,AY1,AX1,AY1,'ctile',[(AWN-AX0,.98,1.2,1.5,'hole')]);Wl(AX1,AY1,AX1,AY0,'ctile');Wl(AX1,AY0,AX0,AY0,'ctile')
for x,y in((46.6,26.1),(49.0,26.1),(46.6,23.1),(49.0,23.1)): led(x,y)
vent(47.8,25.3);vent(47.8,22.5)
def acount():
    L=4.2;bx('mbeige',-.03,L+.03,0,.65,.90,.945)
    for x in(0,L/2-.02,L-.04): bx('cbeige',x,x+.04,0,.62,.045,.90)
    for z in(.16,.52): bx('cbeige',.04,L-.04,0,.60,z,z+.03)
    bx('cbeige',0,L,0,.02,.045,.9);snacks(L-.9,.945)
    bx('sn4',L-.55,L-.40,.2,.32,.945,1.16);bx('orangej',L-.35,L-.08,.12,.46,.945,1.26)
    for x in(.4,1.0,1.6): bx('bask',x-.2,x+.2,.12,.52,.55,.70);[bx(Rc.choice(SN),x-.16+.08*j,x-.10+.08*j,.16,.48,.58,.76) for j in range(4)]
    for x in(2.5,3.1): bx('crt',x-.22,x+.22,.10,.52,.19,.43);bx('redl',x-.1,x+.1,.52,.523,.26,.36)
    q.cyl('cbeige',(3.7,.32,.55),(3.7,.32,.62),.10,.17,n=20)
AT(AX0,27.05,-90,acount);AT(46.0,23.22,0,lambda:bin2('coolr2','coolr',.42,.40,.60))
def rack():   # رف حديد أسود قدام الشباك الشمالي
    for x in(0,1.86):
        for y in(0,.36): bx('fblk',x,x+.04,y,y+.04,.045,.96)
    for z in(.28,.60,.92): bx('fblk',0,1.9,0,.40,z,z+.035);bx('board',.04,1.86,.03,.37,z+.035,z+.04)
    snacks(1.9,.96,2,False,.07);[q.cyl('sn2',(.5+.24*i,.2,.64),(.5+.24*i,.2,.74),.06,n=14) for i in range(4)];bx('board',1.2,1.7,.40,.404,.66,.86)
AT(47.55,AY1-.03,180,rack)
AT(46.12,AY1,-112,lambda:lift(1.0,leafo,.55,1.4))
def atable():
    wtable(1.75,.62);lift(.76,microw,'board',False);coolbox(.60,.1,.76,.52,.42,.40);coolbox(1.17,.1,.76,.52,.42,.40)
AT(AX1-.03,AY1-.03,180,atable)
def mango():   # عصير على صناديق زرقاء
    for i in range(3): bx('lblue' if i<2 else 'mgreen',i*.36,i*.36+.34,.02,.42,.045,.30)
    for i in range(3):
        for z in range(4-(i>1)): bx('mgreen',i*.36+.01,i*.36+.33,.04,.40,.305+z*.17,.47+z*.17);bx('sn2',i*.36+.06,i*.36+.22,.40,.403,.33+z*.17,.44+z*.17)
AT(AX1,25.9,90,mango);AT(AX1,25.45,90,lambda:cartons(1,5,.42,.32,pal=False))
AT(AX1,24.85,90,sink);AT(AX1,24.38,90,lambda:wcab(.95,2,'linen'))
def btable(): bx('peach',0,1.0,0,.48,.72,.755);[q.cyl('cbeige',(x,.24,.05),(x,.24,.72),.025,n=8) for x in(.12,.88)];[bx('cbeige',x-.03,x+.03,.02,.46,.045,.08) for x in(.12,.88)];jug(.25,.24,.755);bx('crt2',.5,.86,.08,.40,.755,.95)
AT(AX1,23.2,90,btable);AT(AX1,23.05,90,lambda:wcab(1.25,3,'cwhite',glass=(1,)));AT(AX1,22.25,90,lambda:cartons(2,3,.42,.32,pal=False))
AT(48.92,AY0+.02,0,fridge,1.25,.68,2.02,'fblk','board',2,black2)
def acab(): cabs(1.55,4,'mbeige','cbeige','cwhite');lift(.925,lambda:AT(.12,.05,0,microw));kettle(.95,.28,.925,'fblk');kettle(1.22,.28,.925,'kred');[q.cyl('board',(1.45,.18,.925+.022*k),(1.45,.18,.965+.022*k),.032,.041,n=14) for k in range(10)]
AT(47.28,AY0,0,acab);AT(46.52,AY0+.02,0,fridge,.68,.62,1.98,'cwhite','fsky',1,nestle)
def grey_door(w,h=2.1):   # باب حديد رصاصي ساكن
    for e in((-.06,0,0,h+.06),(w,w+.06,0,h+.06),(-.06,w+.06,h,h+.06)): bx('gdoor2',e[0],e[1],0,.05,.045+e[2],.045+e[3])
    bx('gdoor',0,w,0,.03,.05,h+.04);bx('metal',w-.12,w-.05,.03,.04,.98,1.18);q.cyl('metal',(w-.085,.04,1.09),(w-.085,.075,1.09),.01,n=8);q.cyl('metal',(w-.085,.075,1.09),(w-.21,.075,1.09),.01,n=8)
AT(45.42,AY0,0,grey_door,.92)
AT(47.4,24.4,0,trolley);AT(47.4,24.4,0,lambda:(bx('kred',.04,.36,.05,.39,.93,1.06),bx('bask',.38,.69,.05,.39,.93,1.06)));AT(48.75,25.9,200,chair,'pinkc')
def zapper(): bx('metal',-.32,.32,-.06,.06,2.55,2.83);[bx('screenb',-.29,.29,s*.062-.002,s*.062+.002,2.58,2.80) for s in(-1,1)];[q.cyl('fsky',(-.27,s*.068,2.62+.05*k),(.27,s*.068,2.62+.05*k),.008,n=6) for s in(-1,1) for k in range(4)];[q.cyl('metal',(x,0,2.83),(x,0,2.95),.006,n=5) for x in(-.25,.25)]
AT(48.2,24.1,0,zapper)
# ---------- صالة الابتدائي (الممر اللي بجنب مقصف المتوسط)
DAD=Paint(lambda u,z:'htile' if z<1.0 else 'ytile' if z<1.2 else 'hwall',(),(1.0,1.2));HN_=27.7;HS=19.9
for f in((50.9,55.1,22.3,HN_),(52.7,55.1,HS,22.3),(50.9,52.1,20.2,22.3)): floor(*f)
q.poly('ftile',[(52.0,HN_,.045),(54.0,HN_,.045),(54.0,28.0,.045),(52.0,28.0,.045)])
Wl(50.9,HN_,55.1,HN_,DAD,[(53-50.9,.04,1.9,2.3,'hole')]);Wl(55.1,HN_,55.1,HS,DAD,[(HN_-KDY,.04,.9,2.12,'hole'),(HN_-KWY,1.0,2.0,1.25,'hole')]);Wl(55.1,HS,52.7,HS,DAD)
Wl(52.7,HS,52.7,22.3,Paint(lambda u,z:('htile' if z<1.0 else 'ytile' if z<1.2 else 'hwall') if u<1.0 else 'hwall',(1.0,),(1.0,1.2)));Wl(52.7,22.3,52.1,22.3,DAD);Wl(52.1,22.3,52.1,20.2,DAD);Wl(52.1,20.2,50.9,20.2,'hwall');Wl(50.9,20.2,50.9,HN_,'hwall')
bx('hwall',54.86,55.1,22.72,23.0,1.2,RZ1);bx('ytile',54.855,55.1,22.715,23.005,1.0,1.2);bx('htile',54.86,55.1,22.72,23.0,.045,1.0)
for x,y in((52.0,26.4),(54.0,26.4),(53.0,24.0),(53.9,21.0),(51.5,21.2)): led(x,y)
vent(53.0,25.3);vent(53.9,22.0)
AT(52.0,HN_-.02,180,wtable,1.05,.60);AT(51.72,HN_,180,exting);AT(51.3,26.2,15,chair,'kred')
q.cyl('orange2',(51.35,20.7,.045),(51.35,20.7,.52),.15,.19,n=22);q.cyl('blk',(51.35,20.7,.50),(51.35,20.7,.545),.2,n=22)
AT(55.1,25.55,90,lambda:bx('wood',0,.34,0,.03,1.62,1.69))
HE=Fr((55.1,KDY,0),(0,-1,0),(-1,0,0));KE=Fr((55.4,KDY,0),(0,1,0),(1,0,0))
for F_ in(HE,KE):
    for e in((-.51,-.45,.04,2.22),(.45,.51,.04,2.22),(-.51,.51,2.16,2.22)): fbox(q,F_,'gdoor2',e[0],e[1],-.15,.03,e[2],e[3])
swin(Fr((55.1,KWY,0),(0,-1,0),(-1,0,0)),0,1.0,2.0,1.25)
for e in((55.1,55.4,KWY-1.0,KWY+1.0,.97,1.0),): bx('board',*e)
q.poly('ftile',[(55.1,KDY-.45,.046),(55.4,KDY-.45,.046),(55.4,KDY+.45,.046),(55.1,KDY+.45,.046)])
for y,s in((KDY-.45,1),(KDY+.45,-1)): pt=[(55.1,y,.04),(55.4,y,.04),(55.4,y,2.16),(55.1,y,2.16)];q.poly('gdoor2',pt[::-1] if s>0 else pt)
q.poly('gdoor2',[(55.1,KDY-.45,2.16),(55.1,KDY+.45,2.16),(55.4,KDY+.45,2.16),(55.4,KDY-.45,2.16)])
for y,s in((KWY-1,1),(KWY+1,-1)): pt=[(55.1,y,1.0),(55.4,y,1.0),(55.4,y,2.25),(55.1,y,2.25)];q.poly('board',pt[::-1] if s>0 else pt)
q.poly('board',[(55.1,KWY-1,2.25),(55.1,KWY+1,2.25),(55.4,KWY+1,2.25),(55.4,KWY-1,2.25)])
# ---------- مطبخ مقصف الابتدائي
BX0,BX1,BY0,BY1=55.4,60.7,19.0,24.6;floor(BX0,BX1,BY0,BY1)
Wl(BX0,BY0,BX0,BY1,'ctile',[(KWY-BY0,1.0,2.0,1.25,'hole'),(KDY-BY0,.04,.9,2.12,'hole')]);Wl(BX0,BY1,BX1,BY1,'ctile');Wl(BX1,BY1,BX1,BY0,'ctile',[(BY1-23.2,.98,1.7,1.6,'hole')]);Wl(BX1,BY0,BX0,BY0,'ctile')
for x,y in((56.8,23.2),(59.4,23.2),(56.8,20.5),(59.4,20.5)): led(x,y)
vent(58.1,22.4);vent(58.1,20.0);AT(58.6,21.5,0,zapper)
def scount():   # كاونتر الحلويات تحت الشباك السحاب
    cabs(2.6,4,'mbeige','cwhite','cwhite',False,.56,.92);snacks(2.55,.965)
    for k in range(3): bx('metal',1.98,2.58,.56,.566,.20+k*.23,.40+k*.23);bx('metal',2.2,2.36,.575,.59,.31+k*.23,.325+k*.23)
AT(BX0,KWY+1.35,-90,scount)
AT(55.45,BY0+.02,0,cartons,3,5,.42,.34);AT(55.55,BY0+.45,0,lambda:cartons(1,3,.40,.32,pal=False))
AT(56.85,BY0+.02,0,fridge,.74,.68,2.05,'fblue','fblue2',1,orig,5,True)
def bcount():   # الكاونتر الأبيض الطويل
    cabs(2.35,5,'cwhite','cwhite','cwhite',False,.58,.88);coolbox(.05,.08,.925,.55,.42,.40,'coolr2','coolr');coolbox(.68,.08,.925,.55,.42,.40,'coolr2','coolr');fryer('board',1.48,.28,.925);lift(.925,lambda:AT(1.78,.06,0,microw,'silv',True))
AT(57.68,BY0,0,bcount)
for i,(x,c) in enumerate(((60.28,'dwood'),(60.42,'rim'),(60.56,'dwood'))): q.cyl(c,(x,BY0+.12,.06),(x+.03,BY0+.03,1.45),.012,n=7);q.cyl('acgrill',(x,BY0+.12,.05),(x,BY0+.12,.14),.07,.02,n=12)
def ecount():   # كاونتر الشباك الخارجي مع المغسلة
    cabs(4.25,7,'mbeige','linen','linen',False,.58,.88);AT(2.15,.05,0,snacks,2.0,.925,1);sk=.62;bx('metal',sk-.3,sk+.3,.10,.50,.925,.935);bx('acgrill',sk-.22,sk+.22,.16,.46,.935,.938);q.cyl('metal',(sk,.10,.93),(sk,.10,1.18),.012,n=8);q.cyl('metal',(sk,.10,1.18),(sk,.28,1.20),.011,n=8);q.cyl('metal',(sk,.28,1.20),(sk,.28,1.14),.011,n=8);kettle(1.22,.3,.925,'fblk')
    for i,c in enumerate(('sn2','kred','orangej')): q.cyl(c,(1.5+.1*i,.16,.925),(1.5+.1*i,.16,1.10),.027,.018,n=10)
AT(BX1,20.05,90,ecount);AT(BX1,19.5,90,lambda:bin2('coolr2','coolr',.44,.42,.66));AT(BX1,21.05,90,lambda:wcab(.95,2,'linen'));AT(BX1-.02,24.05,163,lambda:lift(1.0,leafo,.8,1.5))
def freezer(): bx('board',0,1.5,0,.68,.10,.80);bx('board',-.02,1.52,-.0,.71,.815,.90);bx('cbeige',-.01,1.51,.0,.695,.80,.815);bx('cbeige',.45,1.05,.71,.735,.83,.86);bx('sgreen',1.28,1.42,.68,.684,.2,.28);[q.cyl('blk',(x,y,.05),(x,y,.10),.03,n=8) for x in(.1,1.4) for y in(.1,.58)]
AT(57.95,BY1-.01,180,freezer);AT(58.62,BY1-.01,180,wtable,.6,.5,.80);AT(58.32,BY1-.01,180,lambda:fryer('fblk',0,.25,.80))
q.cyl('silv',(58.32,24.33,.045),(58.32,24.33,.50),.15,.18,n=22);q.cyl('silv',(58.32,24.33,.50),(58.32,24.33,.54),.19,.17,n=22)
AT(59.37,BY1-.02,180,fridge,.66,.62,2.0,'silv','fsky',1,water)
AT(60.08,BY1-.03,180,lambda:(trolley(.6,.42),bx('crt',.05,.55,.05,.38,.60,.82),bx('kred',.08,.32,.08,.34,.93,1.16),bx('sn2',.35,.54,.10,.34,.93,1.08)))
def steelt():   # طاولة ستيل في النص
    wtable(1.75,.75,.86,'metal','metal');zz=.86;R_=.20
    q.cyl('silv',(.62,.36,zz),(.62,.36,zz+.07),.15,R_,n=28)
    for k in range(6): a0,a1=k/6*1.35,(k+1)/6*1.35;q.cyl('silv',(.62,.36,zz+.075+.13*math.sin(a0)),(.62,.36,zz+.075+.13*math.sin(a1)),R_*math.cos(a0),R_*math.cos(a1),n=28,cap=False)
    q.cyl('blk',(.62,.36,zz+.20),(.62,.36,zz+.235),.02,.03,n=12);bx('board',.05,.35,.12,.54,zz,zz+.02);bx('lblue',.92,1.18,.10,.46,zz,zz+.17);bx('coolrb',.905,1.195,.085,.475,zz+.17,zz+.195);coolbox(1.24,.12,zz,.44,.50,.36,'coolr2','coolr')
AT(57.5,21.25,0,steelt)
def tr2(): trolley();jug_=(.42,.24);q.cyl('btl',(*jug_,.895),(*jug_,1.15),.065,.08,n=20);q.cyl('lime2',(*jug_,1.15),(*jug_,1.175),.085,n=20);bx('board',.10,.28,.10,.32,.895,.95);bx('bask',.08,.40,.05,.38,.575,.66);bx('sn2',.44,.62,.10,.32,.575,.70);bx('bask',.08,.64,.06,.38,.255,.36)
AT(56.55,21.15,90,tr2);AT(59.72,21.3,170,chair,'pinkc');AT(56.25,23.98,0,lambda:None)
q.obj('Canteen','School')
# ---------- الأبواب: باب الصالة المزدوج، وباب المطبخ وعليه قائمة الأسعار
TJ=json.load(open(D5+'/text.json',encoding='utf8'))
def tmesh(G,k,cx,z,size,mt,y,sg,maxw=None):   # نص كأوجه على درفة الباب
    tt=TJ[k];sz=min(size,maxw/tt['w']) if maxw else size;cu=bpy.data.curves.new('FV_t','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for p in tt['c']:
        sp_=cu.splines.new('POLY');sp_.points.add(len(p)-1);sp_.use_cyclic_u=True
        for a_,(u,v) in zip(sp_.points,p): a_.co=(u*sz,v*sz,0,1)
    ob=bpy.data.objects.new('FV_t',cu);S.collection.objects.link(ob);bpy.context.view_layer.update();me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    for f in me.polygons:
        pt=[(cx+sg*me.vertices[i].co.x,y,z+me.vertices[i].co.y) for i in f.vertices];n=(V(pt[1])-V(pt[0])).cross(V(pt[2])-V(pt[1]));G.poly(mt,pt if n.y*(-sg)<0 else pt[::-1])
    bpy.data.objects.remove(ob);bpy.data.curves.remove(cu)
def leaf(w,h,menu=False,vis=False):
    d_=Geo();d_.box('gdoor',-w,0,-.022,.022,0,h);hx=-w+.075
    for sg in(-1,1): d_.box('metal',hx-.025,hx+.025,min(sg*.022,sg*.03),max(sg*.022,sg*.03),.92,1.16);d_.cyl('metal',(hx,sg*.03,1.05),(hx,sg*.07,1.05),.0095,n=9);d_.cyl('metal',(hx,sg*.07,1.05),(hx+.13,sg*.07,1.05),.0105,n=9);d_.cyl('metal',(hx,sg*.022,.95),(hx,sg*.034,.95),.013,n=10)
    if vis:
        for sg in(-1,1): d_.box('screenb',-w+.14,-w+.32,min(sg*.022,sg*.026),max(sg*.022,sg*.026),1.35,1.85)
    if menu:   # وجه الصالة هو -y بعد الإغلاق
        sg=-1;yy=lambda n:-(.022+n);cx=-w/2;z0=1.28;d_.box('board',cx-.17,cx+.17,-.026,-.022,z0,z0+.50);bx_=lambda mt,x0,x1,a,b,n:d_.poly(mt,[(x0,yy(n),a),(x1,yy(n),a),(x1,yy(n),b),(x0,yy(n),b)])
        tmesh(d_,'pl_t',cx,z0+.44,.055,'lorange',yy(.0062),1,.24);tmesh(d_,'pl_h',cx+.06,z0+.405,.024,'sgreen',yy(.0062),1,.16);bx_('sgreen',cx-.02,cx+.155,z0+.383,z0+.398,.006)
        for i in range(13):
            z_=z0+.360-.0262*i
            if i%2==0: bx_('rowg',cx-.02,cx+.155,z_-.007,z_+.019,.0055)
            tmesh(d_,'pl_%d'%i,cx+.10,z_,.019,'spurple',yy(.0068),1,.10);tmesh(d_,'pp_%d'%i,cx+.01,z_,.019,'spurple',yy(.0068),1,.05)
        for zc,cs in((z0+.30,('orangej','sn2')),(z0+.13,('board','sn2'))):
            for i in range(7): a_=i*.9;K=10;R_=.018+.005*(i%3);c_=(cx-.095+.03*math.cos(a_)*(i>0),zc+.035*math.sin(a_)*(i>0));d_.poly(cs[i%2] if cs[0]!='board' else 'sn2',[(c_[0]+R_*math.cos(2*math.pi*k/K),yy(.0056+.0003*i),c_[1]+R_*math.sin(2*math.pi*k/K)) for k in range(K)])
        d_.box('sgreen',cx-.125,cx-.065,yy(.008),yy(.0045),z0+.05,z0+.11)
    return d_
def hang(d_,n,x,y,a): o=d_.obj(n,'School');o.location=(x,y,.05);o.rotation_euler=(0,0,math.radians(a));return o
hang(leaf(.935,2.26),'CDoor0',53.945,27.9,OPN*97);hang(leaf(.885,2.10,True),'CDoor1',55.2,KDY+.443,90+OPN*86)
g2=Geo();g=g2;lf=leaf(.935,2.26)
for f,mi in zip(lf.f,lf.m): g2.poly(lf.names[mi],[(52.055-lf.v[i][0],27.9+lf.v[i][1],.05+lf.v[i][2]) for i in f][::-1])
F_=Fr((53,28.0,0),(-1,0,0),(0,1,0))
for e in((-1.0,-.95,.04,2.39),(.95,1.0,.04,2.39),(-1.0,1.0,2.34,2.39)): fbox(g2,F_,'gdoor2',e[0],e[1],-.32,.03,e[2],e[3],True)
fbox(g2,F_,'metal',-.14,.14,0,.10,2.5,2.62);fbox(g2,F_,'lampw',-.12,.12,.01,.09,2.485,2.5);g2.obj('HallDoor','School')
for x,y in CLM: L_=bpy.data.lights.new('FV_cl','AREA');L_.energy=26;L_.size=.55;L_.color=(1,.97,.92);o=bpy.data.objects.new('FV_cl',L_);o.location=(x,y,RZ1-.03);link(o,'School')
# ================= السطح =================
a=Geo();a.box('acbox',-.48,.48,-.38,.38,.12,1.02);a.box('acgrill',-.42,.42,-.40,-.375,.2,.94);a.box('cap',-.4,-.3,-.3,.3,0,.12);a.box('cap',.3,.4,-.3,.3,0,.12)
for r in(.34,.23,.12):
    n=20;a.mesh('acbox',[(math.cos(2*math.pi*i/n)*q,-.41,.57+math.sin(2*math.pi*i/n)*q) for q in(r,r-.02) for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
ACM=a.tomesh('AC')
def inst(me,x,y,z,r,c,s=1): o=bpy.data.objects.new(me.name,me);o.location=(x,y,z);o.rotation_euler=(0,0,r);o.scale=(s,s,s);return link(o,c)
RZ=HT-P_
for x0,x1,y,z in((7,19,1.5,H),(7,18,3.0,H),(87,99,1.5,H),(88,100,3.0,H),(22,44,14.3,RZ),(23,42,13.0,RZ),(47,60,13.4,RZ),(63,84,14.3,RZ),(64,83,13.0,RZ),(3,11.5,9.4,RZ),(3,11,7.4,RZ),(94,103,9.4,RZ),(95,103,7.4,RZ),(3.5,12,29,RZ),(94,102,29,RZ)):
    x=x0
    while x<x1:
        if random.random()<.9: inst(ACM,x,y,z,random.choice([0,math.pi])+random.uniform(-.05,.05),'Roof',random.uniform(.95,1.15))
        x+=random.uniform(1.15,1.5)
r=Geo()
for x0,x1,y,z in((21,44,13.65,RZ),(62,85,13.65,RZ),(7,18,2.2,H),(88,100,2.2,H)):
    for k in range(3): r.cyl('metal',(x0,y+k*.09,z+.12),(x1,y+k*.09,z+.12),.03,n=6)
for x,y in((30,8),(74,9),(52,22)): r.cyl('metal',(x,y,RZ),(x,y,HT+.5),.04,n=8);r.cyl('cope',(x,y-.05,HT+.5),(x,y-.35,HT+.65),.12,.6,n=24,cap=False);r.cyl('acgrill',(x,y-.35,HT+.65),(x,y-.06,HT+.51),.59,.12,n=24,cap=False)
r.obj('RoofServices','Roof')
# ================= الخيام: أعمدة عند الزوايا وإطار متقاطع =================
t=Geo();XS=[15.5,30.2,45,61,75.8,90.5];YSB=[15.5,30.0,43.4];PK=15.9;NA,NR=72,14;BAYS=[]
def tent(x0,x1,y0,y1):
    cx,cy=(x0+x1)/2,(y0+y1)/2;hx,hy=(x1-x0)/2-.28,(y1-y0)/2-.28;BAYS.append((cx,cy));vs=[]
    for j in range(NR+1):
        s=j/NR
        for i in range(NA):
            th=2*math.pi*i/NA+math.pi/4;q=(i%(NA//4))/(NA//4);k=i//(NA//4);cor=[(1,1),(-1,1),(-1,-1),(1,-1)];p,n=cor[k],cor[(k+1)%4];e=4*q*(1-q)
            bx=(p[0]+(n[0]-p[0])*q);by=(p[1]+(n[1]-p[1])*q);ins=1-.155*e;ex=cx+hx*bx*(ins if abs(p[0]-n[0])<.1 else 1);ey=cy+hy*by*(ins if abs(p[1]-n[1])<.1 else 1);ez=EA+.12+.75*e
            rx,ry=cx+.95*math.cos(th),cy+.95*math.sin(th);z=ez+(PK-ez)*(1-s)**1.75;vs.append((rx+(ex-rx)*s,ry+(ey-ry)*s,z))
    t.mesh('fabric',vs,[(j*NA+i,(j+1)*NA+i,(j+1)*NA+(i+1)%NA,j*NA+(i+1)%NA) for j in range(NR) for i in range(NA)],True)
    E_=vs[NR*NA:]
    for i in range(NA): t.cyl('steelc',E_[i],E_[(i+1)%NA],.028,n=5,cap=False)
    t.cyl('steelc',(cx,cy,PK-.15),(cx,cy,PK+.1),1.0,n=32);t.cyl('tcap',(cx,cy,PK+.1),(cx,cy,PK+.85),1.0,.72,n=32);t.cyl('tcap',(cx,cy,PK+.85),(cx,cy,PK+1.05),.85,.1,n=32)
    U=V((cx,cy,11.55));Lw=V((cx,cy,10.75));t.cyl('steelc',Lw,(cx,cy,PK),.07,n=10);t.cyl('steelc',U-V((0,0,.12)),U+V((0,0,.12)),.14,n=14)
    for sx in(-1,1):
        for sy in(-1,1): C=V((cx+sx*(x1-x0)/2,cy+sy*(y1-y0)/2,EA));C=C+(U-C).normalized()*.25;t.cyl('steelc',C,U,.075,n=10);t.cyl('steelc',Lw,C.lerp(U,.5),.045,n=8);a_=math.atan2(sy,sx);t.cyl('steelc',U.lerp(C,.3),(cx+.95*math.cos(a_),cy+.95*math.sin(a_),PK-.1),.035,n=8)
for i in range(5): tent(XS[i],XS[i+1],30,43.4)
for i in(0,1,3,4): tent(XS[i],XS[i+1],15.5,30)
def beam(a,b): t.cyl('steelc',(*a,EA-.05),(*b,EA-.05),.12,n=12)
for i in range(5): beam((XS[i],43.1),(XS[i+1],43.1));beam((XS[i],30),(XS[i+1],30)) if i!=2 else None
for x in XS[1:5]: beam((x,30.4),(x,43.1))
for x in(30.2,75.8): beam((x,15.6),(x,30))
CL=[(30.2,30),(75.8,30),(30.2,42.9),(45,42.9),(61,42.9),(75.8,42.9)]
for x,y in CL: t.cyl('steelc',(x,y,0),(x,y,EA+.1),.165,n=20);t.cyl('steelc',(x,y,.0),(x,y,.06),.33,n=20);(t.cyl('blk',(x,y,.06),(x,y,2.0),.2,n=20) if (x,y)==(75.8,30) else None);t.cyl('steelc',(x,y,EA-.2),(x,y,EA+.2),.24,n=20)
for x,y in((15.6,30),(90.4,30),(15.6,43),(90.4,43),(30.2,15.6),(75.8,15.6),(45,30),(61,30),(15.6,15.6),(90.4,15.6)): t.box('steelc',x-.16,x+.16,y-.16,y+.16,EA-.3,EA+.25)
t.obj('Tents','Courtyards')
# ================= أرضيات الساحات والملاعب =================
c=Geo();c.box('gfl',XW,W-XW,CY,NW,-.12,.03)
def rect(mt,x0,x1,y0,y1,z,t=.07):
    for q in((x0,x1,y0,y0+t),(x0,x1,y1-t,y1),(x0,x0+t,y0+t,y1-t),(x1-t,x1,y0+t,y1-t)): c.poly(mt,[(q[0],q[2],z),(q[1],q[2],z),(q[1],q[3],z),(q[0],q[3],z)])
def seg(mt,x0,x1,y0,y1,z): c.poly(mt,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)])
def arc(mt,x,y,r,z,a0=0,a1=360,t=.07,dash=0,clip=None):
    a0,a1=math.radians(a0),math.radians(a1);n=max(12,int(abs(a1-a0)*r*3.6));P=lambda q,i:(x+math.cos(a0+(a1-a0)*i/n)*q,y+math.sin(a0+(a1-a0)*i/n)*q,z)
    for i in range(n):
        if dash and (i//3)%2: continue
        pts=[P(r-t,i),P(r,i),P(r,i+1),P(r-t,i+1)]
        if clip and any(not(clip[0]<=p[0]<=clip[1] and clip[2]<=p[1]<=clip[3]) for p in pts): continue
        c.poly(mt,pts)
Z1=.05;Z2=.062
def slab(mt,x0,x1,y0,y1,z=Z1): c.box(mt,x0,x1,y0,y1,0,z)
# ملعب العشب
c.box('curb',17.52,44.38,16.12,28.88,0,.045);slab('turf',17.7,44.2,16.3,28.7);gx0,gx1,gy0,gy1=19.1,41.6,18.3,28.0;cy_=(gy0+gy1)/2;rect('lw',gx0,gx1,gy0,gy1,Z2,.1);seg('lw',30.3,30.4,gy0,gy1,Z2);arc('lw',30.35,cy_,1.9,Z2,t=.1)
for x,s in((gx0,1),(gx1,-1)):
    a_,b_=sorted((x,x+s*3.6));rect('lw',a_,b_,cy_-3.6,cy_+3.6,Z2,.1);arc('lw',x+s*2.6,cy_,1.9,Z2,-58 if s>0 else 122,58 if s>0 else 238,.1,clip=None);arc('lw',x+s*2.4,cy_,.12,Z2,t=.12)
    for y,q in((gy0,(0,90) if s>0 else (90,180)),(gy1,(270,360) if s>0 else (180,270))): arc('lw',x,y,.9,Z2,*q,t=.1)
# الشريط الشمالي: أحمر تتخلله ملاعب خضراء
slab('red',17.7,88.9,31.0,42.6);slab('red',60.9,88.9,17.4,31.0)
G2=.064;L2=.076
def green(x0,x1,y0,y1): c.box('green',x0,x1,y0,y1,.04,G2);rect('lw',x0,x1,y0,y1,L2)
green(19.0,33.4,32.4,41.4);rect('ly',19.6,32.8,33.3,40.5,L2,.06);[seg('lw',x,x+.07,32.4,41.4,L2) for x in(24.1,28.23)];[seg('ly',x,x+.06,33.3,40.5,L2) for x in(21.6,30.8)];[seg('ly',a_,b_,36.87,36.93,L2) for a_,b_ in((19.6,24.1),(28.3,32.8))]
def bball(x0,x1,y0,y1):
    green(x0,x1,y0,y1);cy=(y0+y1)/2;cx=(x0+x1)/2;q=(x0+.1,x1-.1,y0+.1,y1-.1);seg('lw',cx-.035,cx+.035,y0,y1,L2);arc('ly',cx,cy,1.8,L2)
    for x,s in((x0,1),(x1,-1)):
        a_,b_=sorted((x+s*.5,x+s*5.8));rect('ly',a_,b_,cy-2.45,cy+2.45,L2);arc('ly',x+s*5.8,cy,1.8,L2,-90 if s>0 else 90,90 if s>0 else 270);arc('ly',x+s*1.6,cy,min(6.6,(y1-y0)/2-.35),L2,-90 if s>0 else 90,90 if s>0 else 270,clip=q);arc('lw',x,cy,6.0,L2,-90 if s>0 else 90,90 if s>0 else 270,clip=q);arc('lw',x,cy,8.4,L2,-90 if s>0 else 90,90 if s>0 else 270,dash=1,clip=q);seg('lw',*sorted((x+s*7,x+s*7.07)),cy-.5,cy+.5,L2)
def fball(x0,x1,y0,y1):   # ملعب قدم: خطوط بيضاء والمرمى داخل الأخضر
    c.box('green',x0,x1,y0,y1,.04,G2);a,b,p,q=x0+1.45,x1-1.45,y0+.35,y1-.35;cy=(y0+y1)/2;cx=(x0+x1)/2;rect('lw',a,b,p,q,L2,.08);seg('lw',cx-.04,cx+.04,p,q,L2);arc('lw',cx,cy,1.9,L2,t=.08);arc('lw',cx,cy,.12,L2,t=.12)
    for x,s_ in((a,1),(b,-1)):
        k0,k1=sorted((x,x+s_*3.4));rect('lw',k0,k1,cy-3.3,cy+3.3,L2,.08);arc('lw',x+s_*2.4,cy,1.75,L2,-55 if s_>0 else 125,55 if s_>0 else 235,.08);arc('lw',x+s_*2.3,cy,.11,L2,t=.11)
        for y,d in((p,(0,90) if s_>0 else (90,180)),(q,(270,360) if s_>0 else (180,270))): arc('lw',x,y,.8,L2,*d,t=.08)
    return a,b,cy
def bbw(x0,x1,y0,y1):   # ملعب المتوسط: سلة بخطوط بيضاء ومرميان
    green(x0,x1,y0,y1);cy=(y0+y1)/2;cx=(x0+x1)/2;q=(x0+.05,x1-.05,y0+.05,y1-.05);seg('lw',cx-.04,cx+.04,y0,y1,L2);arc('lw',cx,cy,1.8,L2)
    for x,s in((x0,1),(x1,-1)):
        a_,b_=sorted((x,x+s*5.8));rect('lw',a_,b_,cy-2.45,cy+2.45,L2);h_=(-90,90) if s>0 else (90,270);arc('lw',x+s*5.8,cy,1.8,L2,*h_);arc('lw',x+s*1.5,cy,4.75,L2,*h_,clip=q);[seg('lw',*sorted((x,x+s*1.5)),y_,y_+.07,L2) for y_ in(cy-4.75,cy+4.68)];arc('lw',x+s*1.4,cy,1.25,L2,*h_)
        for k in(1.9,2.8,3.9): seg('lw',*sorted((x+s*k,x+s*(k+.07))),cy-2.62,cy-2.45,L2);seg('lw',*sorted((x+s*k,x+s*(k+.07))),cy+2.45,cy+2.62,L2)
    return x0,x1,cy
def hball(x0,x1,y0,y1):   # ملعب الابتدائي: قوس متصل وقوس منقط
    green(x0,x1,y0,y1);cy=(y0+y1)/2;cx=(x0+x1)/2;q=(x0+.05,x1-.05,y0+.05,y1-.05);seg('lw',cx-.04,cx+.04,y0,y1,L2)
    for x,s in((x0,1),(x1,-1)):
        for R_,d_ in((4.3,0),(6.6,1)):
            seg('lw',*sorted((x+s*(R_-.07),x+s*R_)),cy-1,cy+1,L2) if not d_ else [seg('lw',*sorted((x+s*(R_-.07),x+s*R_)),cy-1+.66*k,cy-.65+.66*k,L2) for k in range(3)]
            for yy,aa in((cy+1,(0,90) if s>0 else (90,180)),(cy-1,(270,360) if s>0 else (180,270))): arc('lw',x,yy,R_,L2,*aa,dash=d_,clip=q)
        seg('lw',*sorted((x+s*5.0,x+s*5.07)),cy-.4,cy+.4,L2)
    return x0,x1,cy
FA=bbw(36.4,59.0,31.9,42.0);bball(62.2,87.6,31.9,42.0);FB=hball(62.2,87.6,18.0,28.4)
seg('ly',61.6,88.6,30.05,30.33,L2);seg('ly',34.86,34.94,31.2,42.4,L2)
def ribbon(mt,a,b,w=.012,up=V((0,0,1))):
    a,b=V(a),V(b);d=(b-a).normalized();s=d.cross(up);s=(s if s.length>.1 else V((1,0,0))).normalized()*w;c.poly(mt,[a-s,b-s,b+s,a+s]);c.poly(mt,[a+s,b+s,b-s,a-s])
def netgrid(mt,A,B,C_,D_,nu,nv,w=.007):   # شبكة خيوط على رباعي
    A,B,C_,D_=map(V,(A,B,C_,D_))
    def rb(p,q):
        nrm=(B-A).cross(D_-A).normalized();s=(q-p).normalized().cross(nrm)*w;c.poly(mt,[p-s,q-s,q+s,p+s]);c.poly(mt,[p+s,q+s,q-s,p-s])
    for i in range(nu+1): k=i/nu;rb(A.lerp(B,k),D_.lerp(C_,k))
    for j in range(nv+1): k=j/nv;rb(A.lerp(D_,k),B.lerp(C_,k))
def goal(x,y,s,net='net'):   # s: اتجاه المرمى نحو الملعب
    for sy in(-1.5,1.5):
        for k in range(10): c.box('blk' if k%2 else 'lw',x-.04,x+.04,y+sy-.04,y+sy+.04,k*.208+.05,(k+1)*.208+.05)
        c.cyl('lw',(x,y+sy,2.1),(x-s*.75,y+sy,2.1),.02,n=6);c.cyl('lw',(x-s*.75,y+sy,2.1),(x-s*1.15,y+sy,.07),.02,n=6);c.cyl('lw',(x-s*1.15,y+sy,.07),(x,y+sy,.07),.02,n=6)
        netgrid(net,(x,y+sy,.07),(x-s*1.15,y+sy,.07),(x-s*.75,y+sy,2.1),(x,y+sy,2.1),7,12)
    for k in range(15): c.box('blk' if k%2 else 'lw',x-.04,x+.04,y-1.5+k*.2,y-1.3+k*.2,2.09,2.17)
    netgrid(net,(x-s*1.15,y-1.5,.07),(x-s*1.15,y+1.5,.07),(x-s*.75,y+1.5,2.1),(x-s*.75,y-1.5,2.1),18,12);netgrid(net,(x-s*.75,y-1.5,2.1),(x-s*.75,y+1.5,2.1),(x,y+1.5,2.1),(x,y-1.5,2.1),18,5)
goal(gx0,cy_,1,'netw');goal(gx1,cy_,-1,'netw');[goal(q[0],q[2],1,'netw') or goal(q[1],q[2],-1,'netw') for q in(FA,FB)]
def hoop(x,y,s,solid):
    B0=x-s*1.9   # قاعدة خلف الخط، والسلة نحو الملعب
    c.box('blk',min(B0-s*.5,B0+s*.9),max(B0-s*.5,B0+s*.9),y-.5,y+.5,.08,.34)
    for sy in(-.32,.32):
        c.cyl('blk',(B0,y+sy,.3),(B0+s*.35,y+sy*.8,2.75),.035,n=8);c.cyl('blk',(B0-s*.55,y+sy,.3),(B0+s*.28,y+sy*.8,2.3),.028,n=8);c.cyl('blk',(B0+s*.35,y+sy*.8,2.75),(B0+s*1.75,y+sy*.6,3.5),.03,n=8);c.cyl('blk',(B0+s*.3,y+sy*.8,2.3),(B0+s*1.75,y+sy*.6,2.98),.03,n=8)
    if solid: c.box('blk',min(B0-s*.05,B0+s*.5),max(B0-s*.05,B0+s*.5),y-.3,y+.3,.3,2.2)
    else:
        for k in range(3): c.box('wood',min(B0+s*.05,B0+s*.3),max(B0+s*.05,B0+s*.3),y-.25,y+.25,.42+k*.62,.95+k*.62)
    q=sorted((B0+s*1.78,B0+s*1.83));c.box('board',q[0],q[1],y-.9,y+.9,2.9,3.95)
    for a_ in((y-.93,y-.87,2.87,3.98),(y+.87,y+.93,2.87,3.98),(y-.9,y+.9,2.87,2.93),(y-.9,y+.9,3.92,3.98)): c.box('blk',q[0]-.01,q[1]+.01,*a_)
    f=B0+s*1.84
    for a_ in((y-.3,y-.26,3.05,3.5),(y+.26,y+.3,3.05,3.5),(y-.3,y+.3,3.05,3.09),(y-.3,y+.3,3.46,3.5)): c.box('blk',min(f,f+s*.004),max(f,f+s*.004),*a_)
    n=20;R0=(f+s*.38,y,3.05);P=[(R0[0]+.23*math.cos(2*math.pi*i/n),y+.23*math.sin(2*math.pi*i/n),3.05) for i in range(n)]
    for i in range(n): c.cyl('rim',P[i],P[(i+1)%n],.013,n=6,cap=False)
    c.cyl('rim',(f,y,3.05),(f+s*.15,y,3.05),.03,n=6)
    for i in range(12):
        a0,a1=2*math.pi*i/12,2*math.pi*(i+1)/12
        for d in(a1,2*a0-a1): ribbon('netw',(R0[0]+.225*math.cos(a0),y+.225*math.sin(a0),3.04),(R0[0]+.13*math.cos(d),y+.13*math.sin(d),2.63),.006,V((math.cos(a0),math.sin(a0),0)))
hoop(62.2,36.95,1,0);hoop(87.6,36.95,-1,1)
# شبكة الطائرة
for y in(32.0,41.8): c.cyl('yel',(26.2,y,0),(26.2,y,2.55),.055,n=14)
netgrid('blk',(26.2,32.05,1.45),(26.2,41.75,1.45),(26.2,41.75,2.4),(26.2,32.05,2.4),66,7,.004)
for z in(1.45,2.4): c.box('netw',26.19,26.21,32.05,41.75,z-.035,z+.035)
def bench(x,y,L,f=1):   # f: جهة الطاولة العالية
    def bx(mt,l0,l1,d0,d1,z0,z1): c.box(mt,x+l0,x+l1,y+min(f*d0,f*d1),y+max(f*d0,f*d1),z0,z1)
    for i in range(5): bx('wood',0,L,-.62+i*.145,-.62+i*.145+.13,.42,.455)
    for i in range(2): bx('wood',0,L,.26+i*.165,.26+i*.165+.15,.76,.795)
    for l in(.22,L/2-.03,L-.28):
        bx('blk',l,l+.06,-.60,.56,.03,.08);bx('blk',l,l+.06,-.60,-.54,.08,.42);bx('blk',l,l+.06,.02,.08,.08,.42);bx('blk',l,l+.06,-.60,.08,.37,.42);bx('blk',l,l+.06,.50,.56,.08,.42)
        c.mesh('blk',[(x+l,y+f*.50,.40),(x+l+.06,y+f*.50,.40),(x+l+.06,y+f*.56,.40),(x+l,y+f*.56,.40),(x+l,y+f*.36,.76),(x+l+.06,y+f*.36,.76),(x+l+.06,y+f*.42,.76),(x+l,y+f*.42,.76)],[q if f>0 else q[::-1] for q in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))])
    for d in(-.57,.05): bx('blk',.22,L-.22,d-.025,d+.025,.03,.075)
BN=[(20.9,29.85,2.5,1),(23.6,29.85,2.4,1),(33.2,29.85,2.5,1),(37.2,29.85,2.5,1)]+[(19.5+2.75*i,42.45,2.5,-1) for i in range(5)]
for q in BN: bench(*q)
def bins(x,y,mt,h=.62,holes=False):
    c.cyl(mt,(x,y,.04),(x,y,h),.17,.225,n=22,cap=False);c.cyl('blk',(x,y,h-.03),(x,y,h-.025),.215,n=22);c.cyl(mt,(x,y,h),(x,y,h+.03),.24,n=22,cap=False);c.cyl('blk',(x,y,.04),(x,y,.05),.17,n=22)
    if holes:
        for j in range(4):
            for i in range(14): a_=2*math.pi*(i+.5*(j%2))/14;rr=.178+.05*(j*.13+.1)/h;z_=.13+j*.125;p0=V((x+math.cos(a_)*rr,y+math.sin(a_)*rr,z_));c.cyl('cbeige',p0,p0+V((math.cos(a_),math.sin(a_),0))*.004,.028,n=8)
for q in((44.1,30.9,'fblk',.62,True),(43.3,31.15,'fblk',.62,True),(60.9,31.2,'binc',.62),(76.45,30.45,'binc',.62),(89.2,28.7,'binc',.62),(89.0,16.9,'binc',.62),(80.6,16.6,'fblk',.7),(44.0,16.9,'binc',.55)): bins(*q)
def recy(x,y,mt):   # حاوية تدوير
    vs=[(x+a*w_,y+b*w_,z) for z,w_ in((.06,.22),(.78,.29)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];c.mesh('kdark',vs,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]);c.box('fblk',x-.31,x+.31,y-.31,y+.31,.78,.90)
    for sy in(-1,1): c.mesh(mt,[(x-.17,y+sy*.262,.30),(x+.17,y+sy*.262,.30),(x+.17,y+sy*.290,.66),(x-.17,y+sy*.290,.66)],[(0,1,2,3) if sy<0 else (3,2,1,0)]);c.mesh('board',[(x-.07,y+sy*.279,.42),(x+.07,y+sy*.279,.42),(x,y+sy*.291,.56)],[(0,1,2) if sy<0 else (2,1,0)])
recy(29.1,30.0,'binb');recy(29.1,29.3,'bing')
def ball(mt,x,y,r_):
    n=14;c.mesh(mt,[(x+r_*math.sin(math.pi*j/8)*math.cos(2*math.pi*i/n),y+r_*math.sin(math.pi*j/8)*math.sin(2*math.pi*i/n),L2+r_-r_*math.cos(math.pi*j/8)) for j in range(9) for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(8) for i in range(n)],True)
for x,y in((30.35,cy_),(47.3,36.95),(74.9,23.2)): ball('board',x,y,.11)
ball('lorange',70,36.95,.12)
def barrier(x,y,L=1.05):   # حاجز بلاستيك أحمر يمتد مع y
    pr=[(-.24,.05),(-.24,.22),(-.13,.40),(-.09,.88),(.09,.88),(.13,.40),(.24,.22),(.24,.05)];n=len(pr);vs=[(x+a_,y+e,z) for e in(0,L) for a_,z in pr];fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    c.mesh('barr',vs,fs);c.mesh('barr',vs,[tuple(range(n))[::-1],tuple(range(n,2*n))])
    for sx in(-1,1):
        for i in range(3): y0=y+.16+i*.29;X_=x+sx*.125;c.mesh('barr',[(X_,y0,.46),(X_+sx*.03,y0+.03,.50),(X_+sx*.03,y0+.19,.50),(X_,y0+.22,.46),(X_-sx*.03,y0,.80),(X_+sx*.0,y0+.03,.76),(X_+sx*.0,y0+.19,.76),(X_-sx*.03,y0+.22,.80)],[q if sx>0 else q[::-1] for q in((1,2,6,5),(0,1,5,4),(2,3,7,6),(3,0,1,2)[::-1],(4,5,6,7))])
BR=[41.0,39.55,38.45,34.6,33.5,32.4,31.3]
for y in BR: barrier(60.55,y)
c.obj('Courts','Courtyards')
# ================= الحروف =================
T=json.load(open(D5+'/text.json',encoding='utf8'))
def text(k,x,y,z,size,ext,mt='letters',maxw=None,rot=0):
    tt=T[k];size=min(size,maxw/tt['w']) if maxw else size;cu=bpy.data.curves.new('FV_txt_'+k,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for p in tt['c']:
        s=cu.splines.new('POLY');s.points.add(len(p)-1);s.use_cyclic_u=True
        for q,(u,v) in zip(s.points,p): q.co=(u*size,v*size,0,1)
    cu.extrude=ext/2;cu.materials.append(M[mt]);o=bpy.data.objects.new('FV_txt_'+k,cu);o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,rot);return link(o,'Signs')
text('full',42.6,-1.38,1.52,1.25,.2,maxw=11.4)
for k,x in(('q3',29.9),('q2',53.0),('q1',76.1)): text(k,x,2-.12-.05,PF+3.75,.52,.07,'gold',maxw=2.5)
ROT=lambda F:math.atan2(F.N.x,-F.N.y)
def ftext(F,k,u,z,size,mt,n,maxw=None,ext=.03): p=F.p(u,n+ext/2,z);return text(k,p.x,p.y,p.z,size,ext,mt,maxw,ROT(F))
def book(q,F,mt,u,z,s_,n,t=.05):   # رمز كتاب مفتوح مبسّط
    for sg in(1,-1):
        pts=[(u+sg*a*s_,z+b*s_) for a,b in((.04,0),(.95,.28),(.95,1.2),(.04,.9))]
        for i in range(4): A,B=pts[i],pts[(i+1)%4];q.cyl(mt,F.p(A[0],n,A[1]),F.p(B[0],n,B[1]),t*s_,n=8)
        for h in(.3,.55):
            q.cyl(mt,F.p(u+sg*.25*s_,n,z+(h+.02)*s_),F.p(u+sg*.75*s_,n,z+(h+.18)*s_),t*.6*s_,n=6)
s=Geo();FT=south(2.3,YT);book(s,FT,'letters',0,18.02,.86,.08,.085);book(s,south(35.35,-1.38),'letters',0,1.4,1.15,0,.09)
FB_=south(0,YT-.16)
ftext(south(W-2.35,YT-.16),'park',0,4.62,.62,'gold',.06,2.9,.07)
ftext(FB_,'madaris',2.3,14.72,1.62,'letters',.08,4.35,.14);ftext(FB_,'fursan',2.3,11.12,1.62,'letters',.08,4.5,.14)
ftext(FB_,'dip',3.45,8.02,.52,'letters',.06,2.25,.1);ftext(FB_,'dipE',1.15,8.02,.42,'letters',.06,2.2,.1);ftext(FB_,'spec',3.45,7.28,.52,'letters',.06,2.25,.1);ftext(FB_,'specE',1.15,7.28,.42,'letters',.06,2.2,.1)
# لوحات الساحات
def mural(F,u0,z0,Wb,Hb,sec,stage=True):   # جدارية القسم من الصور: ستارة خضراء وبنفسجية وقوس ودرج (الشعار كتاب مبسط)
    n=.06;fbox(s,F,'cap',u0-.03,u0+Wb+.03,0,n,z0-.03,z0+Hb+.03);U=lambda a:u0+a*Wb;Zz=lambda b:z0+b*Hb;q=lambda mt,a,b,c_,d_,k:fquad(s,F,mt,U(a),U(b),Zz(c_),Zz(d_),n+.004*k)
    def disc(mt,m,c_,rx,rz,k,a0=0,a1=2*math.pi,K=40):
        pts=[(m+math.cos(a0+(a1-a0)*i/K)*rx,n+.004*k,c_+math.sin(a0+(a1-a0)*i/K)*rz) for i in range(K+1)]
        for i in range(K): fpoly(s,F,mt,[(m,n+.004*k,c_),pts[i],pts[i+1]])
    tx=lambda key,m,z,size,mt,k,mw:ftext(F,key,m,z,size,mt,n+.004*k,mw,.012)
    m=u0+Wb/2
    if stage:
        q('sgreen',0,.5,0,1,1);q('mbrick',.5,1,0,1,1);q('board',.42,.58,.8,1,2)
        for i in range(7): q('sgreen2',.015+i*.058,.032+i*.058,.18,.99-.05*(i%3),2);q('spurple',.97-i*.058-.0,.985-i*.058,.18,.99-.05*(i%3),2)
        q('spurple',0,1,.12,.21,3);q('sgreen',0,1,0,.12,3)
        ax=.225*Wb
        for mt,k,e in(('sgreen',4,0),('spurple',5,.045),('board',6,.12)):
            w_=ax-e*Hb*1.1;zt=Hb*.62-0*e;fquad(s,F,mt,m-w_,m+w_,z0+.13*Hb,z0+zt,n+.004*k);disc(mt,m,z0+zt,w_,Hb*(.33-e*1.0),k,0,math.pi)
        for i in range(9): a_=math.pi*(i/8);disc('lampw',m+math.cos(a_)*(ax-.045*Hb*1.6),z0+Hb*.62+math.sin(a_)*Hb*.245,.045*Hb*.75,.045*Hb*.75,7,K=12)
        for i in range(4): e=Wb*(.135-.022*i);q('board',.5-e/Wb,.5+e/Wb,.055*i+.01,.055*(i+1)+.01,8+i);q('cap',.5-e/Wb,.5+e/Wb,.055*(i+1)+.0,.055*(i+1)+.01,8+i)
        fpoly(s,F,'spurple',[(m-Wb*.05,n+.05,z0+.01*Hb),(m+Wb*.05,n+.05,z0+.01*Hb),(m+Wb*.034,n+.05,z0+.235*Hb),(m-Wb*.034,n+.05,z0+.235*Hb)])
        cz=z0+Hb*.735;disc('sgreen',m,cz,Hb*.145,Hb*.145,7);disc('board',m,cz,Hb*.137,Hb*.137,8);book(s,F,'spurple',m,cz-.075*Hb,.10*Hb,n+.04,.1)
        tx('m_name',m,z0+Hb*.46,Hb*.115,'spink2',8,ax*1.62);tx('m_'+sec,m,z0+Hb*.34,Hb*.085,'sgreen2',8,ax)
        for a0,mt,bd,ks in((.045,'sgreen','spurple',('v0','v1','v2','v3')),(.835,'spink2','sgreen',('r0','r1','r2','r3'))):
            q(bd,a0-.008,a0+.128,.15,.66,9);q(mt,a0,a0+.12,.165,.645,10);mm=U(a0+.06);tx(ks[0],mm,Zz(.46),Hb*.085,'board',11,Wb*.085)
            for i in range(3): tx(ks[i+1],mm,Zz(.355-.085*i),Hb*.06,'board',11,Wb*.10)
        for a0,tl in((.11,1),(.30,1),(.70,-1),(.89,-1)):   # كشافات المسرح
            p=[(U(a0)-.09*Hb,Zz(.84)),(U(a0)+.05*Hb,Zz(.90)),(U(a0)+.09*Hb,Zz(.76)),(U(a0)-.05*Hb,Zz(.72))];p=p if tl>0 else [(2*U(a0)-x_,z_) for x_,z_ in p][::-1];fpoly(s,F,'spink2',[(x_,n+.04,z_) for x_,z_ in p][::-1]);disc('board',U(a0)+tl*.07*Hb,Zz(.79),.03*Hb,.06*Hb,11,K=14)
    else:   # جدارية المتوسط: لوح أبيض بين لوحين بنفسجي وأخضر
        q('mbrick',0,1,.40,1,1);q('lbrick',0,1,0,.40,1)
        for i in range(1,9): q('spink2',0,1,i/9-.004,i/9+.004,2)
        for j in range(9):
            for i in range(9): o_=.055*(j%2);a0=i*.11+o_;(q('spink2',a0,a0+.003,j/9,(j+1)/9,2) if a0<.99 else None)
        for a0,b0,mt in((.235,.265,'sgreen2'),(.735,.765,'spink2')): q(mt,a0,b0,0,1,3)
        q('spink2',.235,.765,.0,.09,3);q('board',.265,.735,.09,1,4)
        for a0,mt,ks in((.115,'sgreen2',('v0','v1','v2','v3')),(.885,'spink2',('r0','r1','r2','r3'))):
            mm=U(a0);fquad(s,F,mt,mm-.075*Wb,mm+.075*Wb,Zz(.40),Zz(1),n+.016);disc(mt,mm,Zz(.40),.075*Wb,.22*Hb,4,math.pi,2*math.pi);tx(ks[0],mm,Zz(.70),Hb*.12,'board',6,Wb*.10)
            for i in range(3): tx(ks[i+1],mm,Zz(.54-.12*i),Hb*.085,'board',6,Wb*.11)
        cz=z0+Hb*.76;disc('spink2',m,cz,Hb*.155,Hb*.155,6);disc('board',m,cz,Hb*.147,Hb*.147,7);book(s,F,'spurple',m,cz-.08*Hb,.105*Hb,n+.04,.1)
        tx('m_name',m,z0+Hb*.40,Hb*.17,'spink2',6,Wb*.42);tx('m_'+sec,m,z0+Hb*.22,Hb*.12,'fblk',6,Wb*.24)
    # العلم وحامله وكشاف صغير فوق الجدارية
    fu=m-Wb*(.12 if stage else .02);z_=z0+Hb+(.55 if stage else .35);s.cyl('metal',F.p(fu+.45,.02,z_),F.p(fu,.42,z_+.10),.016,n=8);s.cyl('steeld',F.p(fu+.55,.02,z_-.15),F.p(fu+.55,.30,z_-.12),.02,n=8);fbox(s,F,'steeld',fu+.42,fu+.68,.24,.36,z_-.34,z_-.12)
    K=9   # العلم يتدلى من السارية من الجدار للطرف
    for bk in(0,1):
        for i in range(K):
            f0,f1=i/K,(i+1)/K;Q_=[(fu+.45-.45*f_+.035*math.sin(f_*8+e*2)*e,.05+.37*f_+.03*math.sin(f_*10)*e,z_+.01+.09*f_-e*(1.0-.12*abs(f_-.5))) for e,f_ in((1,f0),(1,f1),(0,f1),(0,f0))];fpoly(s,F,'kgreen',Q_ if not bk else Q_[::-1])
CB=lambda x:Fr((x,CY,0),(-1,0,0),(0,1,0))
mural(CB(XW+16.95),0,.75,5.5,1.75,'S');mural(CB(W-XW-11.15),0,.75,5.5,1.75,'P');mural(Fr((44.6,NW,0),(1,0,0),(0,-1,0)),0,.95,6.2,1.95,'M',False)
s.obj('Emblem','Signs')
# ================= الموقع الملاصق للمدرسة =================
e=Geo()
[e.box('conc',*k_,-.6,-.03) for k_ in((-3.3,100.5,-6.7,8.2),(100.5,W+4,-6.7,2.2),(W-.25,W+4,2.2,DEP),(-3.3,.3,8.2,DEP))];e.box('asph',-3.3,W+4,-15.6,-6.62,-.6,-.1)
e.box('asph',W+3.75,W+11.5,-15.6,DEP,-.6,-.1);e.box('curb',W+3.4,W+3.75,-6.4,DEP,-.6,.05)
for q in range(1,41): e.box('yel',q*2.6,q*2.6+1.3,-7.35,-7.2,-.1,-.092)
for q in range(6): e.box('lw',73.2+q,73.7+q,-12.4,-8.6,-.1,-.092);e.box('lw',50.2+q,50.7+q,-12.4,-8.6,-.1,-.092)
e.box('paver',0,100.5,-6.4,8.2,-.1,.02);e.box('paver',100.5,W,-6.4,2.2,-.1,.02);e.box('paver',W,W+3.4,-6.4,DEP,-.1,.0)
for q in((26,33.5),(49,57),(72.5,80)): e.box('conc',q[0]-.3,q[1]+.3,-6.4,-.8,-.05,.05)
e.box('conc',0,E5,-6.4,8.2,-.05,.04);e.box('conc',W-E5,W,-6.4,2.2,-.05,.04)
LX0,LX1=33.9,48.7
nx,ny=60,18;gv=[(LX0+(LX1-LX0)*i/nx,-5.7+4.1*j/ny,.06+.16*math.sin(math.pi*min(1,j/ny*1.1)*.55)+.03*math.sin(i*1.3+j)) for j in range(ny+1) for i in range(nx+1)];e.mesh('grass',gv,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],True)
for q in((LX0-.2,LX1+.2,-5.92,-5.7),(LX0-.22,LX0,-5.92,-1.2),(LX1,LX1+.22,-5.92,-1.2)): e.box('curb',*q,-.05,.2)
e.box('gdark',LX0,LX1,-1.62,-1.12,0,1.15);e.box('gdark',LX0-.03,LX1+.03,-1.66,-1.08,1.15,1.2)
for i in range(17): x=35.0+i*.76;e.cyl('blk',(x,-1.38,1.2),(x,-1.38,1.62),.018,n=6)
for x in [8.3+2.75*i for i in range(7)]+[58.8+2.6*i for i in range(6)]+[81.5+2.7*i for i in range(7)]: e.box('kdark',x-.07,x+.07,-6.1,-.6,.02,.035)
for x in range(0,106):
    if not(25<x<34 or 48.6<x<57.4 or 72<x<80.4 or x<6 or x>99): e.box('curb',x,x+.97,-6.62,-6.4,-.05,.14)
for y,hh in((-.7,5.4),(-2.6,6.4),(-4.5,5.4)):
    e.cyl('metal',(-1.7,y,0),(-1.7,y,hh),.05,.036,n=12);e.cyl('yel',(-1.7,y,hh),(-1.7,y,hh+.1),.07,.02,n=12);e.cyl('conc',(-1.7,y,0),(-1.7,y,.18),.22,n=16)
# ================= الطلعة والشارع =================
cl=lambda v:max(0,min(1,v));ss=lambda t:t*t*(3-2*t)
def hW(y):
    if y<-5: return -.46*cl((-5-y)/11)
    t=cl((y+1)/44);return RH*(.6*t+.4*ss(t))
def hN(x):
    if x>102: return -.46*cl((x-102)/10)
    return RH*(1-ss(cl((x-26)/76)))
RL=lambda x,y:hW(y) if y<=DEP else (RH if x<=0 else hN(x))
rd=Geo();XI,XO,XE=-3.3,-16.0,-17.4;YI,YO,YE=47.6,58.0,59.4
def cell(mt,x0,x1,y0,y1,dz): rd.poly(mt,[(x0,y0,RL(x0-1e-6 if x0<=0 else x0,y0)+dz),(x1,y0,RL(x1-1e-6 if x1<=0 else x1,y0)+dz),(x1,y1,RL(x1-1e-6 if x1<=0 else x1,y1)+dz),(x0,y1,RL(x0-1e-6 if x0<=0 else x0,y1)+dz)])
ys=[-16+.0]+[-14.5+1.75*i for i in range(35)];ys=[y for y in ys if y<DEP-.4]+[DEP]
for a,b in zip(ys,ys[1:]):
    cell('paver',XE,XO,a,b,0)
    for q0,q1 in((XO,-9.65),(-9.65,XI)): cell('asph',q0,q1,a,b,-.14)
    if b>-6.4: cell('paver',XI,0,max(a,-6.4),b,.012)
xs=[0+2.0*i for i in range(57)]
for a,b in zip(xs,xs[1:]):
    cell('paver',a,b,DEP+1e-4,YI,.012);cell('paver',a,b,YO,YE,0)
    for q0,q1 in((YI,52.8),(52.8,YO)): cell('asph',a,b,q0,q1,-.14)
D1=DEP+1e-4
for i in range(15,91):   # الرصيف حتى وجه السور الخلفي
    a,b=max(15.5,float(i)),min(90.5,i+1.0)
    if b>a: rd.poly('paver',[(a,NW+.28,hN(a)+.012),(b,NW+.28,hN(b)+.012),(b,DEP+1e-4,hN(b)+.012),(a,DEP+1e-4,hN(a)+.012)])
cell('paver',XI,0,D1,YI,.012);cell('paver',XE,XO,D1,YE,0);cell('paver',XO,0,YO,YE,0)
for q in((XO,-9.65,D1,YI),(-9.65,XI,D1,YI),(XO,-9.65,YI,YO),(-9.65,0,YI,YO)): cell('asph',*q,-.14)
def curbline(P,side):   # بردورة على خط، side=+1 الحافة لليسار
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        d=V((x1-x0,y1-y0,0)).normalized();nn=V((-d.y,d.x,0))*side*.18;z0,z1=RL(x0,y0),RL(x1,y1);A0=V((x0,y0,z0+.03));B0=V((x1,y1,z1+.03));A1=A0+nn;B1=B0+nn;dn=V((0,0,-.2))
        for q in([A0,B0,B1,A1],[A1,B1,B1+dn,A1+dn]):
            nr=(q[1]-q[0]).cross(q[2]-q[0]);w_=V((0,0,1)) if q[1] is B0 and q[2] is B1 else nn;rd.poly('curb',q if nr.dot(w_)>0 else q[::-1])
w1=[(XI,y) for y in ys];curbline(w1+[(XI,YI)]+[(x,YI) for x in xs],1)
curbline([(XO,y) for y in ys]+[(XO,YO)]+[(x,YO) for x in xs],-1)
# سور ساند وحاجز على الحافة الخارجية
OUTL=[(XE,y) for y in ys]+[(XE,YE)]+[(x,YE) for x in xs]
for (x0,y0),(x1,y1) in zip(OUTL,OUTL[1:]):
    z0,z1=RL(x0,y0),RL(x1,y1);rd.poly('conc',[(x1,y1,-.62),(x0,y0,-.62),(x0,y0,z0),(x1,y1,z1)][::-1] if False else [(x0,y0,-.62),(x0,y0,z0),(x1,y1,z1),(x1,y1,-.62)])
    if min(z0,z1)>.45:
        i0=V((x0,y0,z0));i1=V((x1,y1,z1));off=V((.15,0,0)) if x0==x1 else V((0,-.15,0));i0+=off;i1+=off
        rd.cyl('metal',i0,i0+V((0,0,.95)),.035,n=8)
        for h_ in(.5,.95): rd.cyl('metal',i0+V((0,0,h_)),i1+V((0,0,h_)),.03,n=8)
rd.poly('conc',[(112,DEP,-.62),(112,YE,-.62),(112,YE,RL(112,YE)),(112,DEP,RL(112,DEP))])
for k in range(13):   # خط منتصف متقطع
    y=-12+4.4*k
    if y<42: rd.poly('lw',[(-9.72,y,RL(-9,y)-.128),(-9.58,y,RL(-9,y)-.128),(-9.58,y+2,RL(-9,y+2)-.128),(-9.72,y+2,RL(-9,y+2)-.128)])
for k in range(25):
    x=2+4.4*k
    if x<108: rd.poly('lw',[(x,52.73,RL(x,52)-.128),(x+2,52.73,RL(x+2,52)-.128),(x+2,52.87,RL(x+2,52)-.128),(x,52.87,RL(x,52)-.128)])
LAMPS=[(XE+.55,6,1,0),(XE+.55,27,1,0),(XE+.9,YE-.9,.7,-.7),(18,YE-.55,0,-1),(44,YE-.55,0,-1),(70,YE-.55,0,-1),(94,YE-.55,0,-1)];STL=[]
for x,y,dx,dy in LAMPS:
    z=RL(x,y);rd.cyl('cap',(x,y,z),(x,y,z+.5),.11,n=14);rd.cyl('steeld',(x,y,z+.5),(x,y,z+6.6),.07,.045,n=12);rd.cyl('steeld',(x,y,z+6.55),(x+dx*2,y+dy*2,z+6.95),.04,n=10);p=(x+dx*2.1,y+dy*2.1,z+6.93)
    rd.box('steeld',p[0]-.32,p[0]+.32,p[1]-.32,p[1]+.32,p[2],p[2]+.09);rd.box('lampw',p[0]-.24,p[0]+.24,p[1]-.24,p[1]+.24,p[2]-.02,p[2]);STL.append((*p,))
B=Geo();fb=[]   # السور من جهة الشارع: ألواح صفراء بإطار رمادي بنفسجي
for x0,x1,h in st:
    n=max(1,round((x1-x0)/6.0));fb+=[(x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n,h) for i in range(n)]
for k,(x0,x1,h) in enumerate(fb):
    F=Fr((x0,NW+.3,0),(1,0,0),(0,1,0));L=x1-x0;zb=max(hN(x0),hN(x1))+.62;fquad(B,F,'byel',0,L,(RH if k==0 else zb-.1),h-.3,.014)
    for q in((0,.26),(L-.26,L)): fbox(B,F,'bframe',q[0],q[1],0,.11,0,h)
    fbox(B,F,'bframe',0,L,0,.11,h-.34,h+.02);fbox(B,F,'bframe',-.03,L+.03,-.33,.16,h+.02,h+.1,True)
    for q in(((.26,L-.26),) if k else ((.26,.6),(2.9,L-.26))): fbox(B,F,'bframe',q[0],q[1],0,.09,0,zb)
    if k==len(fb)-1:   # باب جهة الشرق وعمود الهلال
        z0=hN(88.4)+.05;fbox(B,F,'gdoor',1.9,2.85,.014,.12,z0,z0+2.1);fbox(B,F,'gdoor2',1.82,1.9,.014,.14,z0,z0+2.18);fbox(B,F,'gdoor2',2.85,2.93,.014,.14,z0,z0+2.18);fbox(B,F,'gdoor2',1.82,2.93,.014,.14,z0+2.1,z0+2.18);fbox(B,F,'metal',2.65,2.8,.12,.17,z0+1.0,z0+1.03)
        for x,y in((87.4,46.9),(89.3,46.9),(89.3,45.2)):
            for i in range(6): B.cyl('rim' if i%2==0 else 'board',(x,y,hN(x)+i*.17),(x,y,hN(x)+(i+1)*.17),.055,n=14)
        B.box('board',86.05,86.25,NW+.05,NW+.25,h,h+.75);B.cyl('board',(86.15,NW+.15,h+.75),(86.15,NW+.15,h+1.0),.13,.02,n=4)
        for i in range(12): a0,a1=math.radians(125+i*24),math.radians(149+i*24);r_=lambda q_:.022*math.sin(math.pi*max(.04,min(.96,q_)))+.004;B.cyl('board',(86.15+.16*math.cos(a0),NW+.15,h+1.18+.16*math.sin(a0)),(86.15+.16*math.cos(a1),NW+.15,h+1.18+.16*math.sin(a1)),r_(i/12),r_((i+1)/12),n=8)
    if k%2: fbox(B,F,'kdark',L/2-.2,L/2+.2,.12,.38,h-.02,h+.09,True)
for x,y in((XW+.3,46.9),(XW+3.4,46.9),(XW+3.4,45.2)):
    for k in range(6): B.cyl('rim' if k%2==0 else 'board',(x,y,hN(x)+k*.17),(x,y,hN(x)+(k+1)*.17),.055,n=14)
# حوض الزرع عند البرج: شجيرات ونخلة
e_=(-3.1,-.3,-6.15,-.4);B.box('curb',e_[0]-.16,e_[1]+.16,e_[2]-.16,e_[3]+.16,-.1,.2);B.poly('grass',[(e_[0],e_[2],.21),(e_[1],e_[2],.21),(e_[1],e_[3],.21),(e_[0],e_[3],.21)])
Rn=random.Random(5)
def leafq(mt,p,d,ln,w,droop=.0):
    p=V(p);d=V(d).normalized();sd=d.cross(V((0,0,1)));sd=(sd if sd.length>.05 else V((1,0,0))).normalized()*w;m_=p+d*ln*.5+V((0,0,ln*.06));B.poly(mt,[p,m_+sd,p+d*ln-V((0,0,droop*ln)),m_-sd])
def frang(x,y,H_):
    def br(p,d,L,rr,dep):
        q=p+d*L;B.cyl('bark',p,q,rr,rr*.8,n=7,cap=False)
        if dep==0:
            for i in range(15): a=Rn.uniform(0,6.28);leafq(Rn.choice(['leaf','leaf','leaf2']),q-d*Rn.uniform(0,.12),(math.cos(a),math.sin(a),Rn.uniform(-.15,.75)),Rn.uniform(.22,.38),.05,.12)
            if Rn.random()<.5:
                for i in range(7):
                    c_=q+d*.12+V((Rn.uniform(-.08,.08),Rn.uniform(-.08,.08),Rn.uniform(0,.08)))
                    for k in range(5): leafq('board',c_,(math.cos(i+k*1.257),math.sin(i+k*1.257),.35),.05,.016)
            return
        for i in range(Rn.choice([2,3])): a=Rn.uniform(0,6.28);br(q,(d+V((math.cos(a),math.sin(a),.25))*.75).normalized(),L*Rn.uniform(.62,.85),rr*.74,dep-1)
    for i in range(3): a=i*2.1+Rn.random();br(V((x,y,.15)),V((math.cos(a)*.35,math.sin(a)*.35,1)).normalized(),H_*.36,.055,4)
def palm(x,y,H_,n_=17):
    B.cyl('bark',(x,y,.1),(x,y,H_*.32),.16,.12,n=12)
    for i in range(n_):
        a=i*2.4;el=Rn.uniform(.35,1.25);L=H_*Rn.uniform(.62,.8);P=[V((x+math.cos(a)*math.cos(el)*L*k/11,y+math.sin(a)*math.cos(el)*L*k/11,H_*.32+math.sin(el)*L*k/11-.55*L*(k/11)**2)) for k in range(12)]
        for k in range(11):
            B.cyl('leaf2',P[k],P[k+1],.016,n=4,cap=False);d=(P[k+1]-P[k]).normalized();sd=d.cross(V((0,0,1)));sd=(sd if sd.length>.01 else V((1,0,0))).normalized()
            for h_ in(0,.5):
                for sg in(-1,1): leafq('leaf2' if (k+i)%3 else 'leaf',P[k].lerp(P[k+1],h_),sd*sg+d*.75+V((0,0,-.12)),.42*(1-.45*abs(k/11-.45)*2)*H_/3,.017,.25)
def shrub(x,y,z,r0,n_):
    for i in range(26): a=Rn.uniform(0,6.28);e=Rn.uniform(.1,1.4);B.cyl('bark',(x,y,.1),(x+math.cos(a)*math.cos(e)*r0*.9,y+math.sin(a)*math.cos(e)*r0*.9,z+math.sin(e)*r0*.8),.018,.006,n=4,cap=False)
    for i in range(n_):
        v_=V((Rn.gauss(0,1),Rn.gauss(0,1),Rn.gauss(0,1))).normalized();q=Rn.random()**.4*r0*(1+.22*math.sin(v_.x*5+v_.y*7));leafq('leaf' if Rn.random()<.7 else 'leaf2',(x+v_.x*q,y+v_.y*q,z+v_.z*q*.85),(Rn.gauss(0,1),Rn.gauss(0,1),Rn.uniform(-.4,.6)),Rn.uniform(.08,.14),.028,.1)
for x in(13.0,63.5,92.0):   # أعمدة إنارة المواقف
    B.cyl('conc',(x,-6.35,0),(x,-6.35,.35),.26,n=16);B.cyl('steeld',(x,-6.35,.35),(x,-6.35,9.2),.09,.055,n=14);B.cyl('steeld',(x,-6.35,9.15),(x,-8.0,9.5),.035,n=10);B.box('steeld',x-.13,x+.13,-8.7,-7.95,9.46,9.56);B.box('lampw',x-.1,x+.1,-8.6,-8.05,9.445,9.46)
for x in(23.46,82.46):   # علامة ذوي الإعاقة
    q_=lambda a,b:(x+a,-.03,.78+b);K=26
    for i in range(K):
        if i%7!=6: a0,a1=2*math.pi*i/K,2*math.pi*(i+1)/K;B.cyl('dblue',q_(.42*math.cos(a0),.42*math.sin(a0)),q_(.42*math.cos(a1),.42*math.sin(a1)),.022,n=5)
    for i in range(16):
        a0,a1=math.radians(120+i*15),math.radians(135+i*15);B.cyl('dblue',q_(-.03+.15*math.cos(a0),-.1+.15*math.sin(a0)),q_(-.03+.15*math.cos(a1),-.1+.15*math.sin(a1)),.018,n=5)
    for a,b in(((-.05,.12),(-.03,-.06)),((-.03,-.06),(.1,-.06)),((.1,-.06),(.17,-.22)),((-.05,.04),(.09,.04))): B.cyl('dblue',q_(*a),q_(*b),.024,n=6)
    B.cyl('dblue',(x-.06,-.04,1.0),(x-.06,-.02,1.0),.05,n=12)
frang(-1.9,-5.0,2.9);frang(-2.5,-3.4,2.4);palm(-1.2,-3.6,2.7);palm(-2.3,-1.4,1.8,13);shrub(-2.0,-1.9,3.0,1.3,3600)
B.obj('Boundary','Site')
rd.obj('Road','Site')
# أعلام مرسومة بصورة (تتحرك في الموقع)
FLAGS=[(-1.7,-.7,5.3,'school',1.8,1.2),(-1.7,-2.6,6.3,'saudi',2.4,1.6),(-1.7,-4.5,5.3,'school',1.8,1.2)]
for fi,(x,y,z,k,w_,h_) in enumerate(FLAGS):
    n=20;vs=[(x-.05-w_*i/n,y+.16*math.sin(i*.55+fi)*(i/n),z-h_+h_*j-.03*i/n*w_) for j in(0,1) for i in range(n+1)];fs=[(i,i+1,n+2+i,n+1+i) for i in range(n)]
    for bk in(0,1):
        me=bpy.data.meshes.new('FV_flag%d%d'%(fi,bk));me.from_pydata(vs if not bk else [(a,b+.004,c_) for a,b,c_ in vs],[],[f[::-1] for f in fs] if not bk else fs);uv=me.uv_layers.new(name='u')
        for p in me.polygons:
            for l,v in zip(p.loop_indices,p.vertices):
                a=(v%(n+1))/n;uv.data[l].uv=((a if bk else 1-a) if False else (1-a if not bk else a),v//(n+1))
        nm='FV_flag_'+k;mt=bpy.data.materials.get(nm)
        if not mt:
            mt=bpy.data.materials.new(nm);mt.use_nodes=True;N=mt.node_tree.nodes;pr=next(q for q in N if q.type=='BSDF_PRINCIPLED');im=N.new('ShaderNodeTexImage');im.image=bpy.data.images.load(D+'/flag_'+k+'.png',check_existing=True);mt.node_tree.links.new(im.outputs[0],pr.inputs['Base Color']);pr.inputs['Roughness'].default_value=.8;pr.inputs['Alpha'].default_value=1;mt.use_backface_culling=True
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(mt);link(bpy.data.objects.new('FV_Flag%d%d'%(fi,bk),me),'Site')
e.obj('Site','Site')
gr=Geo();vs=[];fs=[]
for i in range(60000):
    x=random.uniform(LX0+.03,LX1-.03);j=random.random();y=-5.68+4.05*j;z=.06+.16*math.sin(math.pi*min(1,j*1.1)*.55);h=random.uniform(.03,.09);an=random.uniform(0,6.28);w=.006;dx,dy=math.cos(an)*w,math.sin(an)*w;b=len(vs);vs+=[(x-dx,y-dy,z-.01),(x+dx,y+dy,z-.01),(x+random.uniform(-.03,.03),y+random.uniform(-.03,.03),z+h)];fs.append((b,b+1,b+2))
gr.mesh('grass',vs,fs);gr.obj('Grass','Site')
info=dict(objs=len(S.objects),polys=sum(len(m.polygons) for m in bpy.data.meshes if m.name.startswith('FV_')),bays=BAYS,steps=st)

exec(compile(open(D5+'/in7.py',encoding='utf8').read(),'in7','exec'))

# خبز إضاءة ملحق v10 على كرت الشاشة: لمبات، ثم نهار الشبابيك، ثم بانوراما لكل غرفة
import bpy,math,json,time,traceback,numpy as np,os
from mathutils import Vector as V
OUT=globals().get('OUT') or HERE+'/out/';os.makedirs(OUT,exist_ok=True);SPP=globals().get('SPP',1024);SIZE=globals().get('SIZE',4096);LOG={}
SCN=bpy.data.scenes.get('X_Bake')
if SCN: bpy.data.scenes.remove(SCN)
SCN=bpy.data.scenes.new('X_Bake')
if bpy.context.window: bpy.context.window.scene=SCN
exec(compile(open(HERE+'/bl10.py',encoding='utf8').read(),'bl10','exec'),globals())
Q_.pack(SIZE);R_=Q_.out()
S=SCN;S.render.engine='CYCLES';c=S.cycles;c.use_adaptive_sampling=False;c.max_bounces=9;c.diffuse_bounces=8;c.glossy_bounces=2;c.transparent_max_bounces=14;c.sample_clamp_indirect=4;c.device=globals().get('DEV','GPU')
w=bpy.data.worlds.get('X_W') or bpy.data.worlds.new('X_W');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def lamp(t,n,loc,**k):
    l=bpy.data.lights.new('X_'+n,t)
    for a,b in k.items(): setattr(l,a,b)
    o=bpy.data.objects.new('X_'+n,l);S.collection.objects.link(o);o.location=loc;return o
LED=[]
for k,x,y,z,sz,e,col in OF.LAMP:
    if k=='A': LED.append(lamp('AREA','a',(x,y,z-.004),energy=e,size=sz,color=col))
    else: LED.append(lamp('SPOT','s',(x,y,z-.004),energy=e*4,spot_size=2.5,spot_blend=.9,shadow_soft_size=sz,color=col))
for x in np.arange(17.5,116,2.5):
    for y in((9.0,11.4)): LED.append(lamp('AREA','c',(float(x),y,2.79),energy=18,size=.565,color=(1,.985,.955)))
for u in((29.4,1.9),(87.7,1.9)): pass
sun=lamp('SUN','sun',(0,0,9),energy=7,angle=.012,color=(1,.84,.60));e,a=math.radians(24),math.radians(125);d=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));sun.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def mode(k): [setattr(o,'hide_render',k=='win') for o in LED];sun.hide_render=k=='led';bg.inputs[0].default_value=(.72,.84,1,1);bg.inputs[1].default_value=0 if k=='led' else 1.6
def prox(n,vs,col,fs=None):
    me=bpy.data.meshes.new('X_p'+n);me.from_pydata(vs,[],fs or [(0,1,2,3)]);o=bpy.data.objects.new('X_p'+n,me);m=bpy.data.materials.get('X_p'+n) or bpy.data.materials.new('X_p'+n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(*col,1);b=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(a.outputs[0],b.inputs[0]);me.materials.append(m);S.collection.objects.link(o)
X0,X1,Y0,Y1,H=16.25,116.249,7.624,12.751,2.80   # قشرة الممر البديلة
prox('f',[(X0,Y0,-.001),(X1,Y0,-.001),(X1,Y1,-.001),(X0,Y1,-.001)],(.55,.55,.55));prox('c',[(X0,Y0,H),(X0,Y1,H),(X1,Y1,H),(X1,Y0,H)],(.75,.75,.74))
for yy,H_ in((Y0,[(31.325,32.425),(89.075,90.175)]),(Y1,[(57.45,58.55),(99.6875,100.8125)])):
    x=X0
    for a_,b_ in H_+[(X1,X1)]:
        prox('w',[(x,yy,0),(a_,yy,0),(a_,yy,H),(x,yy,H)],(.68,.68,.68))
        if b_>a_: prox('w',[(a_,yy,2.15),(b_,yy,2.15),(b_,yy,H),(a_,yy,H)],(.72,.72,.72))
        x=b_
for ya,yb,za,zb in((Y0,8.4,0,H),(10.475,Y1,0,H),(8.4,10.475,2.15,H)): prox('w',[(X1,ya,za),(X1,yb,za),(X1,yb,zb),(X1,ya,zb)],(.68,.68,.68))
prox('w',[(X0,Y0,0),(X0,Y1,0),(X0,Y1,H),(X0,Y0,H)],(.68,.68,.68))
prox('w',[(99.6,13.02,0),(100.9,13.02,0),(100.9,13.02,2.3),(99.6,13.02,2.3)],(.3,.3,.3));prox('p',[(46.45,12.75,0),(46.45,12.325,0),(47.18,12.325,0),(47.18,12.75,0),(46.45,12.75,H),(46.45,12.325,H),(47.18,12.325,H),(47.18,12.75,H)],(.7,.7,.7),[(0,1,5,4),(1,2,6,5),(2,3,7,6)])
img=bpy.data.images.get('X_bake')
if img: bpy.data.images.remove(img)
img=bpy.data.images.new('X_bake',SIZE,SIZE,float_buffer=True,alpha=False);dm=bpy.data.images.new('X_dummy',8,8);_m={}
def mk(m):
    if m not in _m: _m[m]=material(m,img)
    return _m[m]
_l={}
def ml(m):
    if m not in _l: b=mk(m).copy() if m in Q_.F else material(m,dm);[setattr(n,'image',dm) for n in b.node_tree.nodes if n.type=='TEX_IMAGE' and n.image==img];_l[m]=b
    return _l[m]
ob=mesh('X_all',Q_,R_,mk,S.collection)
for i,(k,x,y,g) in enumerate(OF.DOORS(('w1','w2','cl','tr'),0)):
    l=OF.LEAF[k]
    if not hasattr(l,'Z'): l.pack(256)
    o=mesh('X_l%d'%i,l,l.out(),ml,S.collection);o.location=(x,y,0);o.rotation_euler=(0,0,math.radians(g if k!='st' else g-60));
def save(a,fn,mx):
    im=bpy.data.images.new('X_t',a.shape[1],a.shape[0]);b=np.ones((*a.shape[:2],4),np.float32);b[...,:3]=np.sqrt(np.clip(a/mx,0,1));im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(b.ravel());im.filepath_raw=OUT+fn;im.file_format='PNG';im.save();bpy.data.images.remove(im)
def dobake(k,mx):
    t=time.time();mode(k);c.samples=SPP
    for x in S.objects: x.select_set(False)
    bpy.context.view_layer.objects.active=ob;ob.select_set(True);r=S.render.bake;r.use_pass_direct=r.use_pass_indirect=True;r.use_pass_color=False;r.target='IMAGE_TEXTURES'
    ob.data.uv_layers.active=ob.data.uv_layers['lm'];bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=3,margin_type='EXTEND',use_clear=True);b=np.empty(SIZE*SIZE*4,np.float32);img.pixels.foreach_get(b);b=b.reshape(SIZE,SIZE,4)[...,:3];save(b,k+'.png',mx);LOG[k]=[round(time.time()-t,1),mx]+[round(float(v),3) for v in np.percentile(b.max(2)[b.max(2)>0],[1,10,25,50,75,90,99])]
def pano():
    t=time.time();mode('all');S.render.resolution_x=1024;S.render.resolution_y=512;S.render.resolution_percentage=100;c.samples=max(64,SPP//4);c.use_denoising=True;cd=bpy.data.cameras.new('X_p');cd.type='PANO';cd.panorama_type='EQUIRECTANGULAR';co=bpy.data.objects.new('X_p',cd);S.collection.objects.link(co);S.camera=co;cd.clip_start=.02
    mats=[m.name[3:] for m in ob.data.materials]
    for i,m in enumerate(mats): ob.data.materials[i]=material(m)
    for n,p in(('w1',(29.2,4.6,1.45)),('w2',(87.6,4.6,1.45)),('cl',(56.2,15.4,1.5)),('tr',(119.0,14.6,1.5)),('co',(101.0,10.0,1.5))):
        co.location=p;co.rotation_euler=(math.pi/2,0,0);S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.filepath=OUT+'pano_'+n+'.exr';bpy.ops.render.render(write_still=True,scene=S.name)
    LOG['pano']=round(time.time()-t,1)
STEPS=[lambda:dobake('led',8.),lambda:dobake('win',8.),pano]
def tick():
    try: STEPS.pop(0)();LOG['left']=len(STEPS)
    except Exception: LOG['e']=traceback.format_exc()[-1500:];STEPS.clear()
    if not STEPS: LOG['done']=1
    json.dump(LOG,open(OUT+'log.json','w'));return .5 if STEPS else None
if globals().get('NOW'):
    while STEPS: tick()
else: bpy.app.timers.register(tick,first_interval=1)

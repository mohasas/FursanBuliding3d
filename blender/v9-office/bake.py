# خبز إضاءة الجناح على كرت الشاشة: لمبات السقف لحال، والشباك (سماء وشمس) لحال، ثم بانوراما انعكاس لكل غرفة
import bpy,math,json,time,traceback,numpy as np
from mathutils import Vector as V
OUT=globals().get('OUT') or HERE+'/out/';os_=__import__('os');os_.makedirs(OUT,exist_ok=True);SPP=globals().get('SPP',1024);LOG={}
SCN=bpy.data.scenes.get('OF_Bake')
if SCN: bpy.data.scenes.remove(SCN)
SCN=bpy.data.scenes.new('OF_Bake');bpy.context.window.scene=SCN
exec(compile(open(HERE+'/bl.py',encoding='utf8').read(),'bl','exec'),globals())
S=SCN;S.render.engine='CYCLES';c=S.cycles;c.use_adaptive_sampling=False;c.max_bounces=8;c.diffuse_bounces=7;c.glossy_bounces=2;c.transparent_max_bounces=12;c.sample_clamp_indirect=4;c.device=globals().get('DEV','GPU')
w=bpy.data.worlds.get('OFW') or bpy.data.worlds.new('OFW');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def put(ob):
    for q in list(ob.users_collection): q.objects.unlink(ob)
    S.collection.objects.link(ob)
def lamp(t,n,loc,**k):
    l=bpy.data.lights.new('OF_'+n,t)
    for a,b in k.items(): setattr(l,a,b)
    o=bpy.data.objects.new('OF_'+n,l);S.collection.objects.link(o);o.location=loc;return o
LED=[lamp('AREA','led',(x,y,z-.004),energy=30,size=.565,color=(1,.985,.955)) for x,y,z in OF.LAMP]
sun=lamp('SUN','sun',(0,0,9),energy=9,angle=.012,color=(1,.84,.60));e,a=math.radians(24),math.radians(125);d=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)));sun.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def mode(k): [setattr(o,'hide_render',k!='led') for o in LED];sun.hide_render=k!='win';bg.inputs[0].default_value=(.72,.84,1,1);bg.inputs[1].default_value=1.6 if k=='win' else 0
# حاجز مكان باب الممر
me=bpy.data.meshes.new('OF_blk');me.from_pydata([(.5,7.46,-.1),(2,7.46,-.1),(2,7.46,2.4),(.5,7.46,2.4)],[],[(0,1,2,3)]);bo=bpy.data.objects.new('OF_blk',me);S.collection.objects.link(bo)
img=bpy.data.images.new('OF_bake',SIZE,SIZE,float_buffer=True,alpha=False);dm=bpy.data.images.new('OF_dummy',8,8)
ob=mesh('OF_suiteB',Q_,R_,lambda m:material(m,img),S.collection)
for k,p,a_ in(('gsup',(5.72,OF.GY1-.007,0),-90),('gmtg',(13.067,OF.MY1-.005,0),-90)):
    l=OF.LEAF[k];l.pack(256);o=mesh('OF_B'+k,l,l.out(),lambda m:material(m+'',dm) if m not in Q_.F else bpy.data.materials['OFB_'+m],S.collection);o.location=p;o.rotation_euler=(0,0,math.radians(a_))
def save(a,fn,mx):
    im=bpy.data.images.new('OF_t',a.shape[1],a.shape[0]);b=np.ones((*a.shape[:2],4),np.float32);b[...,:3]=np.sqrt(np.clip(a/mx,0,1));im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(b.ravel());im.filepath_raw=OUT+fn;im.file_format='PNG';im.save();bpy.data.images.remove(im)
def dobake(k,mx):
    t=time.time();mode(k);c.samples=SPP
    for x in S.objects: x.select_set(False)
    bpy.context.view_layer.objects.active=ob;ob.select_set(True);r=S.render.bake;r.use_pass_direct=r.use_pass_indirect=True;r.use_pass_color=False;r.target='IMAGE_TEXTURES'
    ob.data.uv_layers.active=ob.data.uv_layers['lm'];bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=3,margin_type='EXTEND',use_clear=True);b=np.empty(SIZE*SIZE*4,np.float32);img.pixels.foreach_get(b);b=b.reshape(SIZE,SIZE,4)[...,:3];save(b,k+'.png',mx);LOG[k]=[round(time.time()-t,1),mx]+[round(float(v),3) for v in np.percentile(b.max(2)[b.max(2)>0],[1,10,25,50,75,90,99])]
def pano():
    t=time.time();mode('led');sun.hide_render=False;bg.inputs[1].default_value=1.6;S.render.resolution_x=1024;S.render.resolution_y=512;S.render.resolution_percentage=100;c.samples=max(64,SPP//4);c.use_denoising=True;cd=bpy.data.cameras.new('OF_p');cd.type='PANO';cd.panorama_type='EQUIRECTANGULAR';co=bpy.data.objects.new('OF_p',cd);S.collection.objects.link(co);S.camera=co;cd.clip_start=.02
    for i,m in enumerate(ob.data.materials): ob.data.materials[i]=material(m.name[4:])
    for n,p in(('sec',(2.3,4.6,1.5)),('sup',(9.2,4.75,1.5)),('mtg',(17.0,3.45,1.6))):
        co.location=p;co.rotation_euler=(math.pi/2,0,0);S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.filepath=OUT+'pano_'+n+'.exr';bpy.ops.render.render(write_still=True,scene=S.name)
    LOG['pano']=round(time.time()-t,1)
STEPS=[lambda:dobake('led',8.),lambda:dobake('win',8.),pano]
def tick():
    try:
        STEPS.pop(0)();LOG['left']=len(STEPS)
    except Exception: LOG['e']=traceback.format_exc()[-1500:];STEPS.clear()
    if not STEPS: LOG['done']=1
    json.dump(LOG,open(OUT+'log.json','w'));return .5 if STEPS else None
if globals().get('NOW'):
    while STEPS: tick()
else: bpy.app.timers.register(tick,first_interval=1)

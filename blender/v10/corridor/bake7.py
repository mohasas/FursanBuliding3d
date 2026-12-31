import bpy,math,time,json
import numpy as np
from mathutils import Vector as V
OUT='D:/Downloads/Fursan_School/v10/z/web_data/';S=bpy.data.scenes['Fursan_V2'];bpy.context.window.scene=S;log={}
S.render.engine='CYCLES';c=S.cycles;c.device='GPU';c.max_bounces=7;c.diffuse_bounces=5;c.transmission_bounces=6;c.use_adaptive_sampling=False;c.sample_clamp_indirect=6
gnd=bpy.data.objects.get('FV_ground')
hid=('FV_Building','FV_Tents','FV_Courts','FV_Site','FV_Grass')
state={o.name:o.hide_render for o in S.objects}
# نسخة من القطع الصغيرة تبقى لتحجب الضوء: نخفي الأوجه الكبيرة فقط
sm=bpy.data.objects.get('FV_smallocc')
if sm: bpy.data.objects.remove(sm)
vs,fs,mi,names=[],[],[],[]
for k,Lx in g_small.items():
    if k in('net','netw','glassA','glassB') and k!='glassA': pass
    names.append(k)
    for co,n in Lx: b=len(vs);vs+=[tuple(x) for x in co];fs.append(tuple(range(b,b+len(co))));mi.append(len(names)-1)
me=bpy.data.meshes.new('FV_smallocc');me.from_pydata(vs,[],fs);me.polygons.foreach_set('material_index',mi)
for k in names: me.materials.append(bpy.data.materials['FV_'+k])
sm=bpy.data.objects.new('FV_smallocc',me);sm['fv']=1;S.collection.objects.link(sm)
for o in S.objects: o.hide_render=not(o.name in('FV_LMA','FV_LMB','FV_smallocc','FV_ground') or o.data and o.data.name=='FV_AC')
w=bpy.data.worlds.get('FV_World');bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');skl=[(l.from_socket) for l in bg.inputs[0].links]
for l in list(bg.inputs[0].links): w.node_tree.links.remove(l)
LED=next(n for n in bpy.data.materials['FV_led'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'];LED.default_value=0
SKIP=globals().get('SKIPAB',0)   # إضاءة الخارج ما تغيرت: لا نعيد خبزها
def bake(tag,sp,passes):
    if SKIP: return np.ones((8,8,3),np.float32)
    lo=bpy.data.objects['FV_LM'+tag];img=bpy.data.images['FV_bake'+tag];c.samples=sp;bpy.context.view_layer.objects.active=lo
    for x in S.objects: x.select_set(x==lo)
    r=S.render.bake;r.use_pass_direct='DIRECT' in passes;r.use_pass_indirect='INDIRECT' in passes;r.use_pass_color=False;r.margin=6;r.margin_type='EXTEND';r.use_clear=True;t=time.time()
    bpy.ops.object.bake(type='DIFFUSE',pass_filter=passes,margin=6,use_clear=True);a=np.empty(4096*4096*4,np.float32);img.pixels.foreach_get(a);log[tag+str(sorted(passes))+str(sp)+str(len(log))]=round(time.time()-t,1);return a.reshape(4096,4096,4)[::-1,:,:3].copy()
def save(a,fn):
    if SKIP and fn in('dayA.png','dayB.png','nightA.png','nightB.png'): return
    im=bpy.data.images.new('FV_tmp',a.shape[1],a.shape[0]);b=np.ones((*a.shape[:2],4),np.float32);b[...,:3]=a[::-1];im.pixels.foreach_set(b.ravel());im.filepath_raw=OUT+fn;im.file_format='PNG';im.save();bpy.data.images.remove(im)
def lamp(t,name,**k): l=bpy.data.lights.new('FV_'+name,t);[setattr(l,a,b) for a,b in k.items()];o=bpy.data.objects.new('FV_'+name,l);o['fv']=1;o['bl']=1;S.collection.objects.link(o);return o
for o in [o for o in S.objects if o.get('bl')]: bpy.data.objects.remove(o)
def inside():   # لمبات المقصف
    for x,y in CLM: o=lamp('AREA','cl',energy=20,size=.55,color=(1,.97,.92));o.location=(x,y,2.92)
# نهار: قبة السماء + الارتداد غير المباشر للشمس
sun=lamp('SUN','sun',energy=7.5,angle=.01,color=(1,.95,.86));e,a_=math.radians(50),math.radians(150);d=V((math.sin(a_)*math.cos(e),math.cos(a_)*math.cos(e),math.sin(e)));sun.rotation_euler=d.to_track_quat('Z','Y').to_euler()
for tag in 'AB':
    bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=1;sun.hide_render=True;sky=bake(tag,160,{'DIRECT','INDIRECT'});bg.inputs[1].default_value=0;sun.hide_render=False;si=bake(tag,320,{'INDIRECT'});day=sky+si
    if tag=='B':
        sun.hide_render=True;inside();day=day+bake(tag,256,{'DIRECT','INDIRECT'})
        for o in [o for o in S.objects if o.get('bl') and o.name.startswith('FV_cl')]: bpy.data.objects.remove(o)
    log['pct'+tag]=[[round(float(x),3) for x in np.percentile(q[...,1][sky[...,1]>0],[1,10,50,90,99])] for q in(sky,si)];save(np.sqrt(np.clip(day/2.0,0,1)),'day%s.png'%tag);json.dump(log,open(OUT+'bake_log.json','w'))
sun.hide_render=True
# ليل
bg.inputs[0].default_value=(.35,.45,.9,1);bg.inputs[1].default_value=.012;W=106;LP=[]
def sp(x,y,z,tx,ty,tz,en,col=(1,.82,.58),ang=70,r=.1,vis=1):
    o=lamp('SPOT','nl',energy=en,color=col,spot_size=math.radians(ang),spot_blend=.9,shadow_soft_size=r);o.location=(x,y,z);o.rotation_euler=(V((tx,ty,tz))-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
    if vis: LP.append([round(q,2) for q in(x,y,z)]+[vis])
for x in(6.3,10.9,16.2,21.6,25.3,57.7,62.3,67.4,71.8,80.7,84.4,89.7,95.3,99.8): sp(x,-1.1,.2,x,.25,14,950,ang=62)
for x in(34.3,38.4,43.6,48.3): sp(x,-.75,.2,x,.25,14,950,ang=66)
for x,ws in((29.8,(.22,.78)),(53,(.22,.78)),(76.2,(.22,.78))):
    pw=5.2 if x==53 else 3.6
    for q in ws: sp(x-pw/2+pw*q,3.65,3.85,x-pw/2+pw*q,3.65,0,170,(1,.9,.74),140,vis=2)
    sp(x,-.5,.95,x,1.95,15,750,(1,.76,.52),70)
for m in(0,1):
    X=(lambda v:W-v) if m else (lambda v:v)
    sp(X(2.3),-1.6,.2,X(2.3),1.2,13,1100,(1,.80,.6),60);sp(X(2.9),-.9,.2,X(2.9),1.5,3.5,160,(1,.85,.65),90)
    for y in(12,16.5,22.4,28.4,33,37.6,42.5): sp(X(-1.5),y,.2+(0 if m else HW(y)),X(-.1),y,13,650,(1,.84,.62),55)
    for u in(4.4,12.4,21.2): sp(X(15.5+u),15.75,7.6,X(15.5+u),24,0,650,(1,.95,.86),125,.2,2)
    for v in(3,13,22.5): sp(X(15.75),15.5+v,7.6,X(24),15.5+v,0,650,(1,.95,.86),125,.2,2)
    for v in(5.6,): sp(X(44.75),15.5+v,7.6,X(36),15.5+v,0,600,(1,.95,.86),125,.2,2)
for x in(46.4,54.5,58.6): sp(x,30.75,7.6,x,37,0,600,(1,.95,.86),125,.2,2)
for x in(48.2,53,57.2): sp(x,29.4,3.34,x,29.4,0,150,(1,.9,.74),140,vis=2)
for q in STL_: sp(q[0],q[1],q[2]-.05,q[0],q[1],0,1500,(1,.86,.64),135,.2,2)
for q in CANT_: sp(q[0],q[1],q[2],q[0]-.01,q[1],q[2]-3,90,(1,.92,.78),130,.1,0)
for (x,y) in((22.85,36.7),(37.6,36.7),(53,36.7),(68.4,36.7),(83.15,36.7),(22.85,22.7),(37.6,22.7),(68.4,22.7),(83.15,22.7)): sp(x+.5,y+.5,9.6,x+.2,y+.2,20,900,(1,.86,.66),135,.25,0)
for x in(35.5,39,42.6,46): sp(x,-3.0,.3,x,-1.2,1.9,55,(1,.95,.88),85,vis=1)
inside()
for tag in 'AB':
    n=bake(tag,320,{'DIRECT','INDIRECT'});log['npct'+tag]=[round(float(x),3) for x in np.percentile(n.max(2)[n.max(2)>0],[1,10,50,90,99,99.8])];save(np.sqrt(np.clip(n/6.0,0,1)),'night%s.png'%tag);json.dump(log,open(OUT+'bake_log.json','w'))
# ================= خبز الداخل =================
for o in [o for o in S.objects if o.get('bl')]: bpy.data.objects.remove(o)
for n in('FV_smallocc',): bpy.data.objects[n].hide_render=True
_z=np.load('D:/Downloads/Fursan_School/v10/z/prox.npz');_me=bpy.data.meshes.new('FV_px10');_me.from_pydata(_z['p'].tolist(),[],_z['t'].tolist());_o=bpy.data.objects.new('FV_px10',_me);_o['fv']=1;_o['bl']=2;_me.materials.append(bpy.data.materials['FV_white']);S.collection.objects.link(_o)
CLO=[]
for i,d_ in enumerate(DOORS):
    o=bpy.data.objects.new('FV_Dc%d'%i,bpy.data.objects['FV_Leaf_'+d_['k']].data);o['fv']=1;o['bl']=2;o.location=d_['p'];o.rotation_euler=(0,0,d_['o'] if d_['k']=='mah' else d_['c']);S.collection.objects.link(o);CLO.append(o)
def ilamps(on):
    for o in S.objects:
        if o.name.startswith('FV_il'): o.hide_render=not on
def occD():
    x0,x1,y0,y1,z0,z1=-1,107,1.28,46,-.55,4.05;P=[[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],[(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)],[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]]
    for a,b,c_,d_ in((x0,.36,z0,z1),(5.46,100.56,z0,z1),(105.6,x1,z0,z1),(.36,5.46,2.95,z1),(100.56,105.6,2.95,z1),(.36,5.46,z0,.03),(100.56,105.6,z0,.03)): P.append([(a,y0,c_),(b,y0,c_),(b,y0,d_),(a,y0,d_)])
    me=bpy.data.meshes.new('FV_occD');me.from_pydata([p for f in P for p in f],[],[tuple(range(4*i,4*i+4)) for i in range(len(P))]);o=bpy.data.objects.new('FV_occD',me);o['fv']=1;o['bl']=3;me.materials.append(bpy.data.materials['FV_white']);S.collection.objects.link(o)
occD()
def vis7(z):
    for o in S.objects:
        if not o.name.startswith('FV_il'): o.hide_render=not(o.name in('FV_LM'+z,'FV_VC'+z)+(('FV_LMA','FV_LMB') if z=='C' else ('FV_occD',)) or o.get('bl')==2)
def bake7(z,sp,what='lm'):
    r=S.render.bake;r.use_pass_direct=True;r.use_pass_indirect=True;r.use_pass_color=False;c.samples=sp;t=time.time();ob=bpy.data.objects[('FV_LM' if what=='lm' else 'FV_VC')+z]
    for x in S.objects: x.select_set(False)
    bpy.context.view_layer.objects.active=ob;ob.select_set(True)
    if what=='lm':
        img=bpy.data.images['FV_bake'+z];r.target='IMAGE_TEXTURES';bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=6,use_clear=True);a=np.empty(4096*4096*4,np.float32);img.pixels.foreach_get(a);out=a.reshape(4096,4096,4)[::-1,:,:3].copy()
    else:
        r.target='VERTEX_COLORS';bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});ca=ob.data.color_attributes['ao'];a=np.empty(len(ca.data)*4,np.float32);ca.data.foreach_get('color',a);out=a.reshape(-1,4)[:,:3].copy();r.target='IMAGE_TEXTURES'
    log[what+z+str(len(log))]=[round(time.time()-t,1)]+[round(float(v),3) for v in np.percentile(out[...,1][out.max(-1)>0],[5,25,50,75,95])];json.dump(log,open(OUT+'bake_log.json','w'));return out
c.max_bounces=8;c.diffuse_bounces=6;c.use_light_tree=True;c.sample_clamp_indirect=4
for l in bpy.data.lights:
    if l.name.startswith('FV_il'): l['e0']=l.get('e0',l.energy)
bg.inputs[0].default_value=(.75,.86,1,1);bg.inputs[1].default_value=.55;sun=lamp('SUN','sun',energy=5.0,angle=.012,color=(1,.93,.80));sun.rotation_euler=d.to_track_quat('Z','Y').to_euler();VC={}
for z in globals().get('ZS','CD'):
    for l in bpy.data.lights:
        if l.name.startswith('FV_il'): l.energy=l['e0']*INK[z]
    vis7(z);ilamps(True);sun.hide_render=False;bg.inputs[1].default_value=.55;a_=bake7(z,SP7);save(np.sqrt(np.clip(a_/2.0,0,1)),'day%s.png'%z);v1=bake7(z,SP7*3,'vc');v2=None
    if z=='C': bg.inputs[1].default_value=.004;sun.hide_render=True;a_=bake7(z,SP7);save(np.sqrt(np.clip(a_/2.0,0,1)),'nightC.png');v2=bake7(z,SP7*3,'vc')
    log['pack'+z]=packvc(z,v1,v2)
for o in [o for o in S.objects if o.get('bl')]: bpy.data.objects.remove(o)
for l in bpy.data.lights:
    if l.name.startswith('FV_il'): l.energy=l['e0']
ilamps(True)
# إرجاع المشهد كما كان
for o in [o for o in S.objects if o.get('bl')]: bpy.data.objects.remove(o)
for n in('FV_smallocc','FV_LMA','FV_LMB','FV_LMC','FV_LMD','FV_VCC','FV_VCD'):
    o=bpy.data.objects.get(n)
    if o: o.hide_render=True;o.hide_viewport=True
for o in S.objects:
    if o.name in state and not o.name.startswith(('FV_LM','FV_VC')) and o.name!='FV_smallocc': o.hide_render=state[o.name]
for q in skl: w.node_tree.links.new(q,bg.inputs[0])

LED.default_value=5

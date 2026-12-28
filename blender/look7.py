import bpy,math,time
from mathutils import Vector as V
S=bpy.data.scenes['Fursan_V2'];bpy.context.window.scene=S
OUT='D:/Downloads/Fursan_School/v7/renders/'
c=bpy.data.collections.get('FV_Cams') or bpy.data.collections.new('FV_Cams')
if c.name not in S.collection.children: S.collection.children.link(c)
def cam(n,loc,tgt,lens):
    o=bpy.data.objects.get('FV_'+n)
    if not o: cd=bpy.data.cameras.new('FV_'+n);o=bpy.data.objects.new('FV_'+n,cd);o['fv']=1;c.objects.link(o)
    o.data.lens=lens;o.data.clip_end=90000;o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
cam('A1_corner',(-24,-40,30),(17,6,9.0),28);cam('A2_front',(53,-120,34),(53,6,8.5),38);cam('A3_top',(53,18,165),(53,18.01,0),40)
cam('B1_grass',(17.4,17.0,1.7),(36,33,3.6),17);cam('B2_strip',(17.6,40.4,6.5),(50,33.5,1.0),19);cam('B3_east',(66,38,1.65),(90,33,3.4),17);cam('B4_net',(19,26,2.6),(46,33,5.2),20)
cam('C1_sign',(36.0,-9.6,1.7),(46.5,1,3.4),24);cam('C2_entr',(53,-9.0,1.75),(53,3,3.0),24);cam('C3_street',(-13,-25,2.0),(20,3,10),20);cam('C4_north',(120,100,52),(56,22,6),32);cam('C5_window',(41,-16,11),(41,0,9.5),40)
cam('D1_ramp',(-34,-22,15),(-2,30,6),26);cam('D2_stairs',(22.5,27.6,1.65),(15.9,37.5,2.9),20);cam('E1_tower',(-6,-17,2),(7,4,9.5),26);cam('E2_under',(16.6,42.4,1.7),(34,30,2.6),20);cam('D3_sec',(33.5,28.4,1.7),(29.0,15.5,2.2),20);cam('D4_mid',(50.5,33.0,1.7),(47.6,43.5,2.2),22);cam('D5_cant',(53,41.6,1.65),(53.6,28,2.6),17);cam('D6_recess',(45.4,31.4,1.65),(60,29.4,1.9),17);cam('D7_north',(-24,66,16),(24,44,4),28);cam('D8_gate',(9.5,52.5,7.6),(18,43.8,6.3),30);cam('D9_flags',(-9,-13,3.2),(-1,0,5.6),26)
cam('P1',(-3.5,-13.5,1.6),(5.5,1,8.6),19);cam('P2',(-21,-11,1.7),(-1,16,9.5),20);cam('P3',(-14.5,30,5.4),(-1,40,9.5),20);cam('P4',(8,57.5,6.2),(18,44,7.6),19);cam('P5',(66,57,2.6),(52,44,6.4),20);cam('P6',(124,40,1.7),(106,18,10),19);cam('K1',(55.75,23.75,1.6),(59.8,20.2,1.05),17);cam('K2',(60.0,19.9,1.62),(56.2,23.6,1.1),17);cam('K3',(45.95,22.25,1.62),(48.6,27.3,1.1),17);cam('K4',(46.4,26.8,1.65),(49.9,22.1,1.0),17);cam('K5',(53.6,20.6,1.6),(52.3,27.7,1.3),17);cam('K6',(52.5,27.2,1.6),(55.0,21.6,1.25),17);cam('K7',(53,32.6,1.6),(53,27.5,1.35),24);cam('K8',(64.6,24.6,1.6),(61,22.9,1.6),24);cam('K9',(35.6,31.2,1.65),(45.0,25.6,1.7),20);cam('K10',(89,17.4,1.65),(70,21,3.0),17);cam('Q1',(-9,-17,1.8),(9,2,8.8),20);cam('P7',(112,-12,1.7),(99,3,6),19);cam('P8',(76,-13.5,1.6),(75.5,2,7.5),19);cam('P9',(41,-21,1.7),(41,0,8.3),21);cam('P10',(18,-13,1.7),(12,0,8),19)
w=bpy.data.worlds.get('FV_World') or bpy.data.worlds.new('FV_World');S.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear()
sk=nt.nodes.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=True;bg=nt.nodes.new('ShaderNodeBackground');ow=nt.nodes.new('ShaderNodeOutputWorld');nt.links.new(sk.outputs[0],bg.inputs[0]);nt.links.new(bg.outputs[0],ow.inputs[0])
if not bpy.data.objects.get('FV_ground'):
    me=bpy.data.meshes.new('FV_ground');R=40000;me.from_pydata([(-R,-R,-.6),(R,-R,-.6),(R,R,-.6),(-R,R,-.6),(.2,1.6,-.6),(105.8,1.6,-.6),(105.8,44.8,-.6),(.2,44.8,-.6)],[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);o=bpy.data.objects.new('FV_ground',me);o['fv']=1;c.objects.link(o);m=bpy.data.materials.new('FV_gnd');m.use_nodes=True;p=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');p.inputs['Base Color'].default_value=(.52,.49,.45,1);p.inputs['Roughness'].default_value=.9;me.materials.append(m)
S.render.engine='CYCLES';cy=S.cycles;pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.get_devices()
cy.device='GPU';cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_use_gpu=True;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=8;cy.sample_clamp_indirect=8
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='PNG';S.render.use_persistent_data=True
MODES={'day':(50,150,.085,1.0),'noon':(62,190,.085,1.0),'golden':(13,222,.17,2.2),'dusk':(-2,70,1.5,1.8)}
def light(m):
    e,a,s,ae=MODES[m];sk.sun_elevation=math.radians(e);sk.sun_rotation=math.radians(a);bg.inputs[1].default_value=s;sk.aerosol_density=ae;sk.sun_disc=m!='dusk'
def R(cn,mode,name,wd,h,sp,ex=0):
    light(mode);S.camera=bpy.data.objects['FV_'+cn];S.render.resolution_x=wd;S.render.resolution_y=h;S.render.resolution_percentage=100;cy.samples=sp;S.view_settings.exposure=ex-.45;S.render.filepath=OUT+name;t=time.time();bpy.ops.render.render(write_still=True,scene=S.name);return round(time.time()-t,1)

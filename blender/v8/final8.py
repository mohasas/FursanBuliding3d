# الملف النهائي V8: بناء، توسيع 1.25، حفظ blend، ثم رندرات
import bpy,json,traceback,math,time
from mathutils import Vector as V,Matrix
d='D:/Downloads/Fursan_School/v8/'
exec(compile(open(d+'build7.py',encoding='utf8').read(),'build7','exec'),{'__name__':'a'})
for o in list(bpy.data.objects):
    if o.name.startswith(('FV_smallocc','FV_LM','FV_VC','FV_occD')) or o.name=='vt': bpy.data.objects.remove(o)
g={'__name__':'l'};exec(compile(open(d+'look7.py',encoding='utf8').read(),'l','exec'),g);S=g['S'];S.name='Fursan_V2'
KM=Matrix.Diagonal((1.25,1.25,1,1));bpy.context.view_layer.update()
for o in list(S.objects):
    if o.type=='CAMERA': bpy.data.objects.remove(o);continue
    if o.parent is None and o.name!='FV_ground': o.matrix_world=KM@o.matrix_world
S['k8']=1;bpy.context.view_layer.update()
D_=json.load(open(d+'web_data/status.json'))['doors'];GC=bpy.data.collections.get('FV_Garage') or bpy.data.collections.new('FV_Garage')
if GC.name not in S.collection.children: S.collection.children.link(GC)
def isD(o): 
    x,y=o.location.x/1.25,o.location.y/1.25
    return o.name.startswith('FV_InD') or o.name.startswith('FV_Dr') and D_[int(o.name[5:])]['zn']=='D' or o.name.startswith('FV_il') and (y>15.4 or x<5.5 or x>100.5 or (68<x<84.9 or 29<x<40.4) and y>10.35)
GO=[o for o in S.objects if isD(o)];IN=[o for o in S.objects if o not in GO and o.name.startswith(('FV_InC','FV_Dr','FV_il'))];OUT=[o for o in S.objects if o not in GO and o not in IN and o.type in('MESH','CURVE') and o.name!='FV_ground']
for o in GO:
    GC.objects.link(o)
    for c in list(o.users_collection):
        if c!=GC: c.objects.unlink(o)
def show(m):   # out خارج وممرات، in ممرات، gar الكراج، door الممر مع الكراج
    for o in OUT: o.hide_render=m in('gar','door')
    for o in GO: o.hide_render=m not in('gar','door','ramp')
    for o in IN: o.hide_render=m=='gar'
def cam(n,a,b,lens):
    o=bpy.data.objects.get('FV_'+n) or bpy.data.objects.new('FV_'+n,bpy.data.cameras.new('FV_'+n));a,b=KM@V(a),KM@V(b)
    if o.name not in S.collection.objects: S.collection.objects.link(o)
    o.data.lens=lens;o.data.clip_start=.03;o.data.clip_end=90000;o.location=a;o.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler()
z=2.36
CM=[('01_corner',(-24,-40,30),(17,6,9),28,'out','day',0),('02_front',(53,-104,20),(53,6,9.5),36,'out','day',0),('03_garage_entrance',(4.2,-11,1.6),(2.6,4,3.4),20,'ramp','day',0),('04_primary_entrance',(76.1,-9,1.6),(76.1,4,3.0),20,'out','day',0),('05_middle_entrance',(53,-10,1.6),(53,4,3.2),20,'out','day',0),('06_street',(-13,-18,1.8),(24,3,8),20,'out','golden',0),
 ('07_secondary_reception',(33.0,6.9,z),(26.6,9.0,1.7),17,'in','day',.25),('08_corridor',(36.6,8.15,z),(52,8.1,1.95),20,'in','day',.25),('09_middle_reception',(53,5.85,z),(53,10.2,2.05),16,'in','day',.25),('10_primary_reception',(79.6,6.7,z),(73.6,10,1.8),16,'door','day',.25),('11_primary_corridor',(80,6.9,z),(93,8.4,2.0),18,'in','day',.25),
 ('12_secretary',(80.5,5.3,z),(84.2,1.2,1.7),16,'in','day',.25),('13_supervisor',(85.7,4.5,z),(89.6,1.7,1.7),16,'in','day',.25),('14_meeting',(96.2,.8,z),(91.6,5.2,1.6),16,'in','day',.25),('15_finance',(19.4,2.0,z),(8,4.6,1.6),17,'in','day',.25),('16_admission_class',(58,4.3,z),(62.2,.8,1.4),16,'in','day',.25),('17_robot_lab',(10.2,6.9,z),(7.4,14.5,1.6),16,'in','day',.25),('18_training',(96.6,6.9,z),(98.6,14.6,1.6),16,'in','day',.25),('19_clinic',(48.4,10.8,z),(41.6,15,1.5),16,'in','day',.25),('20_gifted',(38.2,5.5,z),(34,1.0,1.6),16,'in','day',.25),('21_washroom',(25.6,5.3,z),(22.2,1.2,1.6),16,'in','day',.25),
 ('22_garage_from_ramp',(3.0,14.4,z),(8.2,32,1.95),19,'gar','day',1.0),('23_garage_from_secondary_door',(30.4,10.9,z),(34,25,1.9),17,'gar','day',1.0),('24_garage_aisle',(9.4,18.0,z),(42,22.6,1.9),20,'gar','day',1.0),('25_ramp_up',(2.9,2.6,1.75),(2.9,15,2.4),20,'gar','day',.6),('26_door_to_garage',(76.1,7.6,z),(76.1,14,2.1),20,'door','day',.35),
 ('27_theatre',(28.6,35.6,z),(48.7,40.6,1.8),17,'gar','day',1.2),('28_prayer_hall',(89.2,35.0,z),(98.7,44,1.9),17,'gar','day',1.0),('29_prayer_lobby',(85.6,35.0,z),(87.4,43,1.8),16,'gar','day',.8),('30_ablution',(82.7,34.9,z),(81.3,41.5,1.7),16,'gar','day',.5)]
L={};J=[c for c in CM[globals().get("FROM",0):] if not globals().get("ONLY") or c[0][:2] in ONLY]
def tk():
    try:
        if 'b' not in L:
            for n,a,b,l,m,t,e in CM: cam(n,a,b,l)
            show('out');[setattr(o,'hide_viewport',False) for o in S.objects];GC.hide_viewport=True;g['light']('day');S.camera=bpy.data.objects['FV_01_corner'];S.view_settings.exposure=-.45;[i.pack() for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file and i.users]
            bpy.data.libraries.write(d+'Fursan_School_V8.blend',{S},compress=True,fake_user=False);L['b']=1
            GC.hide_viewport=False
        elif J: n,a,b,l,m,t,e=J.pop(0);show(m);L[n]=g['R'](n,t,n+'.png',2560,1440,160,e)
        else: show('out');S.camera=bpy.data.objects['FV_01_corner'];g['light']('day');S.view_settings.exposure=-.45;L['done']=1
    except Exception: L['e']=traceback.format_exc()[-900:]
    json.dump(L,open(d+'final.json','w'));return None if 'done' in L or 'e' in L else .4
bpy.app.timers.register(tk,first_interval=.4)

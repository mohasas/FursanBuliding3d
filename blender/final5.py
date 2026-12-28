import bpy,json,traceback
d='D:/Downloads/Fursan_School/v5/';g={'__name__':'l'}
for n in('FV_smallocc','FV_LMA','FV_LMB'):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o)
exec(compile(open(d+'look5.py',encoding='utf8').read(),'l','exec'),g)
g['cam']('A2_front',(53,-118,18),(53,6,10.5),36);g['cam']('B2_strip',(16.9,31.4,3.2),(60,37.6,3.8),20)
S=g['S'];S.name='Fursan_V2';J=[('K1','day','15_primary_kitchen.png',.35),('K2','day','16_primary_kitchen2.png',.35),('K5','day','17_primary_hall.png',.35),('K6','day','18_primary_hall2.png',.35),('K3','day','26_middle_secondary.png',.35),('K4','day','27_middle_secondary2.png',.35),('K7','day','28_hall_door.png',1.3),('K9','day','29_corner_canteen.png',1.2),('K10','day','30_primary_court.png',1.0),('P2','day','19_west_side.png',0),('P3','day','20_west_doors.png',0),('P5','day','21_back_wall.png',.1),('P6','day','22_east_side.png',0),('P7','day','23_parking_entrance.png',0),('P8','day','24_primary_entrance.png',0),('P9','day','25_front_sign.png',0),('A1_corner','day','01_corner.png',0),('A2_front','golden','02_front_golden.png',-.25),('D1_ramp','day','03_ramp.png',0),('D7_north','day','04_back_street.png',0),('D2_stairs','noon','05_stairs_door.png',.9),('D3_sec','noon','06_secondary_sign.png',.9),('D4_mid','noon','07_middle_sign.png',.9),('D5_cant','noon','08_canteen.png',.9),('D6_recess','noon','09_recess.png',.9),('B2_strip','noon','10_courts.png',.9),('E1_tower','day','11_tower.png',0),('D8_gate','day','13_gate.png',.1),('E2_under','noon','14_under_balcony.png',.9),('C4_north','day','12_aerial.png',0)];L={}
from mathutils import Matrix
K=Matrix.Diagonal((108/106,46/45,1,1))   # المقاس المقاس من صورة القمر الصناعي: 108 × 46 م
for o in S.objects:
    if o.get('fv') and o.type not in('CAMERA',) and not o.get('k108') and o.name!='FV_ground' and not o.parent: o.matrix_world=K@o.matrix_world;o['k108']=1
def tk():
    try:
        if 'b' not in L:
            g['light']('day');S.camera=bpy.data.objects['FV_A1_corner'];S.view_settings.exposure=-.45;[i.pack() for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file and i.users];bpy.data.libraries.write(d+'Fursan_School_V5.blend',{S},compress=True,fake_user=False);L['b']=1
            for w in bpy.context.window_manager.windows:
                w.scene=S
                for a in w.screen.areas:
                    if a.type=='VIEW_3D': a.spaces[0].shading.type='MATERIAL';a.spaces[0].region_3d.view_perspective='CAMERA'
        elif J: c,m,f,e=J.pop(0);L[f]=g['R'](c,m,f,2560,1440,200,e)
        else: S.camera=bpy.data.objects['FV_A1_corner'];g['light']('day');S.view_settings.exposure=-.45;L['done']=1
    except Exception: L['e']=traceback.format_exc()[-900:]
    json.dump(L,open(d+'final.json','w'));return None if 'done' in L or 'e' in L else .4
bpy.app.timers.register(tk,first_interval=.4)

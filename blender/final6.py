import bpy
exec(compile(open('D:/Downloads/Fursan_School/v6/build6.py',encoding='utf8').read(),'build6','exec'),{'__name__':'a'})
import bpy,json,traceback
d='D:/Downloads/Fursan_School/v6/';g={'__name__':'l'}
for n in('FV_smallocc','FV_LMA','FV_LMB'):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o)
exec(compile(open(d+'look6.py',encoding='utf8').read(),'l','exec'),g)
g['cam']('A2_front',(53,-118,18),(53,6,10.5),36);S=g['S'];S.name='Fursan_V2';J=[('A1_corner','day','01_corner.png',0),('A2_front','golden','02_front_golden.png',-.25),('B1_grass','noon','03_grass.png',.9),('B2_strip','noon','04_from_stairs.png',.9),('D3_sec','noon','05_mural_secondary.png',.9),('D4_mid','noon','06_mural_middle.png',.9),('D5_cant','noon','07_middle_wing.png',.95),('D6_recess','noon','08_under_overhang.png',1.0),('B3_east','noon','09_primary_court.png',.9),('K10','noon','10_primary_south.png',.9),('K9','noon','11_canteen_window.png',.95),('D2_stairs','noon','12_stairs.png',.9),('D1_ramp','day','13_ramp.png',0),('D7_north','day','14_back_street.png',0),('C4_north','day','15_aerial.png',0),('E1_tower','day','16_tower.png',0),('P2','day','17_west_side.png',0),('P6','day','18_east_side.png',0),('P7','day','19_parking_entrance.png',0),('K1','day','20_primary_kitchen.png',.35),('K5','day','21_primary_hall.png',.35),('K3','day','22_middle_canteen.png',.35)];L={}
from mathutils import Matrix
K=Matrix.Diagonal((108/106,46/45,1,1))   # المقاس المقاس من صورة القمر الصناعي: 108 × 46 م
for o in S.objects:
    if o.get('fv') and not o.get('k108') and o.name!='FV_ground' and not o.parent: o.matrix_world=K@o.matrix_world;o['k108']=1
def tk():
    try:
        if 'b' not in L:
            g['light']('day');S.camera=bpy.data.objects['FV_A1_corner'];S.view_settings.exposure=-.45;[i.pack() for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file and i.users];bpy.data.libraries.write(d+'Fursan_School_V6.blend',{S},compress=True,fake_user=False);L['b']=1
            for w in bpy.context.window_manager.windows:
                w.scene=S
                for a in w.screen.areas:
                    if a.type=='VIEW_3D': a.spaces[0].shading.type='MATERIAL';a.spaces[0].region_3d.view_perspective='CAMERA'
        elif J: c,m,f,e=J.pop(0);L[f]=g['R'](c,m,f,2560,1440,200,e)
        else: S.camera=bpy.data.objects['FV_A1_corner'];g['light']('day');S.view_settings.exposure=-.45;L['done']=1
    except Exception: L['e']=traceback.format_exc()[-900:]
    json.dump(L,open(d+'final.json','w'));return None if 'done' in L or 'e' in L else .4
bpy.app.timers.register(tk,first_interval=.4)

import bpy
exec(compile(open('D:/Downloads/Fursan_School/v7/build7.py',encoding='utf8').read(),'build7','exec'),{'__name__':'a'})
import bpy,json,traceback
d='D:/Downloads/Fursan_School/v7/';g={'__name__':'l'}
for n in('FV_smallocc','FV_LMA','FV_LMB','FV_LMC','FV_LMD','FV_VCC','FV_VCD'):
    o=bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o)
exec(compile(open(d+'look7.py',encoding='utf8').read(),'l','exec'),g)
g['cam']('A2_front',(53,-118,18),(53,6,10.5),36);S=g['S'];S.name='Fursan_V2';CM=[('I1', (36, 8.6, 2.4), (52, 8, 1.9), 16, '02_corridor'), ('I2', (29.9, 2.6, 2.4), (29.9, 9, 1.7), 16, '03_secondary_gate'), ('I3', (53, 5.6, 2.4), (53, 10, 1.85), 15, '04_middle_reception'), ('I4', (95, 8.2, 2.4), (80, 8.6, 1.7), 16, '05_primary_corridor'), ('I5', (62.9, 5.5, 2.4), (65.3, 1, 1.4), 15, '06_supervisor_office'), ('I6', (72.2, 0.7, 2.4), (69, 6, 1.4), 15, '07_meeting_room'), ('I7', (84.6, 4.2, 2.4), (81.2, 1, 1.3), 15, '08_support_class'), ('I8', (44.3, 10.8, 2.4), (47, 15, 1.4), 15, '09_clinic'), ('I9', (13.6, 11.2, 2.4), (8, 14.2, 1.3), 15, '10_robot_lab'), ('I10', (66.2, 10.7, 2.4), (66, 14, 3.4), 14, '11_stairs'), ('I11', (91.35, 8.6, 2.4), (91.35, 12, 2.1), 17, '12_elevator'), ('I12', (98, 15.5, -2), (60, 17, -2.4), 15, '13_garage'), ('I13', (63.8, 35.4, -1.9), (84, 41, -2.4), 15, '14_theatre'), ('I14', (24.5, 33, -2), (12, 44, -2.2), 15, '15_prayer_hall'), ('I15', (13.3, 39.2, -2), (13.3, 44.4, -2.2), 18, '16_mihrab'), ('I16', (5, 21.5, -2), (9, 16, -2.7), 15, '17_ablution'), ('I17', (103, -3, 1.6), (103, 20, -1.6), 18, '18_garage_ramp'), ('I18', (97.6, 5.6, 2.4), (96.4, 0.5, 1.5), 15, '19_washroom')]
for n,a,b,l,f in CM: g['cam'](n,a,b,l)
J=[('A1_corner','day','01_corner.png',0)]+[(n,'day',f+'.png',.55 if n in('I12','I17') else .15) for n,a,b,l,f in CM];L={}
from mathutils import Matrix
K=Matrix.Diagonal((108/106,46/45,1,1))   # المقاس المقاس من صورة القمر الصناعي: 108 × 46 م
bpy.context.view_layer.update()
for o in S.objects:
    if o.get('fv') and not o.get('k108') and o.name!='FV_ground' and not o.parent: o.matrix_world=K@o.matrix_world;o['k108']=1
def tk():
    try:
        if 'b' not in L:
            g['light']('day');S.camera=bpy.data.objects['FV_A1_corner'];S.view_settings.exposure=-.45;[i.pack() for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file and i.users];bpy.data.libraries.write(d+'Fursan_School_V7.blend',{S},compress=True,fake_user=False);L['b']=1
            for w in bpy.context.window_manager.windows:
                w.scene=S
                for a in w.screen.areas:
                    if a.type=='VIEW_3D': a.spaces[0].shading.type='MATERIAL';a.spaces[0].region_3d.view_perspective='CAMERA'
        elif J: c,m,f,e=J.pop(0);L[f]=g['R'](c,m,f,2560,1440,200,e)
        else: S.camera=bpy.data.objects['FV_A1_corner'];g['light']('day');S.view_settings.exposure=-.45;L['done']=1
    except Exception: L['e']=traceback.format_exc()[-900:]
    json.dump(L,open(d+'final.json','w'));return None if 'done' in L or 'e' in L else .4
bpy.app.timers.register(tk,first_interval=.4)

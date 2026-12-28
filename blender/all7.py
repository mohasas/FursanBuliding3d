d='D:/Downloads/Fursan_School/v7/';import bpy,json,traceback
try:
    a={'__name__':'a'};exec(compile(open(d+'build7.py',encoding='utf8').read(),'build7','exec'),a)
    l={'__name__':'l'};exec(compile(open(d+'look7.py',encoding='utf8').read(),'look7','exec'),l)
    e={'__name__':'e'};exec(compile(open(d+'export7.py',encoding='utf8').read(),'export7','exec'),e)
    st={'info':e['info']};json.dump(st,open(d+'web_data/status0.json','w'))
    b={'__name__':'b','g_small':e['small'],'HW':a['hW'],'STL_':a['STL'],'CLM':a['CLM'],'DOORS':a['DOORS'],'packvc':e['packvc'],'INK':{'C':1.9,'D':2.5},'SP7':224,'SKIPAB':globals().get('SKIPAB',0),'CANT_':[tuple(F.p(u,.45,z-.75)) for F,u,z in a['CANT']]};exec(compile(open(d+'bake7.py',encoding='utf8').read(),'bake7','exec'),b)
    st.update(ok=1,log=b['log'],lights=b['LP'],steps=a['st'],flags=a['FLAGS'],stl=a['STL'],doors=a['DOORS'],ibx=a['IBX'],hf=a['HF'],stx=a['STX'],evx=a['EVX'],mats={k:[list(v[0]),v[1],v[2],v[3] if len(v)>3 else 0] for k,v in a['MI'].items()})
except Exception: st={'e':traceback.format_exc()[-1800:]}
json.dump(st,open(d+'web_data/status.json','w'))

if st.get('ok'):
    p_=d+'final7.py';exec(compile(open(p_,encoding='utf8').read(),p_,'exec'),{'__name__':'f'})

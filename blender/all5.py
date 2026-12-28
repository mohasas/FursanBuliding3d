d='D:/Downloads/Fursan_School/v5/';import bpy,json,traceback
try:
    a={'__name__':'a'};exec(compile(open(d+'build5.py',encoding='utf8').read(),'build5','exec'),a)
    l={'__name__':'l'};exec(compile(open(d+'look5.py',encoding='utf8').read(),'look5','exec'),l)
    e={'__name__':'e'};exec(compile(open(d+'export5.py',encoding='utf8').read(),'export5','exec'),e)
    st={'info':e['info']};json.dump(st,open(d+'web_data/status0.json','w'))
    b={'__name__':'b','g_small':e['small'],'HW':a['hW'],'STL_':a['STL'],'CLM':a['CLM'],'CANT_':[tuple(F.p(u,.45,z-.75)) for F,u,z in a['CANT']]};exec(compile(open(d+'bake5.py',encoding='utf8').read(),'bake5','exec'),b)
    st.update(ok=1,log=b['log'],lights=b['LP'],steps=a['st'],flags=a['FLAGS'],stl=a['STL'])
except Exception: st={'e':traceback.format_exc()[-1800:]}
json.dump(st,open(d+'web_data/status.json','w'))

if st.get('ok'):
    p_=d+'final5.py';exec(compile(open(p_,encoding='utf8').read(),p_,'exec'),{'__name__':'f'})

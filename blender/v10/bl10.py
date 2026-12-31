# بناء الجناح داخل Blender (نفس السكربت يشتغل هنا وعلى جهاز المستخدم)
import bpy,os,sys,math,numpy as np
HERE=globals().get('HERE') or os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
for m_ in('v10','ofl'): sys.modules.pop(m_,None)
import v10 as OF
Q_=OF.q;MAT=OF.M;OFF=globals().get('OFF',(0,0,0));SIZE=globals().get('SIZE',4096)
def tsize(m): s=MAT[m][3];return (s,s) if not isinstance(s,tuple) else s
def load(n):
    k='X_'+n;im=bpy.data.images.get(k)
    if not im: im=bpy.data.images.load(HERE+'/tex/%s.jpg'%n);im.name=k
    im.colorspace_settings.name='Non-Color' if n.endswith('_n') or n in('star','hol') else 'sRGB';return im
def material(m,bake=None):
    c,tex,nm,ts,ro,me,ns=MAT[m];k=('XB_' if bake else 'X_')+m;b=bpy.data.materials.get(k)
    if b: bpy.data.materials.remove(b)
    b=bpy.data.materials.new(k);b.use_nodes=True;nt=b.node_tree;N=nt.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');uv=N.new('ShaderNodeUVMap');uv.uv_map='uv';L=nt.links.new
    if tex and tex not in('star','hol'): t=N.new('ShaderNodeTexImage');t.image=load(tex);L(uv.outputs[0],t.inputs[0])
    if bake:
        d=N.new('ShaderNodeBsdfDiffuse')
        if tex and tex not in('star','hol'): L(t.outputs[0],d.inputs[0])
        else: cc=c or (.5,)*3;d.inputs[0].default_value=(*[min(.8,x*(.55 if me else 1)+(.05 if me else 0)) for x in cc],1)
        s=d
        if m=='led': s=N.new('ShaderNodeEmission');s.inputs[1].default_value=0
        if m in('glw','frs','gls','gl2','mnd','acr'):
            tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value={'glw':.06,'frs':.55,'mnd':.6}.get(m,.35);L(tr.outputs[0],mx.inputs[1]);L(d.outputs[0],mx.inputs[2]);s=mx
        L(s.outputs[0],o.inputs[0]);im=N.new('ShaderNodeTexImage');im.image=bake;N.active=im;im.select=True;return b
    p=N.new('ShaderNodeBsdfPrincipled');I=p.inputs;L(p.outputs[0],o.inputs[0]);I['Roughness'].default_value=ro;I['Metallic'].default_value=me
    if tex and tex not in('star','hol'): L(t.outputs[0],I['Base Color'])
    else: I['Base Color'].default_value=(*(c or (.5,)*3),1)
    if nm: t2=N.new('ShaderNodeTexImage');t2.image=load(nm);n2=N.new('ShaderNodeNormalMap');n2.uv_map='uv';n2.inputs[0].default_value=ns;L(uv.outputs[0],t2.inputs[0]);L(t2.outputs[0],n2.inputs[1]);L(n2.outputs[0],I['Normal'])
    if m=='led': I['Emission Color'].default_value=(1,.98,.95,1);I['Emission Strength'].default_value=13
    if m in('glw','frs','gls','gl2','acr'):
        tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L(tr.outputs[0],mx.inputs[1]);L(p.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);mx.inputs[0].default_value={'glw':.10}.get(m,.38)
        if m=='frs': t=N.new('ShaderNodeTexImage');t.image=load('star');L(uv.outputs[0],t.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.12;mr.inputs[4].default_value=.86;L(t.outputs[0],mr.inputs[0]);L(mr.outputs[0],mx.inputs[0])
    if tex=='hol':
        t=N.new('ShaderNodeTexImage');t.image=load('hol');L(uv.outputs[0],t.inputs[0]);tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L(t.outputs[0],mx.inputs[0]);L(p.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
    if m=='rol': I['Transmission Weight'].default_value=.0;I['Emission Color'].default_value=(.9,.62,.34,1);I['Emission Strength'].default_value=.55
    return b
def mesh(name,q,R,mk,coll,off=(0,0,0)):
    ms=sorted(R);P=np.concatenate([R[m][0] for m in ms]);N=np.concatenate([R[m][1] for m in ms]);U=np.concatenate([R[m][2]/np.array(tsize(m)) for m in ms]);V=np.concatenate([R[m][3] for m in ms]);T=[];mi=[];o=0
    for i,m in enumerate(ms): T.append(R[m][4]+o);mi.append(np.full(len(R[m][4]),i));o+=len(R[m][0])
    T=np.concatenate(T);mi=np.concatenate(mi);me=bpy.data.meshes.new(name);me.vertices.add(len(P));me.vertices.foreach_set('co',(P+np.array(off)).astype(np.float32).ravel());me.loops.add(len(T)*3);me.loops.foreach_set('vertex_index',T.astype(np.int32).ravel());me.polygons.add(len(T));me.polygons.foreach_set('loop_start',np.arange(len(T),dtype=np.int32)*3);me.polygons.foreach_set('material_index',mi.astype(np.int32));me.polygons.foreach_set('use_smooth',np.ones(len(T),bool))
    for n,X in(('uv',U),('lm',V)): a=me.uv_layers.new(name=n);a.data.foreach_set('uv',X[T.ravel()].astype(np.float32).ravel())
    for m in ms: me.materials.append(mk(m))
    me.update();me.normals_split_custom_set(N[T.ravel()].tolist());old=bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old)
    ob=bpy.data.objects.new(name,me);coll.objects.link(ob);return ob
def coll(n):
    c=bpy.data.collections.get(n)
    if not c: c=bpy.data.collections.new(n);bpy.context.scene.collection.children.link(c)
    return c


def tagged(tags):   # تقسيم حسب الغرفة
    n=OF.Q();ids={};
    for m,L in Q_.F.items():
        for t in L:
            if t[6] in tags:
                c=ids.get(t[5])
                if c is None: c=ids[t[5]]=len(n.ch);n.ch.append(Q_.ch[t[5]])
                n.F.setdefault(m,[]).append((*t[:5],c,t[6]))
    return n

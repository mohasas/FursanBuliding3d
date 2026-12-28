import bpy,bmesh,math,random,json,os,time
import numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
D='D:/Downloads/Fursan_School/v7';OUT=D+'/web_data';os.makedirs(OUT,exist_ok=True);t0=time.time()
S=bpy.data.scenes['Fursan_V2'];bpy.context.window.scene=S
SM={'frame','sash','grille','door','dwood','metal','acbox','acgrill','tank','blk','yel','wood','net','netw','rim','board','letters','lorange','flag','lampw','glassA','glassB','glassD','steelc','steeld','spurple','sgreen','spink','sorange','kgreen','tcap','leaf','leaf2','bark','kdark','orange','gold','glassC','dblue','fblk','fblue','fsky','btl','bcap','coolr','coolr2','bask','kred','pinkc','sn1','sn2','sn3','sn4','sn5','rowg','screenb','alud','led','crtb','orangej','purpj','mgreen','lblue','silv','redl','crt','crt2','coolrb','peach','fblue2','orange2','lime2','cbeige','brown','barr','binc','goldp','mbrick','lbrick','sgreen2','spink2','binb','bing'}
lv,lf,lm,ls,lg=[],[],[],[],[];mats=[];small={};allv,allf=[],[]
dg=bpy.context.evaluated_depsgraph_get()
objs=[o for o in S.objects if o.get('fv') and o.type in('MESH','CURVE') and not o.name.startswith(('FV_ground','FV_LM','FV_Grass','FV_Flag','FV_CDoor','FV_In','FV_Leaf','FV_Dr'))];acs=[o for o in objs if o.data.name=='FV_AC'];objs=[o for o in objs if o not in acs]
for o in objs:
    ev=o.evaluated_get(dg);me=ev.to_mesh();mw=o.matrix_world;nm=mw.to_3x3();off=len(allv);vs=[mw@v.co for v in me.vertices];allv+=vs;cn=me.corner_normals
    for p in me.polygons:
        allf.append([off+i for i in p.vertices]);mt=me.materials[p.material_index].name[3:]
        if mt not in SM and p.area>.012 and o.type=='MESH' and not o.name.startswith('FV_RoofServ'):
            if mt not in mats: mats.append(mt)
            c=sum((vs[i] for i in p.vertices),V())/len(p.vertices);b0=len(lv);lv+=[vs[i] for i in p.vertices];lf.append(tuple(range(b0,b0+len(p.vertices))));lm.append(mats.index(mt));ls.append(p.use_smooth);lg.append(1 if 15.4<c.x<90.6 and 15.4<c.y<43.9 and c.z<21 else 0)
        else: small.setdefault(mt,[]).append(([vs[i] for i in p.vertices],[(nm@V(cn[l].vector)).normalized() for l in p.loop_indices]))
    ev.to_mesh_clear()
bvh=BVHTree.FromPolygons(allv,allf);random.seed(3);dirs=[V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized() for _ in range(28)]
keep=[]
for i,f in enumerate(lf):
    p=[lv[k] for k in f];n=V()
    for k in range(1,len(p)-1): n+=(p[k]-p[0]).cross(p[k+1]-p[0])
    if n.length<1e-9: keep.append(False);continue
    if mats[lm[i]]=='fabric': keep.append(True);continue
    ar=n.length/2;n.normalize();c=sum(p,V())/len(p)
    if n.z<-.9 and c.z<.04: keep.append(False);continue
    m=8 if ar>1 else 4   # عينات كثيرة على الأوجه الكبيرة حتى لا يُحذف وجه ظاهر جزئيا
    if len(p)==4: pts=[c]+[(p[0].lerp(p[1],a_)).lerp(p[3].lerp(p[2],a_),b_) for a_,b_ in ((random.random(),random.random()) for _ in range(160 if ar>1 else 48))]   # عشوائية: النقاط المنتظمة كانت تقع كلها خلف الأعمدة
    else: pts=[c]+[c.lerp(k,.8) for k in p]+[c.lerp(k,.4) for k in p]
    vis=False
    for q in pts:
        o=q+n*.003;back=0
        for d in dirs:
            if d.dot(n)<0: d=-d
            h=bvh.ray_cast(o,d)
            if h[0] is not None and h[1].dot(d)>0: back+=1
        if back<len(dirs)-2: vis=True;break
    keep.append(vis)
info={'faces':len(lf),'kept':sum(keep),'t_cull':round(time.time()-t0,1),'mats':mats,'small':{k:len(v) for k,v in small.items()}}
MATS=bpy.data.materials
def bmat(n,img):
    src=MATS['FV_'+n];m=bpy.data.materials.new('FV_b_'+n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();out=nt.nodes.new('ShaderNodeOutputMaterial');d=nt.nodes.new('ShaderNodeBsdfDiffuse');c=tuple(min(.85,max(.03,x)) for x in src.diffuse_color[:3]);d.inputs[0].default_value=(*c,1)
    if n=='fabric': t=nt.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.86,.80,.66,1);x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.42;nt.links.new(d.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],out.inputs[0])
    else: nt.links.new(d.outputs[0],out.inputs[0])
    im=nt.nodes.new('ShaderNodeTexImage');im.image=img;nt.nodes.active=im;im.select=True;return m
def pack(groups,fn):
    man=[];blob=bytearray()
    for name,P,N,U in groups:
        P=np.asarray(P,np.float32);N=np.asarray(N,np.float32);q=np.round((P+np.array([26,20,2]))/140*65535).clip(0,65535).astype(np.uint16);nn=np.round(N*127).astype(np.int8);cols=[q.astype(np.int64)[:,i] for i in range(3)]+[nn.astype(np.int64)[:,i] for i in range(3)]
        if U is not None: uu=np.round(np.asarray(U,np.float64)*65535).clip(0,65535).astype(np.uint16);cols+=[uu.astype(np.int64)[:,0],uu.astype(np.int64)[:,1]]
        A=np.stack(cols,1);un,idx,inv=np.unique(A,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();order=np.argsort(idx);rk=np.empty_like(order);rk[order]=np.arange(len(order));inv=rk[inv];s=idx[order];e={'n':name,'v':len(s),'i':len(inv)}
        for key,arr in(('p',q[s]),('m',nn[s]),('u',uu[s] if U is not None else None),('x',inv.astype(np.uint32))):
            if arr is None: continue
            while len(blob)%4: blob.append(0)
            e[key]=len(blob);blob+=arr.tobytes()
        man.append(e)
    open(OUT+'/'+fn+'.bin','wb').write(bytes(blob));json.dump(man,open(OUT+'/'+fn+'.json','w'));return len(blob),sum(m['i']//3 for m in man)
for G in(0,1):
    tag='AB'[G];sel=[i for i in range(len(lf)) if keep[i] and lg[i]==G];me=bpy.data.meshes.new('FV_LM'+tag);me.from_pydata(lv,[],[lf[i] for i in sel]);me.polygons.foreach_set('material_index',[lm[i] for i in sel]);me.polygons.foreach_set('use_smooth',[ls[i] for i in sel])
    img=bpy.data.images.get('FV_bake'+tag) or bpy.data.images.new('FV_bake'+tag,4096,4096,float_buffer=True)
    for n in mats: me.materials.append(bmat(n,img))
    old=bpy.data.objects.get('FV_LM'+tag)
    if old: bpy.data.objects.remove(old)
    lo=bpy.data.objects.new('FV_LM'+tag,me);lo['fv']=1;S.collection.objects.link(lo)
    for x in S.objects: x.select_set(False)
    bpy.context.view_layer.objects.active=lo;lo.select_set(True);bm=bmesh.new();bm.from_mesh(me)
    for k in range(len(mats)): vs={v for f in bm.faces if f.material_index==k for v in f.verts};bmesh.ops.remove_doubles(bm,verts=list(vs),dist=.0005)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(me);bm.free();me.uv_layers.new(name='lm')
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,rotate_method='AXIS_ALIGNED',margin_method='FRACTION',margin=.0009,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
    uv=np.empty(len(me.loops)*2,np.float32);me.uv_layers['lm'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);area=sum(p.area for p in me.polygons);au=0
    for p in me.polygons: q=uv[p.loop_start:p.loop_start+p.loop_total];au+=abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))/2
    me.calc_loop_triangles();gr={};cn=me.corner_normals
    for t in me.loop_triangles:
        g=gr.setdefault(mats[t.material_index],([],[],[]))
        for l,v in zip(t.loops,t.vertices): g[0].append(tuple(me.vertices[v].co));g[1].append(tuple(cn[l].vector));g[2].append(tuple(uv[l]))
    info['lm'+tag]=pack([(k,*v) for k,v in gr.items()],'lm'+tag)+(round(area),round(float(au),3),round(100*math.sqrt(area/(au*4096**2)),2))
sg=[]
for k,Lx in small.items():
    P,N=[],[]
    for c,n in Lx:
        for i in range(1,len(c)-1):
            for j in(0,i,i+1): P.append(tuple(c[j]));N.append(tuple(n[j]))
    sg.append((k,P,N,None))
info['sm']=pack(sg,'sm');am=acs[0].data;am.calc_loop_triangles();ag={}
for t in am.loop_triangles:
    g=ag.setdefault(am.materials[t.material_index].name[3:],([],[],None))
    for l,v in zip(t.loops,t.vertices): g[0].append(tuple(am.vertices[v].co));g[1].append(tuple(am.corner_normals[l].vector))
info['ac']=pack([(k,v[0],v[1],None) for k,v in ag.items()],'ac');json.dump([[round(x,3) for x in (*o.location,o.rotation_euler.z,o.scale.x)] for o in acs],open(OUT+'/acs.json','w'));
for di in(0,1):
    dm=bpy.data.objects['FV_CDoor%d'%di].data;dm.calc_loop_triangles();dg_={}
    for t in dm.loop_triangles:
        g=dg_.setdefault(dm.materials[t.material_index].name[3:],([],[],None))
        for l,v in zip(t.loops,t.vertices): g[0].append(tuple(dm.vertices[v].co));g[1].append(tuple(dm.corner_normals[l].vector))
    info['dr%d'%di]=pack([(k,v[0],v[1],None) for k,v in dg_.items()],'dr%d'%di)
# ================= الداخل =================
O7=np.array([-1.,-1.,-4.2]);S7=np.array([110.,50.,27.])
def pack7(groups,fn):   # (اسم, مواضع, أعمدة, إحداثيات صورة 0..1 أو None, إضاءة رأسية uint8 أو None)
    man=[];blob=bytearray()
    for name,P,N,U,C in groups:
        P=np.asarray(P,np.float64);q=np.round((P-O7)/S7*65535).clip(0,65535).astype(np.uint16);nn=np.round(np.asarray(N,np.float32)*127).astype(np.int8);cols=[q.astype(np.int64),nn.astype(np.int64)]
        if U is not None: uu=np.round(np.asarray(U,np.float64)*65535).clip(0,65535).astype(np.uint16);cols.append(uu.astype(np.int64))
        if C is not None: C=np.asarray(C,np.uint8);cols.append(C.astype(np.int64))
        A=np.concatenate(cols,1);un,idx,inv=np.unique(A,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();order=np.argsort(idx);rk=np.empty_like(order);rk[order]=np.arange(len(order));inv=rk[inv];s=idx[order];e={'n':name,'v':len(s),'i':len(inv)}
        for key,arr in(('p',q[s]),('m',nn[s]),('u',uu[s] if U is not None else None),('c',C[s] if C is not None else None),('x',inv.astype(np.uint32))):
            if arr is None: continue
            while len(blob)%4: blob.append(0)
            e[key]=len(blob);blob+=np.ascontiguousarray(arr).tobytes()
        man.append(e)
    open(OUT+'/'+fn+'.bin','wb').write(bytes(blob));json.dump(man,open(OUT+'/'+fn+'.json','w'));return len(blob),sum(m['i']//3 for m in man)
def cmat(n):
    m=bpy.data.materials.new('FV_c_'+n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');d=nt.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*(min(.85,max(.03,x)) for x in MATS['FV_'+n].diffuse_color[:3]),1);nt.links.new(d.outputs[0],o_.inputs[0]);return m
for z in 'CD':
    src=bpy.data.objects['FV_In%sW'%z].data;img=bpy.data.images.get('FV_bake'+z) or bpy.data.images.new('FV_bake'+z,4096,4096,float_buffer=True);me=src.copy();me.name='FV_LM'+z;nm=[m.name[3:] for m in src.materials];
    for i_,n in enumerate(nm): me.materials[i_]=bmat(n,img)
    old=bpy.data.objects.get('FV_LM'+z)
    if old: bpy.data.objects.remove(old)
    lo=bpy.data.objects.new('FV_LM'+z,me);lo['fv']=1;S.collection.objects.link(lo)
    for x in S.objects: x.select_set(False)
    bpy.context.view_layer.objects.active=lo;lo.select_set(True);bm=bmesh.new();bm.from_mesh(me)
    for k in range(len(nm)): vs={v for f in bm.faces if f.material_index==k for v in f.verts};bmesh.ops.remove_doubles(bm,verts=list(vs),dist=.0004)
    bm.to_mesh(me);bm.free();me.uv_layers.new(name='lm');me.uv_layers.active=me.uv_layers['lm']
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,rotate_method='AXIS_ALIGNED',margin_method='FRACTION',margin=.0009,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
    uv=np.empty(len(me.loops)*2,np.float32);me.uv_layers['lm'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);area=sum(p.area for p in me.polygons);au=0
    for p in me.polygons: q=uv[p.loop_start:p.loop_start+p.loop_total];au+=abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))/2
    me.calc_loop_triangles();gr={};cn=me.corner_normals
    for t in me.loop_triangles:
        g=gr.setdefault(nm[t.material_index],([],[],[]))
        for l,v in zip(t.loops,t.vertices): g[0].append(tuple(me.vertices[v].co));g[1].append(tuple(cn[l].vector));g[2].append(tuple(uv[l]))
    info['in'+z]=pack7([(k,*v,None) for k,v in gr.items()],'in'+z)+(round(area),round(float(au),3),round(100*math.sqrt(area/(au*4096**2)),2))
    fs=bpy.data.objects['FV_In%sF'%z].data;fc=fs.copy();fc.name='FV_VC'+z;fn_=[m.name[3:] for m in fs.materials];
    for i_,n in enumerate(fn_): fc.materials[i_]=cmat(n)
    old=bpy.data.objects.get('FV_VC'+z)
    if old: bpy.data.objects.remove(old)
    fo=bpy.data.objects.new('FV_VC'+z,fc);fo['fv']=1;S.collection.objects.link(fo);ca=fc.color_attributes.new(name='ao',type='FLOAT_COLOR',domain='CORNER');fc.color_attributes.active_color=ca;fc.color_attributes.render_color_index=0
def packvc(z,day,night):   # بعد الخبز: الأثاث بإضاءة على الرؤوس
    fs=bpy.data.objects['FV_VC'+z].data;nm=[m.name[5:].split('.')[0] for m in fs.materials];fs.calc_loop_triangles();n=len(fs.loop_triangles);L=np.empty(n*3,np.int32);fs.loop_triangles.foreach_get('loops',L);VI=np.empty(n*3,np.int32);fs.loop_triangles.foreach_get('vertices',VI);MI_=np.empty(n,np.int32);fs.loop_triangles.foreach_get('material_index',MI_);co=np.empty(len(fs.vertices)*3,np.float32);fs.vertices.foreach_get('co',co);co=co.reshape(-1,3);cn=np.empty(len(fs.loops)*3,np.float32);fs.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);enc=lambda a:np.round(np.sqrt(np.clip(a,0,2)/2)*63).astype(np.uint8)*4
    dv=enc(day);nv=enc(night) if night is not None else None;uvl=fs.uv_layers.get('tx');uv=None
    if uvl: uv=np.empty(len(fs.loops)*2,np.float32);uvl.data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    G=[]
    for k,name in enumerate(nm):
        sel=np.repeat(MI_==k,3)
        if not sel.any(): continue
        l=L[sel];C=np.concatenate([dv[l],(np.round(nv[l].astype(np.float32).mean(1)/4)*4).astype(np.uint8)[:,None]],1) if nv is not None else np.concatenate([dv[l],np.zeros((len(l),1),np.uint8)],1);G.append((name,co[VI[sel]],cn[l],uv[l] if name=='atl' else None,C))
    return pack7(G,'fu'+z)
LFM={}
for o in [o for o in bpy.data.objects if o.name.startswith('FV_Leaf_')]:
    dm=o.data;k=o.name[8:];dm.calc_loop_triangles();gr={};uvl=dm.uv_layers.get('tx')
    for t in dm.loop_triangles:
        g=gr.setdefault(dm.materials[t.material_index].name[3:],([],[],[]))
        for l,v in zip(t.loops,t.vertices): c=dm.vertices[v].co;g[0].append((c.x,c.y,c.z));g[1].append(tuple(dm.corner_normals[l].vector));g[2].append(tuple(uvl.data[l].uv) if uvl else (0,0))
    info['leaf_'+k]=pack7([(m,np.array(v[0])+[1,1,0],v[1],v[2] if m=='atl' else None,None) for m,v in gr.items()],'leaf_'+k);LFM[k]=1
info['t']=round(time.time()-t0,1)

# تجميع office.js: المجسم + خرائط الإضاءة + الانعكاسات + الخامات
import sys,json,struct,zlib,base64,cv2,numpy as np,os,subprocess
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
sys.path.insert(0,'/home/claude/w/of');import office as OF
B=sys.argv[1] if len(sys.argv)>1 else '/home/claude/w/of/out/';OUT=sys.argv[2] if len(sys.argv)>2 else '/mnt/user-data/outputs/v9/site/office.js'
q=OF.q;SZ=4096;print('ppm',q.pack(SZ));b64=lambda b:base64.b64encode(b).decode()
def ts(m): s=OF.M[m][3];return np.array(s if isinstance(s,tuple) else (s,s),float)
man=[];blob=bytearray();LO=np.array([-.3,-.4,-.2]);SPN=np.array([21.6,8.4,3.1])
def add(a):
    while len(blob)%4: blob.append(0)
    o=len(blob);blob.extend(a.tobytes());return o
def elem(q,name,P,N,U,V,T,**k):
    U=U/ts(name);u0=U.min(0);us=np.maximum(np.ptp(U,axis=0),1e-6);p=np.round((P-LO)/SPN*65535).clip(0,65535).astype(np.uint16);n=np.round(N*127).astype(np.int8);u=np.round((U-u0)/us*65535).astype(np.uint16);v=np.round(V*65535).clip(0,65535).astype(np.uint16)
    A_=np.concatenate([p.astype(np.int64),n.astype(np.int64),u.astype(np.int64),v.astype(np.int64)],1);un,idx,inv=np.unique(A_,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();od=np.argsort(idx);rk=np.empty_like(od);rk[od]=np.arange(len(od));s=idx[od];x=rk[inv][T.ravel()].astype(np.uint32)
    man.append(dict(n=name,v=len(s),i=len(x),p=add(p[s]),m=add(n[s]),u=add(u[s]),l=add(v[s]),x=add(x),uo=[round(float(z),5) for z in(*u0,*us)],**k))
tags={}
for m,L in q.F.items():
    for e in L: tags.setdefault((e[6],m),[]).append(e)
def join(q,L):
    P,N,U,V,T=[],[],[],[],[];o=0
    for p,n,u,l,t,c,_ in L: P.append(p);N.append(n);U.append(u);V.append(q.luv(l,c));T.append(t+o);o+=len(p)
    return [np.concatenate(z) for z in(P,N,U,V,T)]
for (t,m),L in sorted(tags.items()): elem(q,m,*join(q,L),t=t)
for k,l in OF.LEAF.items():
    l.pack(256)
    for m,(P,N,U,V,T) in l.out().items(): elem(l,m,P,N,U,V*0,T,t=k)
D=lambda x:round((x+100)/1.25,3);Y=lambda y:round(y/1.25,3);col=[[D(c[0]),D(c[1]),Y(c[2]),Y(c[3]),round(c[4]+.76,2),round(c[5]+.76,2)] for c in q.COL]
W=lambda a,b,c,d,z0=0,z1=2.6:col.append([D(a),D(b),Y(c),Y(d),round(z0+.76,2),round(z1+.76,2)])
o=OF
W(-.1,o.WX0,0,7.5);W(-.1,20.9,0,o.S0);W(o.WX1,o.OX0,0,o.GY0);W(o.WX1,o.OX0,o.GY1,7.5);W(o.WX1-.12,o.WX1,o.GY1+.22,7.5);W(o.OX0,20.9,o.NM,7.5);W(o.PX0,o.PX1,0,o.PY);W(o.GX,o.MX0,0,o.MY0);W(o.GX,o.MX0,o.MY1,o.NM);W(o.MX1,20.9,0,7.5);W(o.WX0,o.D0-o.DW/2,o.NY,7.5);W(o.D0+o.DW/2,o.WX1,o.NY,7.5);W(o.WX1,o.OX0,o.GY0,o.GY1,2.12);W(o.GX,o.MX0,o.MY0,o.MY1,2.14)
used=sorted({e['n'] for e in man});mats={m:[OF.M[m][0] and [round(v,4) for v in OF.M[m][0]],OF.M[m][1],OF.M[m][2],0,*OF.M[m][4:]] for m in used};tx=sorted({v[i] for v in mats.values() for i in(1,2) if v[i]})
hd=dict(man=man,col=col,mats=mats,lo=LO.tolist(),sp=SPN.tolist(),tex=tx);j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-(len(j)+4)%4);raw=struct.pack('<I',len(j))+j+bytes(blob);c=zlib.compressobj(9,zlib.DEFLATED,-15);z=c.compress(raw)+c.flush();IO={'geo':b64(z)}
# إضاءة
kL,kW,kN,MX=2.35,1.0,1.55,3.0
def den(fn):
    p='/tmp/dn9_'+fn
    if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime(B+fn): subprocess.run(['python3','/home/claude/w/v7/oi.py',B+fn,p],check=True,env={**os.environ,'LD_LIBRARY_PATH':'/usr/local/lib/python3.13/site-packages/oidn/lib.linux.x64'})
    return (cv2.imread(p,cv2.IMREAD_UNCHANGED)[...,:3].astype(np.float32)/255)**2*8
exec(open('/mnt/user-data/outputs/v2/code/lightmap-fill.py',encoding='utf8').read())
led,win=den('led.png'),den('win.png');msk=cv2.imread(B+'led.png').max(2)
if led.shape[0]!=SZ: led,win=[cv2.resize(a,(SZ,SZ)) for a in(led,win)]
enc=lambda a:(np.sqrt(np.clip(a/MX,0,1))*255).round().astype(np.uint8)
day=fill(enc(led*kL+win*kW));nl=fill(enc(led*kN*np.array([.90,.97,1.03],np.float32)))
J=lambda a,q:b64(cv2.imencode('.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,q])[1]);IO['day']=J(day,86);IO['nl']=J(cv2.resize(nl,(2048,2048),interpolation=cv2.INTER_AREA),84)
def exr(f):
    import bpy;i=bpy.data.images.load(f);w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);return a.reshape(h,w,4)[::-1,:,:3][...,::-1].copy()
for n in('sec','sup','mtg'):
    e=exr(B+'pano_%s.exr'%n);e=np.roll(e,-e.shape[1]//4,1);e=np.minimum(e*1.6,14);e=cv2.resize(e,(512,256),interpolation=cv2.INTER_AREA);m_=np.maximum(e.max(2),1e-6);ex=np.ceil(np.log2(m_));r=np.dstack([np.clip(e/2.**ex[...,None]*256,0,255),ex+128]).astype(np.uint8)
    # RGB بالصورة وE بصف ثاني تحتها (PNG بدون ألفا)
    IO['e_'+n]=b64(cv2.imencode('.png',np.vstack([r[...,:3],np.repeat(r[...,3:],3,2)]))[1])
for t in tx: IO['t_'+t]=b64(open('/home/claude/w/of/tex/%s.jpg'%t,'rb').read())
r='window.OF9='+json.dumps(IO)+';\n';os.makedirs(os.path.dirname(OUT),exist_ok=True);open(OUT,'w').write(r);print('office MB',round(len(r)/1e6,2),{k:round(len(v)/1e6,2) for k,v in IO.items() if len(v)>2e5},'elems',len(man),'tris',sum(e['i'] for e in man)//3)

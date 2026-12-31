# ملف الملحق: assets/x/*  (الحمامين، العيادة، قاعة التدريب، قطع الممر)
import sys,os,json,zlib,io,cv2,numpy as np,subprocess
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
from PIL import Image
P='/home/claude/w/p10/';sys.path.insert(0,P);import v10 as OF
R=sys.argv[1];B=sys.argv[2];O=R+'/assets/x/';os.makedirs(O,exist_ok=True)
src=open(R+'/tools/split.py',encoding='utf8').read();src=src[:src.index('page = open(')];src=src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')","'/tmp/spl'");exec(src)
SZ=4096;q=OF.q;print('ppm',q.pack(SZ));LO=np.array([-12,-12,-.2]);SPN=np.array([24,24,3.2])
def ts(m): s=OF.M[m][3];return np.array(s if isinstance(s,tuple) else (s,s),float)
ORG=dict(w1=(30,4),w2=(88.5,4),cl=(55.4,15.2),tr=(118.9,13.4),kA=(37,10),kB=(60,10),kC=(94,10),kD=(106.5,10),kE=(116,10));out=[];sec={};stat={}
def join(q,L):
    P_,N,U,V,T=[],[],[],[],[];o=0
    for p,n,u,l,t,c,_ in L: P_.append(p);N.append(n);U.append(u);V.append(q.luv(l,c));T.append(t+o);o+=len(p)
    return [np.concatenate(z) for z in(P_,N,U,V,T)]
def elem(s,name,P_,N,U,V,T):
    U=U/ts(name);u0=U.min(0);us=np.maximum(np.ptp(U,axis=0),1e-6);k=(P_-LO)/SPN*65535;assert k.min()>-1 and k.max()<65536,(s,name,P_.min(0),P_.max(0));p=np.round(k).clip(0,65535).astype(np.uint16);n=np.round(N*127).astype(np.int8);u=np.round((U-u0)/us*65535).astype(np.uint16);v=np.round(V*65535).clip(0,65535).astype(np.uint16)
    A_=np.concatenate([p.astype(np.int64),n.astype(np.int64),u.astype(np.int64),v.astype(np.int64)],1);un,idx,inv=np.unique(A_,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();od=np.argsort(idx);rk=np.empty_like(od);rk[od]=np.arange(len(od));z=idx[od];x=rk[inv][T.ravel()].astype(np.uint32)
    sec.setdefault(s,[]).append(dict(n=name,v=len(z),i=len(x),u=1,w=1,uo=[round(float(a),5) for a in(*u0,*us)]));out.append(planes16(p[z]));out.append(n[z].T.tobytes());out.append(planes16(v[z]));out.append(planes16(u[z]));d=np.diff(x,prepend=np.uint32(0)).astype(np.int32);out.append(((d<<1)^(d>>31)).astype(np.uint32).view(np.uint8).reshape(-1,4).T.tobytes());stat[s]=stat.get(s,0)+len(x)//3
tags={}
for m,L in q.F.items():
    for e in L: tags.setdefault((e[6],m),[]).append(e)
for (t,m),L in sorted(tags.items()): a=join(q,L);a[0]=a[0]-np.array((*ORG[t],0));elem('r_'+t,m,*a)
for k,l in OF.LEAF.items():
    if not hasattr(l,'Z'): l.pack(256)
    for m,(P_,N,U,V,T) in l.out().items(): elem('leaf_'+k,m,P_,N,U,V*0,T)
D=lambda x:round(x/1.25,3);col=[[*map(D,c[:4]),round(c[4]+.76,2),round(c[5]+.76,2)] for c in [*q.COL,*OF.CW]]
used=sorted({e['n'] for L in sec.values() for e in L});mats={m:[OF.M[m][0] and [round(v,4) for v in OF.M[m][0]],OF.M[m][1],OF.M[m][2],0,*OF.M[m][4:]] for m in used};tx=sorted({v[i] for v in mats.values() for i in(1,2) if v[i]})
doors=[[k,round(x-66.25,4),round(23.75-y,4),a,b] for t,k,x,y,a,b in OF.DOORS(('w1','w2','cl','tr'),None)]
RMX={k:[D(v[0]),D(v[1]),D(v[2]),D(v[3])] for k,v in OF.RM_.items()}
seen={};mir=[]
for t,a,b in OF.MIR: mir.append([t]+[round(float(v),4) for v in(*a,*b)])
OFT=[k for k in tx if os.path.exists(R+'/assets/of/%s.%s'%(k,'jpg' if k.endswith('_n') else 'webp'))]
h=dict(sec=list(sec),org={'r_'+t:[round(66.25-o[0],4),round(23.75-o[1],4)] for t,o in ORG.items()},col=col,mats=mats,tex=[k for k in tx if k not in OFT],oft=OFT,doors=doors,rm=RMX,mir=mir,**sec)
j=json.dumps(h,ensure_ascii=False,separators=(',',':')).encode();c=zlib.compressobj(9,zlib.DEFLATED,-15);z=c.compress(len(j).to_bytes(4,'little')+j+b''.join(out))+c.flush()
def sv(n,x): open(O+n,'wb').write(x);print('%-14s %8d'%(n,len(x)))
sv('x.bin',z);print(stat,'tris',sum(stat.values()),'col',len(col),'shared',OFT,'new',h['tex']);json.dump({k:h[k] for k in('doors','rm','mir','col','org')},open('/tmp/x10.json','w'))
if len(sys.argv)>3 and sys.argv[3]=='geo': sys.exit()
def web(im,qq): o=io.BytesIO();im.save(o,'WEBP',quality=qq,method=6);return o.getvalue()
def jp(im,qq): o=io.BytesIO();im.save(o,'JPEG',quality=qq,subsampling=0,optimize=True);return o.getvalue()
hf=lambda im:im.resize((im.width//2,im.height//2),Image.LANCZOS)
def den(fn):
    p='/tmp/dn10_'+fn
    if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime(B+fn): subprocess.run(['python3','/home/claude/w/v7/oi.py',B+fn,p],check=True,env={**os.environ,'LD_LIBRARY_PATH':'/usr/local/lib/python3.13/site-packages/oidn/lib.linux.x64'})
    return (cv2.imread(p,cv2.IMREAD_UNCHANGED)[...,:3].astype(np.float32)/255)**2*8
exec(open('/mnt/user-data/outputs/v2/code/lightmap-fill.py',encoding='utf8').read())
kL,kW,kN,MX=2.35,1.0,1.75,3.0;led,win=den('led.png'),den('win.png');enc=lambda a:(np.sqrt(np.clip(a/MX,0,1))*255).round().astype(np.uint8)
day=fill(enc(led*kL+win*kW));nl=fill(enc(led*kN*np.array([.92,.98,1.02],np.float32)));I=lambda a:Image.fromarray(a[...,::-1])
for k,a in(('day',day),('nl',cv2.resize(nl,(2048,2048),interpolation=cv2.INTER_AREA))): sv(k+'.webp',web(I(a),86));sv(k+'-m.webp',web(hf(I(a)),86))
for k in h['tex']:
    im=Image.open(P+'tex/%s.jpg'%k).convert('RGB')
    if k.endswith('_n'): sv(k+'.jpg',jp(im,86));sv(k+'-m.jpg',jp(hf(im),84))
    else: sv(k+'.webp',web(im,88 if k in('atx','bnr') else 84));sv(k+'-m.webp',web(hf(im),84))
def exr(f):
    import bpy;i=bpy.data.images.load(f);w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);return a.reshape(h,w,4)[::-1,:,:3][...,::-1].copy()
for n in('w1','w2','cl','tr','co'):
    e=exr(B+'pano_%s.exr'%n);e=np.roll(e,-e.shape[1]//4,1);e=np.minimum(e*1.6,14);e=cv2.resize(e,(512,256),interpolation=cv2.INTER_AREA);m_=np.maximum(e.max(2),1e-6);ex=np.ceil(np.log2(m_));r=np.dstack([np.clip(e/2.**ex[...,None]*256,0,255),ex+128]).astype(np.uint8);sv('e_'+n+'.png',cv2.imencode('.png',np.vstack([r[...,:3],np.repeat(r[...,3:],3,2)]))[1].tobytes())

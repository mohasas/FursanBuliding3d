# مكتبة المجسمات: كل سطح شبكة نقاط لها إحداثيات خامة بالمتر وقطعة خاصة بخريطة الإضاءة
import numpy as np,math
from contextlib import contextmanager
A=np.array
def rotm(ax,d):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d));M=np.eye(4);i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax];M[i,i]=M[j,j]=c;M[i,j]=-s;M[j,i]=s;return M
def trm(x,y,z=0): M=np.eye(4);M[:3,3]=x,y,z;return M
def cat(P,n=8,closed=False):   # منحنى ناعم يمر بالنقاط
    P=[A(p,float) for p in P];m=len(P);out=[]
    for i in range(m if closed else m-1):
        p1,p2=P[i],P[(i+1)%m];p0=P[i-1] if (i>0 or closed) else 2*p1-p2;p3=P[(i+2)%m] if (i+2<m or closed) else 2*p2-p1
        for k in range(n): t=k/n;out.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    if not closed: out.append(P[-1])
    return A(out)
def rpoly(L,n=5):   # مضلع بزوايا مدورة: (x,y,r)
    o=[];m=len(L)
    for i in range(m):
        x,y,r=(*L[i],0)[:3] if len(L[i])==2 else L[i];p=A((x,y),float)
        if r<=0: o.append(p);continue
        a=A(L[i-1][:2],float)-p;b=A(L[(i+1)%m][:2],float)-p;a/=np.linalg.norm(a);b/=np.linalg.norm(b);h=math.acos(np.clip(a@b,-1,1))/2;d=r/math.tan(h);c=p+(a+b)/np.linalg.norm(a+b)*r/math.sin(h);s=p+a*d-c;e=p+b*d-c;t0=math.atan2(s[1],s[0]);dt=(math.atan2(e[1],e[0])-t0+math.pi)%(2*math.pi)-math.pi
        for k in range(n+1): t=t0+dt*k/n;o.append(c+r*A((math.cos(t),math.sin(t))))
    return A(o)
def area2(p): x,y=p[:,0],p[:,1];return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def earclip(p):
    n=len(p);I=list(range(n));T=[];s=1 if area2(p)>0 else -1;cr=lambda a,b,c:((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))*s;g=0
    while len(I)>3 and g<9999:
        ok=False;best=None
        for k in range(len(I)):
            i,j,l=I[k-1],I[k],I[(k+1)%len(I)];q=cr(p[i],p[j],p[l])
            if q<=1e-12: continue
            if any(cr(p[i],p[j],p[m])>-1e-12 and cr(p[j],p[l],p[m])>-1e-12 and cr(p[l],p[i],p[m])>-1e-12 for m in I if m not in(i,j,l) and not(np.allclose(p[m],p[i]) or np.allclose(p[m],p[j]) or np.allclose(p[m],p[l]))): continue
            e=max(np.linalg.norm(p[i]-p[l]),1e-9);w=q/e/e
            if best is None or w>best[0]: best=(w,k,i,j,l)
        if best: _,k,i,j,l=best;T.append((i,j,l));I.pop(k)
        else: I.pop(0)
        g+=1
    T.append(tuple(I));return T if s>0 else [t[::-1] for t in T]
class Q:
    def __init__(s): s.T=[np.eye(4)];s.ch=[];s.F={};s.den=1.;s.COL=[];s.ob=0;s.GR={};s.tag='';s.TG=[]
    @contextmanager
    def m(s,M): s.T.append(s.T[-1]@M);s.ob+=1;yield s;s.T.pop()
    def at(s,x,y,a=0,z=0): return s.m(trm(x,y,z)@rotm('z',a))
    def rot(s,ax,d,o=(0,0,0)): return s.m(trm(*o)@rotm(ax,d)@trm(-o[0],-o[1],-o[2]))
    def mir(s): return s.m(np.diag([-1.,1,1,1]))
    @contextmanager
    def d(s,v): o=s.den;s.den=o*v;yield;s.den=o
    def _off(s,mat): h=(s.ob*2654435761+hash(mat)%1)&0xffffffff;return A(((h&1023)/1023.,((h>>12)&1023)/1023.))
    def emit(s,mat,P,N,U,L,tri,cid):
        if len(tri)==0:return
        s.F.setdefault(mat,[]).append((P.astype(np.float32),N.astype(np.float32),U.astype(np.float32),L.astype(np.float32),A(tri,np.int64),cid,s.tag))
    def chart(s,w,h): s.ch.append((max(w,1e-4)*s.den,max(h,1e-4)*s.den));return len(s.ch)-1
    def grid(s,mat,P,uv=None,rot=0,flip=False,crease=32,off=True):
        P=A(P,float);a,b=P.shape[:2];M=s.T[-1];P=P@M[:3,:3].T+M[:3,3]
        if np.linalg.det(M[:3,:3])<0: flip=not flip
        la=np.linalg.norm(P[1:]-P[:-1],axis=2).max(1);lb=np.linalg.norm(P[:,1:]-P[:,:-1],axis=2).max(0);Ac=np.r_[0,np.cumsum(la)];Bc=np.r_[0,np.cumsum(lb)]
        L=np.stack(np.meshgrid(Ac/max(Ac[-1],1e-9),Bc/max(Bc[-1],1e-9),indexing='ij'),-1);cid=s.chart(Ac[-1],Bc[-1])
        if uv is None:
            g=np.stack(np.meshgrid(Ac,Bc,indexing='ij'),-1);U=g[...,::-1] if rot else g
            if off: U=U+s._off(mat)*2
        else: U=A(uv,float)
        def cuts(X,ax):
            n=X.shape[ax]
            if n<3 or crease is None: return [0,n-1]
            d=np.diff(X,axis=ax);d=np.moveaxis(d,ax,0);l=np.linalg.norm(d,axis=2);c=[0]
            for i in range(1,n-1):
                ok=(l[i]>1e-6)&(l[i-1]>1e-6)
                if ok.any():
                    q=((d[i]*d[i-1]).sum(1)/np.maximum(l[i]*l[i-1],1e-12))[ok]
                    if np.degrees(np.arccos(np.clip(np.median(q),-1,1)))>crease: c.append(i)
            return c+[n-1]
        ca,cb=cuts(P,0),cuts(P,1)
        fa=len(ca)==2 and a>2 and np.allclose(P[0],P[-1],atol=1e-6);fb=len(cb)==2 and b>2 and np.allclose(P[:,0],P[:,-1],atol=1e-6)
        for i0,i1 in zip(ca,ca[1:]):
            for j0,j1 in zip(cb,cb[1:]):
                p=P[i0:i1+1,j0:j1+1];n0,n1=p.shape[:2];fn=np.cross(p[1:,1:]-p[:-1,:-1],p[:-1,1:]-p[1:,:-1])*(.5 if flip else -.5)*-1
                fn=np.cross(p[1:,:-1]-p[:-1,1:],p[1:,1:]-p[:-1,:-1])*(.5);fn=-fn if not flip else fn;fn=-fn
                # عمودي = da × db
                N=np.zeros_like(p);N[:-1,:-1]+=fn;N[1:,:-1]+=fn;N[:-1,1:]+=fn;N[1:,1:]+=fn
                if fa: k=N[0]+N[-1];N[0]=N[-1]=k
                if fb: k=N[:,0]+N[:,-1];N[:,0]=N[:,-1]=k
                for r in(0,-1):   # رؤوس مجتمعة بنقطة
                    if np.ptp(p[r],axis=0).max()<1e-6 and n0>1: N[r]=N[r].sum(0)
                    if np.ptp(p[:,r],axis=0).max()<1e-6 and n1>1: N[:,r]=N[:,r].sum(0)
                N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-12);T=[]
                for i in range(n0-1):
                    for j in range(n1-1):
                        q=[i*n1+j,(i+1)*n1+j,(i+1)*n1+j+1,i*n1+j+1]
                        for t in((q[0],q[1],q[2]),(q[0],q[2],q[3])):
                            f=p.reshape(-1,3)
                            if np.linalg.norm(np.cross(f[t[1]]-f[t[0]],f[t[2]]-f[t[0]]))>1e-10: T.append(t[::-1] if flip else t)
                s.emit(mat,p.reshape(-1,3),N.reshape(-1,3),U[i0:i1+1,j0:j1+1].reshape(-1,2),L[i0:i1+1,j0:j1+1].reshape(-1,2),T,cid)
    def quad(s,mat,a,b,c,d,uv=None,g=None,n=(1,1)):   # a→b أفقي، a→d لفوق، العمودي = ab×ad
        a,b,c,d=(A(q,float) for q in(a,b,c,d));u=np.linspace(0,1,n[0]+1)[:,None,None];v=np.linspace(0,1,n[1]+1)[None,:,None];P=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v
        if uv is not None: u0,v0,u1,v1=uv;U=np.concatenate([u0+(u1-u0)*np.broadcast_to(u,P.shape[:2]+(1,)),v0+(v1-v0)*np.broadcast_to(v,P.shape[:2]+(1,))],-1);return s.grid(mat,P,U)
        w,h=np.linalg.norm(b-a),np.linalg.norm(d-a);gv=s.GR.get(mat);alongu=(w>=h) if g is None else g=='u'
        s.grid(mat,P,rot=0 if gv is None else (alongu!=(gv=='u')))
    def poly(s,mat,pts,up=None,flat=None):   # مضلع مستو
        p=A(pts,float);n=np.zeros(3)
        for i in range(1,len(p)-1): n+=np.cross(p[i]-p[0],p[i+1]-p[0])
        n/=np.linalg.norm(n);ax=A((1.,0,0)) if abs(n[0])<.9 else A((0,1.,0));u=ax-n*(ax@n);u/=np.linalg.norm(u);v=np.cross(n,u);q=np.stack([p@u,p@v],1);T=earclip(q);lo=q.min(0);sz=np.maximum(np.ptp(q,axis=0),1e-4);M=s.T[-1];W=p@M[:3,:3].T+M[:3,3];nw=M[:3,:3]@n;neg=np.linalg.det(M[:3,:3])<0;cid=s.chart(*sz);gv=s.GR.get(mat);lu=sz[0]>=sz[1];U=q if gv is None or lu==(gv=='u') else q[:,::-1]
        s.emit(mat,W,np.repeat(nw[None],len(p),0),U+s._off(mat)*2,(q-lo)/sz,[t[::-1] if neg else t for t in T],cid)
    def box(s,mat,x0,x1,y0,y1,z0,z1,g=None,skip=''):
        c=lambda x,y,z:(x,y,z);G=lambda ax,ay:None if g is None else('u' if g==ax else 'v' if g==ay else None)
        if 'f' not in skip: s.quad(mat,c(x1,y1,z0),c(x0,y1,z0),c(x0,y1,z1),c(x1,y1,z1),g=G('x','z'))   # +y
        if 'k' not in skip: s.quad(mat,c(x0,y0,z0),c(x1,y0,z0),c(x1,y0,z1),c(x0,y0,z1),g=G('x','z'))   # -y
        if 'r' not in skip: s.quad(mat,c(x1,y0,z0),c(x1,y1,z0),c(x1,y1,z1),c(x1,y0,z1),g=G('y','z'))
        if 'l' not in skip: s.quad(mat,c(x0,y1,z0),c(x0,y0,z0),c(x0,y0,z1),c(x0,y1,z1),g=G('y','z'))
        if 't' not in skip: s.quad(mat,c(x0,y0,z1),c(x1,y0,z1),c(x1,y1,z1),c(x0,y1,z1),g=G('x','y'))
        if 'b' not in skip: s.quad(mat,c(x0,y1,z0),c(x1,y1,z0),c(x1,y0,z0),c(x0,y0,z0),g=G('x','y'))
    def rb(s,mat,x0,x1,y0,y1,z0,z1,r=.004,k=1,puff=None,seg=1,g=None,mats=None,skip='',warp=None):   # صندوق بحواف مدورة
        lo=A((x0,y0,z0),float);hi=A((x1,y1,z1),float);r=min(r,*(hi-lo)/2*.999);F={'r':(1,2,0,1),'l':(2,1,0,-1),'f':(2,0,1,1),'k':(0,2,1,-1),'t':(0,1,2,1),'b':(1,0,2,-1)};puff=puff or {};mats=mats or {}
        ang=np.radians(np.linspace(0,45,k+1))
        for f,(u,v,w,sg) in F.items():
            if f in skip: continue
            def ax(i,sn): return np.r_[np.full(k+1,0.),np.linspace(0,1,sn+1)[1:-1],np.full(k+1,1.)],np.r_[-np.tan(ang[::-1]),np.zeros(sn-1),np.tan(ang)]
            sn=seg if f in puff or warp else 1;tu,au=ax(u,sn);tv,av=ax(v,sn);TU,TV=np.meshgrid(tu,tv,indexing='ij');AU,AV=np.meshgrid(au,av,indexing='ij');n=np.zeros(TU.shape+(3,));n[...,u]=AU;n[...,v]=AV;n[...,w]=sg;n/=np.linalg.norm(n,axis=-1,keepdims=True)
            c=np.zeros_like(n);c[...,u]=lo[u]+r+(hi[u]-lo[u]-2*r)*TU;c[...,v]=lo[v]+r+(hi[v]-lo[v]-2*r)*TV;c[...,w]=hi[w]-r if sg>0 else lo[w]+r;p=c+r*n
            if f in puff: p[...,w]+=sg*puff[f]*(1-(2*TU-1)**4)*(1-(2*TV-1)**4)
            if warp: p=warp(p)
            m=mats.get(f,mat);gv=s.GR.get(m);L=['x','y','z'];ln=(hi[u]-lo[u])>=(hi[v]-lo[v]) if g is None or g==L[w] else L[u]==g
            s.grid(m,p,rot=0 if gv is None else (ln!=(gv=='u')),crease=None)
    def lathe(s,mat,prof,n=24,sx=1,sy=1,crease=32,c=(0,0),uv=None):
        t=np.linspace(0,2*math.pi,n+1);prof=A(prof,float);P=np.stack([c[0]+sx*np.outer(np.cos(t),prof[:,0]),c[1]+sy*np.outer(np.sin(t),prof[:,0]),np.repeat(prof[None,:,1],n+1,0)],-1);P[-1]=P[0];s.grid(mat,P,crease=crease,rot=0)
    def cyl(s,mat,x,y,z0,z1,r,n=16,r1=None,b=.0,bot=True):
        r1=r if r1 is None else r1;p=([(0,z0)] if bot else [])+[(r,z0)]+([(r1,z1-b),(r1-b,z1)] if b else [(r1,z1)])+[(0,z1)];s.lathe(mat,p,n,c=(x,y))
    def tube(s,mat,pts,r=.01,n=8,caps=True,closed=False,sq=None):   # sq=(عرض،سمك) مقطع بيضاوي
        P=A(pts,float);m=len(P);T=np.gradient(P,axis=0)
        if closed: T=np.roll(P,-1,0)-np.roll(P,1,0)
        T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9);N=np.zeros_like(P);a=A((0,0,1.)) if abs(T[0][2])<.9 else A((1.,0,0));N[0]=a-T[0]*(a@T[0]);N[0]/=np.linalg.norm(N[0])
        for i in range(1,m): v=N[i-1]-T[i]*(N[i-1]@T[i]);N[i]=v/max(np.linalg.norm(v),1e-9)
        B=np.cross(T,N);R=np.broadcast_to(A(r,float),(m,));t=np.linspace(0,2*math.pi,n+1);k1,k2=(1,1) if sq is None else sq
        if closed: P=np.r_[P,P[:1]];N=np.r_[N,N[:1]];B=np.r_[B,B[:1]];R=np.r_[R,R[:1]]
        G=P[:,None]+(np.cos(t)[None,:,None]*N[:,None]*k2+np.sin(t)[None,:,None]*B[:,None]*k1)*R[:,None,None];G[:,-1]=G[:,0]
        if caps and not closed: G=np.concatenate([np.repeat(P[:1,None],n+1,1),G,np.repeat(P[-1:,None],n+1,1)],0)
        s.grid(mat,G,flip=True,crease=50)
    def slab(s,mat,O,prof,top=True,bot=False,crease=32,tm=None):   # محيط مغلق (عكس الساعة) ومقطع حافة [(للداخل، ارتفاع)] من تحت لفوق
        O=A(O,float)
        if area2(O)<0: O=O[::-1]
        e=np.roll(O,-1,0)-O;e/=np.maximum(np.linalg.norm(e,axis=1,keepdims=True),1e-9);nn=np.stack([-e[:,1],e[:,0]],1);np_=np.roll(nn,1,0);mt=nn+np_;mt/=np.maximum((mt*nn).sum(1,keepdims=True),.35);R=[np.c_[O+mt*i,np.full(len(O),z)] for i,z in prof]
        G=np.stack(R,1);G=np.concatenate([G,G[:1]],0);s.grid(mat,G,rot=0,crease=crease)
        if top: s.poly(tm or mat,R[-1])
        if bot: s.poly(mat,R[0][::-1])
    def ext(s,mat,prof,x0,x1,ax='x'):   # مقطع (y,z) يمتد على x
        p=A(prof,float);p=p if area2(p)>0 else p[::-1];n=len(p);f=(lambda x,q:(x,q[0],q[1])) if ax=='x' else (lambda x,q:(-q[0],x,q[1]))
        G=A([[f(x,q) for q in np.r_[p,p[:1]]] for x in(x0,x1)]);s.grid(mat,G,flip=True);s.poly(mat,[f(x1,q) for q in p]);s.poly(mat,[f(x0,q) for q in p[::-1]])
    def loft(s,mat,rings,caps=True,flip=False,crease=60,rot=0):
        G=A(rings,float);G=np.concatenate([G,G[:,:1]],1)
        if caps: c0=np.repeat(G[:1,:-1].mean(1,keepdims=True),G.shape[1],1);c1=np.repeat(G[-1:,:-1].mean(1,keepdims=True),G.shape[1],1);G=np.concatenate([c0,G,c1],0)
        s.grid(mat,G,flip=not flip,crease=crease,rot=rot)
    def col(s,x0,x1,y0,y1,z0,z1):
        M=s.T[-1];p=A([(x,y,0,1) for x in(x0,x1) for y in(y0,y1)])@M.T;s.COL.append([p[:,0].min(),p[:,0].max(),p[:,1].min(),p[:,1].max(),z0+M[2,3],z1+M[2,3]])
    # ---- تعبئة خريطة الإضاءة
    def pack(s,S=4096,pad=2,mn=2):
        w=A(s.ch);tot=(w[:,0]*w[:,1]).sum();lo,hi=10.,math.sqrt(S*S/tot)*1.1;best=None
        def tryk(k):
            z=np.maximum(np.ceil(w*k),mn).astype(int);sw=z[:,0]<z[:,1];ww=np.where(sw,z[:,1],z[:,0])+pad*2;hh=np.where(sw,z[:,0],z[:,1])+pad*2
            if ww.max()>S: return None
            o=np.lexsort((-ww,-hh));X=np.zeros((len(z),2),int);sh=[];y=0
            for i in o:
                for q in sh:
                    if q[0]+ww[i]<=S and hh[i]<=q[2]: X[i]=q[0],q[1];q[0]+=ww[i];break
                else:
                    if y+hh[i]>S: return None
                    sh.append([ww[i],y,hh[i]]);X[i]=0,y;y+=hh[i]
                if len(sh)>60: sh=[q for q in sh if q[0]<S-6][-60:]
            return X+pad,z,sw
        for _ in range(12):
            k=(lo+hi)/2;r=tryk(k)
            if r: best=(k,r);lo=k
            else: hi=k
        s.ppm,(s.X,s.Z,s.SW)=best;s.S=S;return s.ppm
    def luv(s,L,cid):
        z=s.Z[cid].astype(float);l=.5+L*(z-1);l=l[:,::-1] if s.SW[cid] else l;return (l+s.X[cid])/s.S
    def out(s):   # مادة -> مصفوفات
        R={}
        for m,L in s.F.items():
            P,N,U,V,T=[],[],[],[],[];o=0
            for p,n,u,l,t,c,_ in L: P.append(p);N.append(n);U.append(u);V.append(s.luv(l,c));T.append(t+o);o+=len(p)
            R[m]=[np.concatenate(q) for q in(P,N,U,V,T)]
        return R

"""يولد خامات الجرانيت والخشب في tex/ (pip install numpy opencv-python)
  python make_stone.py"""
import numpy as np,cv2,sys,os
O=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
def save(p,im,q): open(p,'wb').write(cv2.imencode('.jpg',im,q)[1].tobytes())
rng=np.random.default_rng(4);N=1536   # 1.8m
def nz(sig,seed):
    a=np.random.default_rng(seed).standard_normal((N,N)).astype(np.float32);k=np.fft.fftfreq(N)[:,None]**2+np.fft.fftfreq(N)[None]**2
    b=np.fft.ifft2(np.fft.fft2(a)*np.exp(-2*(np.pi*sig)**2*k)).real;return (b-b.mean())/b.std()
H=os.path.dirname(os.path.abspath(__file__))
SRC=[cv2.imdecode(np.fromfile(H+'/مراجع/granite-%d.png'%i,np.uint8),0).astype(np.float32) for i in(1,2)]   # رقعتان من صورة وزرة قاعة 206، مفرودتان بمقياس 1.17 مم للبكسل
def quilt(seed,B=88,O=26):
    """خياطة رقع من الصورة الأصلية بدون فواصل، والناتج يتكرر من الجهتين"""
    r=np.random.default_rng(seed);st=B-O;n=N//st+1;T=st*n;o=np.zeros((T,T),np.float32);done=np.zeros((T,T),bool)
    def cut(e):   # أقل خط فرق
        c=e.copy()
        for y in range(1,len(c)): c[y]+=np.minimum(np.minimum(np.r_[1e9,c[y-1,:-1]],c[y-1]),np.r_[c[y-1,1:],1e9])
        k=np.zeros(len(c),int);k[-1]=c[-1].argmin()
        for y in range(len(c)-2,-1,-1): a=max(k[y+1]-1,0);k[y]=a+c[y,a:k[y+1]+2].argmin()
        return np.arange(e.shape[1])[None]>=k[:,None]
    for by in range(n):
        for bx in range(n):
            yi=(by*st+np.arange(B))%T;xi=(bx*st+np.arange(B))%T;cur=o[np.ix_(yi,xi)];d=done[np.ix_(yi,xi)];best=None
            for _ in range(60):
                S=SRC[r.integers(2)];y,x=r.integers(S.shape[0]-B),r.integers(S.shape[1]-B);q=S[y:y+B,x:x+B];e=((q-cur)**2*d).sum()
                if best is None or e<best[0]: best=(e,q)
            q=best[1];m=np.ones((B,B),bool);E=(q-cur)**2*d
            if d[B//2,:O].all(): m[:,:O]&=cut(E[:,:O])
            if d[:O,B//2].all(): m[:O]&=cut(E[:O].T).T
            if d[B//2,-O:].all(): m[:,-O:]&=cut(E[:,::-1][:,:O])[:,::-1]
            if d[-O:,B//2].all(): m[-O:]&=cut(E[::-1][:O].T).T[::-1]
            w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0);w=np.where(d,w,1);o[np.ix_(yi,xi)]=q*w+cur*(1-w);done[np.ix_(yi,xi)]=True
    return cv2.resize(o,(N,N),interpolation=cv2.INTER_AREA) if T!=N else o
Q=[quilt(1),quilt(2)]
def gran(base,con,tile,fn,q=0,neg=1.,pos=1.):
    z=(Q[q]-138)/34;z=np.where(z<0,z*neg,z*pos);im=np.array(base)[None,None]+(z*con)[...,None]*np.array([1,1.0,1.0])
    if tile:
        g=N//3;t=np.random.default_rng(9).uniform(-4,4,(3,3))
        for i in range(3):
            for j in range(3): im[i*g:(i+1)*g,j*g:(j+1)*g]+=t[i,j]
        for i in range(3):
            for w,c in((0,.55),(1,.78)):
                im[:,i*g+w]*=c
                if tile==1: im[i*g+w]*=c
    save(O+'/'+fn,im[...,::-1].clip(5,250).astype(np.uint8),[1,93])
gran((138,141,144),50,1,'g_floor.jpg',0);gran((140,144,145),47,2,'g_wall.jpg',1)
gran((160,143,117),11,0,'g_brown.jpg',0,2.0,.7);gran((84,81,74),8,0,'g_olive.jpg',1,1.6,.9);gran((13,14,16),2.0,0,'g_black.jpg',0,.5,1.4)
# walnut, horizontal grain
y=np.arange(1024);r=np.random.default_rng(3);g=np.zeros((1024,1024))
for k,s in((9,.35),(25,.3),(70,.2),(200,.15)):
    p=np.interp(y,np.linspace(0,1024,k),r.standard_normal(k));w=np.interp(y,np.linspace(0,1024,6),r.standard_normal(6))*14
    for x in range(0,1024): g[:,x]+=s*np.interp(y+w[x]*.6,y,p)
im=np.array([74,55,47])[None,None]*(1+.33*g[...,None]);save(O+'/wood.jpg',im[...,::-1].clip(10,190).astype(np.uint8),[1,92])

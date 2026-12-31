import cv2,numpy as np,math
rng=np.random.default_rng(11);_c={}
def R(n):
    if n not in _c: _c.clear();_c[n]=cv2.imread('ref/%d.jpg'%n)
    return _c[n]
def warp(n,q,w,h,s): return cv2.warpPerspective(cv2.GaussianBlur(R(n),(0,0),.8),cv2.getPerspectiveTransform(np.float32(q)*s,np.float32([(0,0),(w,0),(w,h),(0,h)])),(w,h),flags=cv2.INTER_AREA|0)
def flat(a,s,keep=.15): a=a.astype(np.float32);b=cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REFLECT);m=a.reshape(-1,3).mean(0);return a/np.maximum(b,4)*(m*(1-keep)+b*keep)
def save(n,a,q=92): cv2.imwrite('tex/%s.jpg'%n,a.clip(0,255).astype(np.uint8),[1,q])
def noise(n,o,seed,m=None):
    g=np.random.default_rng(seed);m=m or n;a=np.zeros((n,m),np.float32)
    for k in o: z=g.normal(size=(n//k+1,m//k+1)).astype(np.float32);z=z[:n//k,:m//k];z=np.pad(z,((2,2),(2,2)),mode='wrap');z=cv2.resize(z,((m//k+4)*k,(n//k+4)*k),interpolation=cv2.INTER_CUBIC)[2*k:2*k+n,2*k:2*k+m];a+=z*(k/o[0])**.75
    return (a-a.mean())/a.std()
T=256
# ---------- بلاط الرخام: كل بلاطة قطعة حقيقية من الصور
def lerp(L,y,ax):   # نقطة على خط متكسر
    P=sorted(L,key=lambda p:p[ax]);return float(np.interp(y,[p[ax] for p in P],[p[1-ax] for p in P]))
RW=[[(0,685),(340,635),(700,580),(1000,540)],[(0,838),(500,805),(1134,765)],[(0,995),(700,1005),(1134,1013)],[(50,1157),(300,1185),(700,1223),(1134,1265)],[(0,1310),(687,1437),(1134,1522)],[(0,1473),(500,1603),(917,1720),(1134,1780)],[(0,1636),(480,1800),(917,1958)]]
CL=[[(65,690),(55,1000),(40,1310),(30,1780)],[(193,660),(183,1000),(168,1340),(155,1845)],[(337,640),(330,820),(327,1000),(320,1370),(305,1740),(302,1905)],[(510,610),(505,805),(500,1000),(490,1400),(482,1800),(475,1980)],[(705,580),(697,795),(697,1005),(687,1437),(680,1880)],[(937,540),(932,780),(930,1010),(925,1480),(917,1958)]]
def cross(r,c):
    x=c[0][0]
    for _ in range(8): y=lerp(r,x,0);x=lerp(c,y,1)
    return x,y
def crop(n,q,s,ins=.045):
    q=np.float32(q);c=q.mean(0);q=c+(q-c)*(1-2*ins);a=warp(n,q,T,T,s);return flat(a,70,.12)
W_=[];BAD={(0,1),(0,3),(2,2),(2,3),(2,4),(1,3)}
for r in range(6):
    for k in range(5):
        if (r,k) in BAD: continue
        W_.append(crop(1641,[cross(RW[r],CL[k]),cross(RW[r],CL[k+1]),cross(RW[r+1],CL[k+1]),cross(RW[r+1],CL[k])],4))
sub=lambda i,a,b,c,d:cv2.resize(W_[i][a:b,c:d],(T,T),interpolation=cv2.INTER_CUBIC)
W_=[W_[i] for i in(0,1,2,3,4,7,8,9,14,15,18,19,20,21,22,23)]+[sub(13,72,256,0,184),sub(12,60,216,100,256),sub(16,90,256,60,226),sub(17,80,256,0,176)]
s=3.13
P98=[[(475,652),(665,650),(665,852),(480,852)],[(858,648),(1057,645),(1057,850),(858,850)],[(482,853),(664,853),(662,1045),(484,1046)],[(664,853),(857,851),(847,1046),(662,1045)],[(857,851),(1047,851),(1037,1047),(847,1046)],[(848,1248),(1065,1250),(1055,1452),(848,1443)],[(458,1435),(648,1440),(630,1615),(463,1608)],[(848,1445),(1050,1452),(1040,1635),(868,1630)]]
G_=[crop(1698,q,s) for q in P98]
P35=[[(500,820),(598,820),(598,945),(500,940)],[(672,820),(803,818),(803,955),(672,948)],[(803,818),(965,815),(965,962),(803,955)],[(683,685),(817,675),(817,815),(683,818)],[(505,1075),(605,1085),(600,1225),(500,1208)],[(805,1108),(950,1122),(942,1285),(800,1262)],[(780,1412),(905,1440),(905,1605),(770,1570)]]
B_=[crop(1635,q,4,.05) for q in P35];S_=[crop(1635,q,4) for q in([(143,665),(302,742),(298,918),(143,897)],[(143,897),(298,918),(285,1092),(130,1120)])]
def norm(a,rgb,k,c=1.): m=a.reshape(-1,3).mean(0);t=np.array(rgb[::-1],np.float32)*(1-k)+m*k*np.array(rgb).mean()/m.mean();return (a-m)*c+t
def var(a,i): a=a[::-1,::-1] if i&1 else a;return a[:,::-1] if i&2 else a
def sheet(L,n,m,joint,jw,seed,rgb,k,c):
    g=np.random.default_rng(seed);o=np.zeros((n*T,m*T,3),np.float32);bag=[]
    for i in range(n):
        for j in range(m):
            if not bag: bag=list(g.permutation(len(L)))
            t=norm(var(L[bag.pop()],int(g.integers(4))),rgb,k,c)*g.uniform(.95,1.045);t=t.copy()
            for w in range(jw): f=.55 if w==jw-1 else 1.;J=np.array(joint[::-1],np.float32);[t.__setitem__(ix,t[ix]*(1-f)+J*f) for ix in((w,),(T-1-w,),(slice(None),w),(slice(None),T-1-w))]
            o[i*T:i*T+T,j*T:j*T+T]=t
    return o
W2=W_+S_+[W_[i] for i in(17,18,9,15)]
save('mrw',sheet(W2+G_[:3],8,8,(176,164,144),2,3,(214,205,190),.45,1.15));save('mrp',cv2.resize(sheet(G_+S_+W_[::3],8,8,(178,158,134),2,5,(216,196,170),.40,1.2),(2048,2048)))
save('mrb',sheet(B_,4,4,(170,156,136),2,7,(206,196,182),.45,1.25))
f=sheet(W_[8:]+S_+B_[3:4]+G_[5:],4,4,(92,84,76),3,9,(204,196,184),.5,1.25);save('mrf',f)
cv2.imwrite('_mar.jpg',cv2.hconcat([cv2.resize(cv2.imread('tex/%s.jpg'%n),(700,700),interpolation=cv2.INTER_AREA) for n in('mrw','mrp','mrb','mrf')]),[1,85])
# ---------- جرانيت أسود
n=512;a=np.full((n,n,3),(17,16,16),np.float32);a+=(noise(n,(64,16,8),1)*1.6)[...,None];g=np.random.default_rng(3)
sp=np.zeros((n,n),np.float32)
for _ in range(900): x,y=g.integers(0,n,2);cv2.line(sp,(int(x),int(y)),(int(x+g.integers(-3,4)),int(y+g.integers(-3,4))),float(g.uniform(10,60)*(g.random()<.35)+8),1)
a+=cv2.GaussianBlur(sp,(0,0),.6)[...,None]*np.array((.95,1.,1.05));save('grb',a)
# ---------- بورسلان العيادة والتدريب 60سم
F=np.zeros((1024,1024,3),np.float32)
for i in range(4):
    t=np.full((512,512,3),(188,195,199),np.float32)+(noise(512,(128,32,8,4),i+30)*2.0)[...,None]-(np.exp(-(noise(512,(128,64,32),i+60)/.05)**2)*3)[...,None];t[:2]=t[-2:]=(118,128,136);t[:,:2]=t[:,-2:]=(118,128,136);F[(i//2)*512:(i//2)*512+512,(i%2)*512:(i%2)*512+512]=t
save('plf',F)
c=np.full((512,512,3),(178,190,194),np.float32)+(noise(512,(64,16,5),50)*1.1)[...,None];c[:9]=c[-9:]=(196,200,202);c[:,:9]=c[:,-9:]=(196,200,202);c[9:11]=c[-11:-9]=(120,124,128);c[9:-9,9:11]=c[9:-9,-11:-9]=(120,124,128);save('ce2',c)
# ---------- أخشاب
def tile(a,fx,fy):
    h,w=a.shape[:2];kx,ky=int(w*fx),int(h*fy);a=a.astype(np.float32);t=np.linspace(0,1,kx)[None,:,None];t=t*t*(3-2*t);b=a[:,:w-kx].copy();b[:,:kx]=a[:,:kx]*t+a[:,w-kx:]*(1-t);a=b;t=np.linspace(0,1,ky)[:,None,None];t=t*t*(3-2*t);b=a[:h-ky].copy();b[:ky]=a[:ky]*t+a[h-ky:]*(1-t);return b
def tone(a,rgb,c=1.): m=a.reshape(-1,3).mean(0);return (a-m)*c+np.array(rgb[::-1],np.float32)
d=warp(1702,[(330,1000),(640,1010),(1010,1720),(520,1800)],760,1300,s);d=tile(flat(d,160,.05),.16,.14);save('wlm',cv2.resize(tone(d,(168,140,119),1.25).clip(0,255),(512,1024),interpolation=cv2.INTER_AREA))
d=warp(1705,[(100,1860),(545,1712),(543,2010),(100,2040)],900,600,s);d=tile(flat(d,120,.05),.12,.14);save('wyl',cv2.resize(tone(d,(206,199,170),1.2).clip(0,255),(512,384),interpolation=cv2.INTER_AREA))
a=np.full((512,512,3),(134,176,205),np.float32)+(noise(512,(64,8,3),71)*2.4)[...,None];save('mdf',a)
u=noise(512,(8,4),80,512);u=cv2.resize(u[:32],(512,512),interpolation=cv2.INTER_CUBIC);w=noise(512,(128,64),81);x=np.arange(512)[None]/512;r=np.sin((x*9+w*.35)*2*np.pi);a=np.stack([88+u.T*0+r*9,136+r*11,186+r*10],-1)+(noise(512,(2,),82)*2)[...,None]+(np.repeat(noise(512,(4,2),83)[:1],512,0)*5)[...,None];save('pne',a)
# ---------- قماش عنابي ومخمل، وثقوب الكراسي
a=np.full((256,256,3),(34,18,104),np.float32)+(noise(256,(4,2),90)*7)[...,None];save('fab',a)
def nrm(h,k,fn): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(gx*gx+gy*gy+1);save(fn,(np.stack([1/l,gy/l,-gx/l],-1)*.5+.5)*255)
nrm(noise(256,(4,2),91),.6,'fab_n')
N=256;yy,xx=np.mgrid[0:N,0:N]/N
def holes(nm,k,r,base):   # أبيض=ثقب
    u=(xx*k)%1-.5;v=(yy*k)%1-.5;o=((xx*k+.5)%1-.5);p=((yy*k+.5)%1-.5);d=np.minimum(np.hypot(u,v),np.hypot(o,p));m=np.clip((r-d)*N/k/1.2+.5,0,1);save(nm,np.repeat(m[...,None]*255,3,2)*1+base*(1-m[...,None]),95)
holes('hol',4,.215,0)
print(len(W_),len(B_))

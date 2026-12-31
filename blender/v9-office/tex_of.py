# خامات الجناح: من صور المستخدم (خشب، رخام، مخمل) + مرسومة (تنجيد، نجوم، مشربية)
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(4);R=lambda n:cv2.imread('ref/%d.jpg'%n)
def warp(n,q,w,h): return cv2.warpPerspective(R(n),cv2.getPerspectiveTransform(np.float32(q),np.float32([(0,0),(w,0),(w,h),(0,h)])),(w,h),flags=cv2.INTER_AREA if 0 else cv2.INTER_CUBIC)
def flat(a,s,keep=.25):   # نشيل تدرج الإضاءة
    a=a.astype(np.float32);b=cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REFLECT);m=a.reshape(-1,3).mean(0);return a/np.maximum(b,4)*(m*(1-keep)+b*keep)
def tile(a,fx,fy):   # خلط الحواف عشان تتكرر بدون خط
    h,w=a.shape[:2];kx,ky=int(w*fx),int(h*fy);a=a.astype(np.float32)
    if kx: t=np.linspace(0,1,kx)[None,:,None];t=t*t*(3-2*t);b=a[:,:w-kx].copy();b[:,:kx]=a[:,:kx]*t+a[:,w-kx:]*(1-t);a=b
    if ky: t=np.linspace(0,1,ky)[:,None,None];t=t*t*(3-2*t);b=a[:h-ky].copy();b[:ky]=a[:ky]*t+a[h-ky:]*(1-t);a=b
    return a
def tone(a,rgb,c=1.0): a=a.astype(np.float32);m=a.reshape(-1,3).mean(0);return np.clip((a-m)*c+np.array(rgb[::-1],np.float32),0,255)
def save(n,a,w,h,q=90): cv2.imwrite('tex/%s.jpg'%n,cv2.resize(a.clip(0,255).astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA),[1,q])
# 1 جدار الجوز: تعريق طولي. نبني عرض 1.2م من قصّتين حادتين
a=R(1427)[3720:4340,1290:2080].astype(np.float32);a=flat(a,120,.1)
pr=cv2.resize(a,(790,620));p1=cv2.resize(pr,(1024,2048),interpolation=cv2.INTER_CUBIC);p2=cv2.resize(pr[::-1,::-1],(1024,2048),interpolation=cv2.INTER_CUBIC)
w_=np.concatenate([p1,p2],1);w_=tile(w_,.12,.18);
b=flat(R(1427)[2150:4400,60:800],140,.0);b=cv2.resize(b,(w_.shape[1],w_.shape[0]));w_=w_*(.75+.25*b/b.reshape(-1,3).mean(0));save('wal',tone(w_,(110,80,58),1.15),1024,1024)
# 2 سطح المكتب جوز لامع
d=warp(1427,[(2950,7215),(3700,8050),(4520,7760),(3880,6970)],1300,900);cv2.imwrite('dbg_desk.jpg',d);d=tile(flat(d,130,.05),.14,.2);save('walt',tone(d,(106,76,53),1.3),1024,768)
# 3 بلوط فاتح
M=cv2.getRotationMatrix2D((4000,7600),32,1);r=cv2.warpAffine(R(1418),M,(4536,8064));d=r[7330:7860,3560:4440];cv2.imwrite('dbg_oak.jpg',d);d=tile(flat(d,150,.1),.15,.2);save('oak',tone(d,(205,180,146),1.25),1024,512)
# 4 خشب السكرتير
d=R(1410)[6700:8000,2960:4350].transpose(1,0,2);d=tile(flat(d,200,.1),.12,.12);save('secw',tone(d,(144,114,82),1.2),1024,1024)
# 5 رخام الأرض البيج: بلاطة كاملة من 1419 بعد تعديل المنظور
s=3.13;T=warp(1419,[(452*s,2272*s),(672*s,2066*s),(938*s,2200*s),(764*s,2440*s)],640,640);cv2.imwrite('dbg_fl.jpg',T)
T2=warp(1435,[(948*s,2208*s),(1262*s,2196*s),(1118*s,2010*s),(880*s,2012*s)],640,640);cv2.imwrite('dbg_fl2.jpg',T2)
def noise(n,o,seed):
    g=np.random.default_rng(seed);a=np.zeros((n,n),np.float32)
    for k in o: z=g.normal(size=(n//k+3,n//k+3)).astype(np.float32);z=np.pad(z[:n//k,:n//k],((0,2),(0,2)),mode='wrap');a+=cv2.resize(z,(n+2*k,n+2*k),interpolation=cv2.INTER_CUBIC)[:n,:n]*(k/o[0])**.75
    return (a-a.mean())/a.std()
F=np.zeros((1024,1024,3),np.float32)
for i in range(4):
    t=flat(T if i%2==0 else T[::-1],40,.05);t=cv2.resize(t,(512,512));t=np.rot90(t,i).copy();t=tone(t,(204,193,170),1.5);n=noise(512,(128,64,32,16,8,4),i+3);v=np.exp(-(noise(512,(170,85,40),i+20)/.05)**2);t+=(n*3.2-v*7)[...,None];t[:2]=t[-2:]=(118,130,140);t[:,:2]=t[:,-2:]=(118,130,140);F[(i//2)*512:(i//2)*512+512,(i%2)*512:(i%2)*512+512]=t
save('flm',F,1024,1024)
F=np.zeros((1024,1024,3),np.float32)
for i in range(4): t=np.full((512,512,3),(205,207,208),np.float32)+(noise(512,(128,32,8,3),i+40)*2.0)[...,None];t[:2]=t[-2:]=(120,130,136);t[:,:2]=t[:,-2:]=(120,130,136);F[(i//2)*512:(i//2)*512+512,(i%2)*512:(i%2)*512+512]=t
save('fls',F,1024,1024)
# 6 مخمل زيتي بقنوات (القناة 11سم) : من 1424
v=R(1424)[3100:4030,430:690];v=flat(v,60,.0);v=tile(cv2.resize(v,(560,1300)),.10,.2);v=cv2.resize(v,(512,1024));u=(np.arange(512)/512.);sh=(np.sin(np.pi*u)**.42)[None,:,None];v=tone(v,(92,95,62),1.3)*(.45+.62*sh);save('vel',v,512,1024)
def nrm(h,k,fn,w,hh):   # خريطة ميول من ارتفاع (تتكرر)
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(gx*gx+gy*gy+1);n=np.stack([1/l,gy/l,-gx/l],-1);cv2.imwrite('tex/%s.jpg'%fn,cv2.resize(((n*.5+.5)*255).astype(np.uint8),(w,hh),interpolation=cv2.INTER_AREA),[1,92])
nrm(np.repeat((np.sqrt(np.clip(1-(2*u-1)**2,0,1)))[None],1024,0)*30,1.,'vel_n',256,512)
# 7 جلد مبطن معينات: البني (خيط بلونه) والأسود (خيط ذهبي)
N=512;yy,xx=np.mgrid[0:N,0:N]/N
def quilt(nm,base,st,cell,sw,gr,lo=.5,wd=.085,lw=.0085):
    p=(xx+yy)%1.;q=(xx-yy)%1.;dp=np.minimum(p,1-p);dq=np.minimum(q,1-q);d=np.minimum(dp,dq);h=1-np.exp(-d/wd);h=h*(1+.25*np.sqrt(np.clip(dp*dq*4,0,1)));g=noise(N,(24,12,6,3),9)*gr
    nrm(cv2.GaussianBlur(h.astype(np.float32),(0,0),1.2)*26+g*.5,1.,nm+'_n',512,512)
    c=np.array(base[::-1],np.float32)[None,None]*(lo+(1.05-lo)*np.clip(h,0,1.15))[...,None]+(g*2.2)[...,None]
    L=np.where(dp<dq,(xx-yy)*sw,(xx+yy)*sw)%1.;m=(d<lw)*(L<.62);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None];c=c*(1-m)+np.array(st[::-1],np.float32)*m;save(nm,c,512,512,92)
quilt('qbr',(101,64,47),(130,86,64),.1,14,1.,.80,.045);quilt('qbk',(44,45,48),(206,156,66),.07,8,.8,.62,.07,.013);quilt('qgn',(106,118,78),(132,144,100),.12,14,1.6,.72,.06)
g=noise(512,(24,12,6,3),12);nrm(g*1.6,1.,'lea_n',512,512)
# طيات جلد الكراسي السوداء
f=np.zeros((512,512),np.float32)
for k in range(26): x0=rng.uniform(0,512);w=rng.uniform(5,14);a_=rng.uniform(.4,1);L_=rng.uniform(.25,.7);sl=rng.uniform(-.12,.12);Y=np.arange(512);X=x0+sl*Y+6*np.sin(Y/70+k);dx=(np.arange(512)[None]-X[:,None]+256)%512-256;f+=a_*np.exp(-(dx/w)**2)*np.clip(1-Y/512/L_,0,1)[:,None]
nrm(f*9+g*.8,1.,'ple_n',512,512)
# ألواح السقف 60سم
c=np.full((512,512,3),(200,204,206),np.float32)+(noise(512,(64,16,5),50)*1.0)[...,None];c[:7]=c[-7:]=(176,180,184);c[:,:7]=c[:,-7:]=(176,180,184);c[7:9]=c[-9:-7]=(96,100,106);c[:,7:9]=c[:,-9:-7]=(96,100,106);save('cei',c,512,512)
sc=noise(256,(64,16,8,4),77);

import cv2,numpy as np
o=np.load('ban_raw.npy');PH,PW4=o.shape[:2];PW=PW4//4
u=((np.arange(PW4)%PW)+.5)/PW;pi=np.arange(PW4)//PW;d=np.array([.0165,.0135,.0135,.006])[pi]*4*u*(1-u);yt=np.full(PW4,.0085);yb=.9935-d
v=(np.arange(PH)+.5)[:,None]/PH;my=((yt+v*(yb-yt))*PH).astype(np.float32);mx=(np.broadcast_to((pi*PW+PW*(.006+.988*u))[None],my.shape)).astype(np.float32)
o=cv2.remap(o,mx,my,cv2.INTER_CUBIC).astype(np.float32);k=PW4/1600.   # مقياس المعاينة
def R(x0,y0,x1,y1): return tuple(int(t*k) for t in(x0,y0,x1,y1))
# الإضاءة: توحيد خلفية الورق
hsv=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV);sm=cv2.resize(o,(200,161),interpolation=cv2.INTER_AREA);hs=cv2.cvtColor(sm.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)
Y,X=np.mgrid[0:161,0:200];x=X/200*2-1;y=Y/161*2-1;m=(hs[...,1]<52)&(hs[...,2]>95);m[76:93,3:42]=False;m[100:142]=False
Ph=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,x*y,y*y,x**3],-1)
F=Ph(x[m],y[m]);L=np.log(sm.max(-1)[m]+1);w=np.ones(len(L))
for _ in range(12): c=np.linalg.lstsq(F*w[:,None],L*w,rcond=None)[0];r=L-F@c;w=1/(1+(r/.05)**2)
yy,xx=np.mgrid[0:PH,0:PW4].astype(np.float32);fit=np.exp(Ph(xx/PW4*2-1,yy/PH*2-1)@c);g=np.clip(212/fit,.85,1.6)[...,None].astype(np.float32);print('gain',g.min(),g.max());o=o*g
# شيل خط الشريط الرمادي الملصوق وبيانات التواصل وظل الفواصل
def wipe(r,lum=60):   # تعبئة من حول المنطقة (الكتابة الغامقة حولها ما تدخل)
    x0,y0,x1,y1=R(*r);p=int(46*k);X0,Y0,X1,Y1=max(x0-p,0),max(y0-p,0),min(x1+int(4*k),PW4),min(y1+p,PH);S=16
    c=o[Y0:Y1,X0:X1].clip(0,255);h,w=c.shape[:2];M=np.zeros((h,w),np.uint8);M[y0-Y0:y1-Y0,x0-X0:x1-X0]=1;lu=c.min(-1);M|=(lu<np.median(lu)*.86).astype(np.uint8);M=cv2.dilate(M,np.ones((9,9)))
    wt=(1-M)[...,None].astype(np.float32);den=cv2.resize(wt,(w//S,h//S),interpolation=cv2.INTER_AREA);num=cv2.resize(c*wt,(w//S,h//S),interpolation=cv2.INTER_AREA);sc=(num/np.maximum(den,.02)[...,None] if den.ndim==2 else num/np.maximum(den,.02)).clip(0,255).astype(np.uint8);hm=((den if den.ndim==2 else den[...,0])<.25).astype(np.uint8)
    f=cv2.inpaint(sc,hm,6,cv2.INPAINT_NS);f=cv2.GaussianBlur(f.astype(np.float32),(0,0),2.2);C=cv2.resize(f,(w,h),interpolation=cv2.INTER_CUBIC);nz=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(h,w)).astype(np.float32),(0,0),2)*7
    e=np.zeros((h,w),np.float32);e[y0-Y0+16:y1-Y0-16,x0-X0+(0 if x0<20 else 16):x1-X0-16]=1
    if y1>=PH-20: e[-20:]=e[-60:-40]
    e=cv2.GaussianBlur(e,(0,0),8)[...,None];o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-e)+(C+nz[...,None])*e
wipe((4,1118,394,1289));wipe((14,618,344,752))
from PIL import Image,ImageDraw,ImageFilter
_ns={};exec(open('art10.py').read().split('# ---- بوستر حمى الضنك')[0],_ns)
t=Image.new('RGB',(PW4,int(120*k)),(255,255,255));_ns['tx'](ImageDraw.Draw(t),(int(178*k),int(60*k)),'اليوم الوطني السعودي',int(29*k),(0,0,0),_ns['AB']);t=1-np.asarray(t.filter(ImageFilter.GaussianBlur(3.4))).astype(np.float32)[...,:1]/255
y0=int(592*k);o[y0:y0+len(t)]=o[y0:y0+len(t)]*(1-t*.86)+np.array((92,132,38),np.float32)*t*.86
for i in range(5):   # الخط الرمادي بين الألواح: تعويض خفيف
    if i in(1,2,3):
        c_=i*PW;w=26;a,b=o[:,c_-w-4:c_-w].mean(1,keepdims=True),o[:,c_+w:c_+w+4].mean(1,keepdims=True);t=np.linspace(0,1,2*w)[None,:,None];o[:,c_-w:c_+w]=np.maximum(o[:,c_-w:c_+w],(a*(1-t)+b*t)*.97)
# حدة خفيفة للحبر فقط، ودفء بسيط
bl=cv2.GaussianBlur(o,(0,0),4.2);o=o+(o-bl)*.35;o=((o/255).clip(0,1)**1.06*255)*np.array((.965,.995,1.02),np.float32);o=o.clip(0,255)
im=cv2.resize(o,(2048,1652),interpolation=cv2.INTER_AREA)
old=cv2.imread('tex/bnr.jpg') if __import__('os').path.exists('ed.png')==False else None
if old is not None: cv2.imwrite('ed.png',old[1454:])
ed=cv2.imread('ed.png')[:,:1500];out=np.full((2048,2048,3),200,np.uint8);out[:1652]=im;out[1652:]=cv2.resize(ed,(1652,396),interpolation=cv2.INTER_AREA).repeat(1,0)[:, :2048] if 0 else cv2.copyMakeBorder(cv2.resize(ed,(1652,396),interpolation=cv2.INTER_AREA),0,0,0,396,cv2.BORDER_REPLICATE)
cv2.imwrite('tex/bnr.jpg',out,[1,90]);cv2.imwrite('b2.jpg',cv2.resize(out[:1652],(1600,1290),interpolation=cv2.INTER_AREA))

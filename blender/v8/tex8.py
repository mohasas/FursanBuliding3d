# خامات الداخل: رخام وسجاد وورق جدران، وأطلس اللوحات والملصقات (نصوص عامة، بدون صور أشخاص ولا شعارات)
import numpy as np,cv2,json,math,random,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
O='/mnt/user-data/outputs/v8/tex/';FD='/home/claude/w/node_modules/@fontsource/'
def fnt(fam,w,sub='arabic'):
    p='fonts/%s-%s-%d.ttf'%(fam,sub,w)
    if not os.path.exists(p): f=TTFont(FD+'%s/files/%s-%s-%d-normal.woff2'%(fam,fam,sub,w));f.flavor=None;f.save(p)
    return p
random.seed(5);rng=np.random.default_rng(5)
def noise(n,cells,oct=5,seed=0,per=.55):   # ضجيج دوري
    r=np.random.default_rng(seed);out=np.zeros((n,n),np.float32);a=1;s=0;c=cells
    for _ in range(oct):
        g=r.random((c,c)).astype(np.float32);x=np.arange(n)*c/n;i=x.astype(int);f=x-i;f=f*f*(3-2*f);j=(i+1)%c
        gx=g[:,i]*(1-f)+g[:,j]*f;out+=a*(gx[i]*(1-f)[:,None]+gx[j]*f[:,None]);s+=a;a*=per;c=min(c*2,n)
    return out/s
def save(n,a): cv2.imwrite(O+n+'.png',np.clip(a,0,255).astype(np.uint8)[...,::-1])
def veins(n,seed,cells=3,w=.022,warp=.13):
    a=noise(n,cells,6,seed);wx=(noise(n,4,4,seed+1)-.5)*warp*n;wy=(noise(n,4,4,seed+2)-.5)*warp*n;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
    a=cv2.remap(a,(xx+wx)%n,(yy+wy)%n,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);v=1-np.clip(np.abs(a-.5)/w,0,1);return v**1.6
def tiles(base,n,nx,ny,joint,jcol,seed,off=False,flip=True,var=.05):   # يقص بلاطات مختلفة من لوح واحد ويرصها
    r=np.random.default_rng(seed);out=np.zeros_like(base);w,h=n//nx,n//ny
    for j in range(ny):
        for i in range(nx):
            x,y=r.integers(0,n-w),r.integers(0,n-h);t=base[y:y+h,x:x+w]
            if flip and r.random()<.5: t=t[:,::-1]
            if flip and r.random()<.5: t=t[::-1]
            t=t*(1+(r.random()-.5)*2*var);X=(i*w+(w//2 if off and j%2 else 0))%n
            for k in range(2):
                a=X-k*n
                if a+w>0 and a<n: s0=max(0,-a);out[j*h:(j+1)*h,max(a,0):min(a+w,n)]=t[:,s0:s0+min(a+w,n)-max(a,0)]
            for q in range(joint):
                out[j*h+q,max(X,0):min(X+w,n)]=jcol;out[j*h:(j+1)*h,(X+q)%n]=jcol
    return out
n=1024
def marb(c0,c1,cv,seed,w1=.02,k=.75,cells=3):
    cl=noise(n,cells,6,seed+9)[...,None];b=np.array(c0,np.float32)*(1-cl)+np.array(c1,np.float32)*cl;v=np.maximum(veins(n,seed,cells,w1),.55*veins(n,seed+5,cells*2,w1*.7))[...,None]*k*(.35+.9*noise(n,3,3,seed+20)[...,None]);return b*(1-v)+np.array(cv,np.float32)*v
save('wmar',tiles(marb((246,247,246),(222,226,228),(126,134,140),11,.026,.85),n,4,6,2,(188,190,190),3,True))        # رخام أبيض 2.4م، بلاط 60×40
save('wmarw',tiles(marb((247,247,245),(226,229,230),(112,120,126),31,.030,.95),n,4,4,2,(196,197,196),4,False))       # رخام الجدران
save('gmar',tiles(marb((24,52,43),(12,30,25),(96,138,122),51,.020,.60,4),n,2,8,1,(10,20,17),6,False,True,.12))      # رخام أخضر
save('bmar',tiles(marb((240,222,196),(226,200,172),(168,132,102),71,.030,.62),n,4,4,2,(196,176,150),8,False,True,.07)) # رخام بيج للحمامات
# خشب أرضية المسرح
def planks(cols,nx,seed,dark=.55):
    r=np.random.default_rng(seed);out=np.zeros((n,n,3),np.float32);g=noise(n,4,6,seed);st=cv2.resize(r.random((n,16)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC);h=n//nx
    for j in range(nx):
        o=r.integers(0,n);c=np.array(cols[r.integers(0,len(cols))],np.float32);row=np.roll(cv2.resize(r.random((h//2,9)).astype(np.float32),(n,h),interpolation=cv2.INTER_CUBIC),o,1);fine=np.roll(cv2.resize(r.random((h,40)).astype(np.float32),(n,h),interpolation=cv2.INTER_LINEAR),o,1)
        out[j*h:(j+1)*h]=c*(.78+.30*row+.16*fine)[...,None];out[j*h:j*h+1]*=dark
        for q in(o%n,(o+n//2)%n): out[j*h:(j+1)*h,q:q+1]*=dark
    return out
save('lam',planks([(168,152,134),(150,136,120),(184,170,152),(134,120,106),(160,148,136)],12,3))
# ورق جدران فضي مخرّش
a=noise(n,6,6,90);b=cv2.GaussianBlur(noise(n,24,4,91),(0,0),1);sx=np.roll(a,3,1)-np.roll(a,-3,1);sy=np.roll(b,2,0)-np.roll(b,-2,0);k=np.clip(.5+sx*3.2+sy*2.2+(a-.5)*.9,0,1)[...,None];save('wpap',np.array((150,151,152))*(1-k)+np.array((226,226,224))*k)
# ---------- سجاد المصلى: زخرفة نباتية أصلية على أزرق رمادي مع كنار
def carpet():
    S=2;N=n*S;im=Image.new('RGB',(N,N),(116,134,156));d=ImageDraw.Draw(im);cr=(214,204,180);nv=(44,52,72);br=(128,100,72);lt=(160,174,190)
    def flower(x,y,r,c1,c2,k=8,a0=0):
        for i in range(k):
            a=a0+2*math.pi*i/k;px,py=x+math.cos(a)*r*.62,y+math.sin(a)*r*.62;q=r*.36
            for ox in(-N,0,N):
                for oy in(-N,0,N):
                    if -r<px+ox<N+r and -r<py+oy<N+r: d.ellipse((px+ox-q,py+oy-q,px+ox+q,py+oy+q),fill=c1)
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                if -r<x+ox<N+r and -r<y+oy<N+r: d.ellipse((x+ox-r*.4,y+oy-r*.4,x+ox+r*.4,y+oy+r*.4),fill=c2)
    def scroll(x,y,r,a0,t,c,w):
        P=[(x+math.cos(a0+q*t*.23)*r*(1-q/26),y+math.sin(a0+q*t*.23)*r*(1-q/26)) for q in range(24)]
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                Q=[(p+ox,q+oy) for p,q in P]
                if any(-20<p<N+20 and -20<q<N+20 for p,q in Q): d.line(Q,fill=c,width=w,joint='curve')
    Y0=int(N*.27);R=random.Random(4);bh=N-Y0
    for i in range(7):
        for j in range(5):
            x=(i+(j%2)*.5)*N/7;y=Y0+(j+.5)*bh/5;scroll(x+40,y,86,R.random()*6.3,1 if (i+j)%2 else -1,nv,9);scroll(x-30,y+30,64,R.random()*6.3,-1 if (i+j)%2 else 1,cr,7);scroll(x,y-44,46,R.random()*6.3,1,br,6)
            for q in range(5): a=R.random()*6.3;rr=R.uniform(60,110);flower(x+math.cos(a)*rr,y+math.sin(a)*rr,R.uniform(14,22),R.choice((cr,lt,nv)),R.choice((br,nv,cr)),6,a)
    for i in range(7):
        for j in range(5): x=(i+(j%2)*.5)*N/7;y=Y0+(j+.5)*bh/5;flower(x,y,52,cr,nv,10);flower(x,y,30,br,cr,8,.3)
    d.rectangle((0,0,N,Y0),fill=(178,166,142));bw=Y0
    for y,h,c in((0,.05,nv),(.05,.03,cr),(.08,.05,br),(.87,.05,br),(.92,.03,cr),(.95,.05,nv)): d.rectangle((0,y*bw,N,(y+h)*bw),fill=c)
    for i in range(10):
        x=(i+.5)*N/10;y=bw*.5;c=nv if i%2 else br
        P=[(x+math.cos(a)*(118 if k%2 else 74)*.82,y+math.sin(a)*(118 if k%2 else 74)) for k,a in enumerate([2*math.pi*q/16 for q in range(16)])];d.polygon(P,fill=c);flower(x,y,50,cr,(116,134,156),8);flower(x+N/20,y-60,22,nv,cr,6);flower(x+N/20,y+60,22,nv,cr,6)
    a=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(np.float32);return a*(.86+.26*noise(n,256,2,7)[...,None])*.93
save('carp',carpet())
def redc():
    im=Image.new('RGB',(n,n),(142,22,24));d=ImageDraw.Draw(im);go=(206,170,104);dk=(66,10,18)
    for i in range(8):
        for j in range(8):
            x,y=(i+.5)*128,(j+.5)*128;s=44 if (i+j)%2 else 30;d.polygon([(x,y-s),(x+s,y),(x,y+s),(x-s,y)],fill=dk,outline=go);d.ellipse((x-12,y-12,x+12,y+12),fill=go)
    for q in range(0,n,128): d.line((q,0,q,n),fill=(110,14,20),width=5);d.line((0,q,n,q),fill=(110,14,20),width=5)
    return np.asarray(im).astype(np.float32)*(.86+.26*noise(n,256,2,8)[...,None])
save('carr',redc())
# ---------- ميدالية الاستقبال: ضفائر أبيض وأسود وحلقات
def medal():
    N=4096;c=N/2;im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);R=N*.485
    def ring(r0,r1,v): d.ellipse((c-r1,c-r1,c+r1,c+r1),fill=v);d.ellipse((c-r0,c-r0,c+r0,c+r0),fill=0)
    d.ellipse((c-R,c-R,c+R,c+R),fill=0);L=[]
    def band(cx,cy,r,w,v,wb): 
        d.ellipse((cx-r-w/2-wb,cy-r-w/2-wb,cx+r+w/2+wb,cy+r+w/2+wb),outline=0,width=int(wb*2+w));d.ellipse((cx-r-w/2,cy-r-w/2,cx+r+w/2,cy+r+w/2),outline=v,width=int(w))
    k=8
    for i in range(k): a=2*math.pi*i/k;band(c+math.cos(a)*R*.47,c+math.sin(a)*R*.47,R*.36,R*.052,255,R*.020)
    for i in range(k):   # تشابك: نعيد نصف كل حلقة فوق جارتها
        a=2*math.pi*i/k;cx,cy=c+math.cos(a)*R*.47,c+math.sin(a)*R*.47;r=R*.36;w=R*.052;b0=math.degrees(a)+20;bb=(cx-r-w/2,cy-r-w/2,cx+r+w/2,cy+r+w/2);e=R*.020;d.arc((bb[0]-e,bb[1]-e,bb[2]+e,bb[3]+e),b0,b0+100,fill=0,width=int(w+2*e));d.arc(bb,b0-3,b0+103,fill=255,width=int(w))
    for r,w in((.255,.045),(.105,.04)): d.ellipse((c-R*r,c-R*r,c+R*r,c+R*r),outline=255,width=int(R*w))
    for r0,r1 in((.885,.93),(.985,1.0)): d.ellipse((c-R*r1,c-R*r1,c+R*r1,c+R*r1),outline=255,width=int(R*(r1-r0)))
    m=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(np.float32)[...,None]/255;yy,xx=np.mgrid[0:n,0:n];rr=np.hypot(xx-n/2,yy-n/2)[...,None]/n
    w=marb((248,248,247),(230,232,233),(140,146,150),11,.022,.6);k_=marb((22,26,25),(12,16,15),(90,100,98),51,.016,.45,4);a=k_*(1-m)+w*m;return np.where(rr>.4855,w,a)
save('medal',medal())
# ================= الأطلس
FA=lambda s,w=700,f='tajawal':ImageFont.truetype(fnt(f,w),int(s));FL=lambda s,w=700,f='tajawal':ImageFont.truetype(fnt(f,w,'latin'),int(s))
PU,GR,WH,DK=(98,38,116),(146,190,52),(255,255,255),(40,40,46);IT={}
def item(k,w,h,ppm,bg=WH): im=Image.new('RGB',(max(4,round(w*ppm)),max(4,round(h*ppm))),bg);IT[k]=[im,w,h];return im,ImageDraw.Draw(im)
def T(d,xy,t,f,c,an='mm',mw=None):
    if mw:
        while d.textlength(t,font=f,direction='rtl')>mw and f.size>8: f=ImageFont.truetype(f.path,int(f.size*.94))
    d.text(xy,t,font=f,fill=c,anchor=an,direction='rtl')
def book(d,x,y,s,c,w=None):   # كتاب مفتوح مبسط (ليس الشعار الرسمي)
    w=w or max(2,int(s*.09))
    for g in(-1,1): d.line([(x,y+s*.36),(x+g*s*.5,y+s*.20),(x+g*s*.5,y-s*.40),(x,y-s*.24),(x,y+s*.36)],fill=c,width=w,joint='curve')
def rr(d,b,r,f,o=None,w=0): d.rounded_rectangle(b,r,fill=f,outline=o,width=w)
# لوحات الغرف: زجاج شفاف وعنابي
for k,a,b in [('r_adm','إدارة القبول والتسجيل','المرحلة المتوسطة والثانوية'),('r_admp','وحدة القبول والتسجيل','المرحلة الابتدائية'),('r_sup','المشرف العام',''),('r_grd','حارس أمن',''),('r_gift','موهبة',''),('r_coun','الموجه الطلابي',''),('r_spec','التربية الخاصة','الموجه الطلابي'),('r_clin','العيادة الطبية',''),('r_wc','دورة مياه',''),('r_lab','معمل الروبوت',''),('r_fin','الإدارة المالية',''),('r_meet','غرفة الاجتماعات',''),('r_water','مستودع المياه',''),('r_store','مستودع',''),('r_park','المواقف',''),('r_c1','تعليم مساند ١',''),('r_c2','تعليم مساند ٢',''),('r_court','الساحة',''),('r_ctrl','غرفة التحكم',''),('r_train','قاعة تدريب','')]:
    im,d=item(k,.42,.095,900,(232,234,236));W,H=im.size;d.rectangle((W*.80,H*.12,W*.97,H*.88),fill=(142,28,76));book(d,W*.885,H*.5,H*.42,WH)
    if b: T(d,(W*.41,H*.34),a,FA(H*.34,800),(142,28,76),mw=W*.72);T(d,(W*.41,H*.70),b,FA(H*.30),(142,28,76),mw=W*.72)
    else: T(d,(W*.41,H*.5),a,FA(H*.46,800),(142,28,76),mw=W*.72)
    for x in(.025,.985): d.ellipse((W*x-6,H*.5-6,W*x+6,H*.5+6),fill=(110,112,116))
FLO=['الدور الأرضي','الدور الأول','الدور الثاني','الدور الثالث','الدور الرابع','الدور الخامس']
for s,sn in(('S','المرحلة الثانوية'),('M','المرحلة المتوسطة'),('P','المرحلة الابتدائية')):
    for i,fl in enumerate(FLO):
        im,d=item('f_%s%d'%(s,i),.40,.13,640,PU);W,H=im.size;d.polygon([(0,0),(W*.24,0),(W*.33,H),(0,H)],fill=GR);d.line((W*.24,0,W*.33,H),fill=WH,width=3);book(d,W*.13,H*.48,H*.46,WH);T(d,(W*.64,H*.29),sn,FA(H*.27),WH,mw=W*.6);T(d,(W*.64,H*.66),fl,FA(H*.42,800),WH,mw=W*.6)
im,d=item('qr',.16,.22,420,PU);W,H=im.size;T(d,(W/2,H*.17),'قيّم خدماتنا',FA(H*.13,800),WH);rr(d,(W*.2,H*.32,W*.8,H*.78),4,WH);[d.rectangle((W*.24+i*W*.065,H*.35+j*H*.05,W*.24+(i+.8)*W*.065,H*.35+(j+.8)*H*.05),fill=DK) for i in range(8) for j in range(8) if random.random()<.5]
def poster(k,w,h,bg,L,ppm=330,deco=None):
    im,d=item(k,w,h,ppm,bg);W,H=im.size
    if deco: deco(d,W,H)
    for y,t,s,c,wt in L: T(d,(W/2,H*y),t,FA(H*s,wt),c,mw=W*.88)
    return im
def dots(c):
    def f(d,W,H):
        R=random.Random(W)
        for i in range(26): x,y,r=R.random()*W,R.random()*H,R.uniform(.01,.05)*W;d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    return f
def waves(c1,c2):
    def f(d,W,H): d.pieslice((-W*.5,H*.72,W*.9,H*1.5),180,360,fill=c1);d.pieslice((W*.2,H*.78,W*1.7,H*1.6),180,360,fill=c2)
    return f
poster('p_back',.62,.86,(92,52,150),[(.16,'العودة',.15,(255,214,60),800),(.32,'للمدرسة',.15,(255,214,60),800),(.50,'نبدأ بشغف، ونتعلم بإبداع',.055,WH,700)],deco=waves((255,186,40),(70,36,120)))
poster('p_green',.62,.86,(108,192,82),[(.20,'التعلّم',.13,WH,800),(.35,'رحلة ممتعة',.11,WH,800),(.52,'اقرأ، اسأل، جرّب',.07,(28,84,40),700)],deco=waves((66,150,60),(180,220,90)))
poster('p_teal',.62,.86,(20,142,140),[(.18,'النظافة',.13,WH,800),(.33,'من الإيمان',.11,WH,800),(.52,'مدرستنا بيتنا الثاني',.065,(230,250,240),700)],deco=waves((10,104,110),(90,196,170)))
poster('p_blue',.62,.86,(38,86,170),[(.17,'كن مبادرًا',.13,WH,800),(.34,'تطوّع وساعد غيرك',.075,(210,230,255),700),(.48,'الأثر يبقى',.10,(255,214,60),800)],deco=waves((24,58,128),(90,150,220)))
poster('p_vio',.62,.86,(64,48,136),[(.16,'تفوّقك يبدأ',.10,WH,800),(.29,'من عادة يومية',.10,WH,800),(.45,'عشر دقائق قراءة كل يوم',.06,(226,216,255),700)],deco=waves((255,150,40),(120,90,200)))
poster('p_tag',.62,.20,(178,48,120),[(.5,'إعلانات المدرسة',.52,WH,800)])
def paper(k,w,h,ttl,col,n_=9,ppm=300):
    im,d=item(k,w,h,ppm,(250,250,248));W,H=im.size;d.rectangle((0,0,W,H*.13),fill=col);T(d,(W/2,H*.065),ttl,FA(H*.075,800),WH,mw=W*.85);R=random.Random(k)
    for i in range(n_): y=H*(.2+.72*i/n_);d.rounded_rectangle((W*.08+W*.3*R.random()*(i%3==2),y,W*.92,y+H*.022),2,fill=(188,190,196))
paper('p_vis',.70,.95,'رؤيتنا',(142,28,76),4);im=IT['p_vis'][0];d=ImageDraw.Draw(im);W,H=im.size;d.rectangle((0,H*.13,W,H),fill=(250,250,248));[T(d,(W/2,H*y),t,FA(H*.10,800),(98,38,116)) for y,t in((.36,'تعليم متميز'),(.54,'منافس'),(.72,'بنّاء'))]
paper('p_val',.70,.95,'قيمنا',(98,38,116),4);im=IT['p_val'][0];d=ImageDraw.Draw(im);d.rectangle((0,H*.13,W,H),fill=(250,250,248));[T(d,(W/2,H*y),t,FA(H*.10,800),(66,110,30)) for y,t in((.36,'الأمانة'),(.54,'المسؤولية'),(.72,'الإتقان'))]
paper('p_sched',.42,.30,'جدول الأسبوع',(122,92,196),0,420);im=IT['p_sched'][0];d=ImageDraw.Draw(im);W,H=im.size;[d.rectangle((W*(.06+.147*i),H*(.2+.15*j),W*(.06+.147*i)+W*.13,H*(.2+.15*j)+H*.12),fill=random.Random(i*7+j).choice(((255,214,120),(180,220,160),(170,200,240),(240,180,190),(226,214,250)))) for i in range(6) for j in range(5)]
paper('p_rule',.30,.42,'التعليمات',(60,64,72),9,420);paper('p_hlth',.62,.86,'التوعية الصحية',(20,128,84),10);paper('p_cert',.30,.22,'شهادة شكر',(170,130,50),4,520)
paper('ppr',.21,.297,'',(236,236,232),12,420)
# ملصقات الأرض
for k,a,b,c in(('s1','ابدأ','بابتسامة',(160,40,130)),('s2','كن','مستعدًا',(140,192,46)),('s3','اصنع','يومك',(160,40,130)),('s4','نحو عام','مميز',(140,192,46))):
    im,d=item(k,.46,.40,560,c);W,H=im.size;m=Image.new('L',im.size,0);md=ImageDraw.Draw(m);md.ellipse((2,H*.10,W*.70,H*.98),fill=255);md.ellipse((W*.22,2,W*.98,H*.80),fill=255);md.ellipse((W*.30,H*.28,W-2,H-2),fill=255);d.polygon([(W*.5,H*.07),(W*.42,H*.17),(W*.58,H*.17)],fill=WH);d.rectangle((W*.47,H*.17,W*.53,H*.23),fill=WH);T(d,(W*.5,H*.38),a,FA(H*.22,800),WH);T(d,(W*.5,H*.60),b,FA(H*.22,800),WH,mw=W*.8);book(d,W*.5,H*.83,H*.12,WH);IT[k].append(m)
# لوحات كبيرة
def welcome():
    im,d=item('welcome',3.4,2.2,300,WH);W,H=im.size;d.polygon([(0,0),(W,0),(W,H*.06),(W*.5,H*.16),(0,H*.05)],fill=(124,190,40));d.pieslice((-W*.2,H*.80,W*.7,H*1.5),180,360,fill=(124,190,40));d.pieslice((W*.3,H*.86,W*1.3,H*1.6),180,360,fill=(98,38,116));T(d,(W*.5,H*.34),'أهلًا وسهلًا ومرحبًا',FA(H*.125,800),(24,130,190));T(d,(W*.5,H*.52),'بصنّاع العلم وقادة المستقبل',FA(H*.085,700),(98,38,116));T(d,(W*.5,H*.65),'نتعلم، نلعب، ونكبر معًا',FA(H*.07,700),(90,140,30))
    for x,y,c in((.05,.56,(230,50,50)),(.10,.24,(250,190,40)),(.045,.30,(60,150,220)),(.90,.24,(250,190,40)),(.95,.56,(230,50,50)),(.955,.30,(60,150,220))):
        r=H*.075;X,Y=W*x,H*y;d.line((X,Y+r,X+W*.01,Y+r*3.4),fill=(130,130,130),width=3);d.ellipse((X-r*.85,Y-r,X+r*.85,Y+r),fill=c);d.ellipse((X-r*.45,Y-r*.65,X-r*.1,Y-r*.2),fill=tuple(min(255,v+70) for v in c))
    for i in range(12): c=[(230,60,60),(60,150,220),(250,190,40),(124,190,40)][i%4];x=W*(.06+.08*i);d.rounded_rectangle((x,H*.905,x+W*.062,H*.965),8,fill=c);[d.ellipse((x+W*q-7,H*.955,x+W*q+7,H*.955+14),fill=DK) for q in(.014,.048)]
welcome()
def primary():
    im,d=item('prim',2.9,1.05,330,PU);W,H=im.size;d.ellipse((W*.68,-H*.5,W*1.3,H*1.5),fill=(124,190,40));d.ellipse((W*.71,-H*.45,W*1.3,H*1.45),fill=(250,196,50));T(d,(W*.36,H*.30),'القسم الابتدائي',FA(H*.24,800),WH);T(d,(W*.36,H*.60),'الدور الأول والثاني',FA(H*.16),(232,216,244));d.polygon([(W*.17,H*.82),(W*.23,H*.74),(W*.23,H*.79),(W*.36,H*.79),(W*.36,H*.85),(W*.23,H*.85),(W*.23,H*.90)],fill=WH);book(d,W*.85,H*.5,H*.42,WH)
primary()
def mural():
    im,d=item('mural',4.2,1.0,330,(232,232,230));W,H=im.size;R=random.Random(3);bg=Image.new('L',(W,H),0);b=ImageDraw.Draw(bg)
    for x0,x1 in((0,.27),(.33,.52),(.72,.86),(.90,1)):
        b.rectangle((W*x0,H*.04,W*x1,H*.96),fill=255)
        for i in range(60): q=R.uniform(4,22);y=R.random()*H;X=W*(x0 if i%2 else x1);b.ellipse((X-q,y-q,X+q,y+q),fill=0)
    im.paste((52,52,56),(0,0),bg);l=Image.new('RGB',(W,H),(52,52,56));ld=ImageDraw.Draw(l)
    for i in range(240):
        x,y,r=R.random()*W,R.random()*H,R.uniform(14,60);a=R.randint(0,360);ld.arc((x-r,y-r,x+r,y+r),a,a+R.randint(120,280),fill=(176,176,176),width=2)
    im.paste(l,(0,0),bg);F=ImageFont.truetype(fnt('amiri',700),int(H*.62));d.text((W*.5+5,H*.42+6),'العِلمُ نورٌ',font=F,fill=(255,255,255),anchor='mm',direction='rtl',stroke_width=9,stroke_fill=(255,255,255));d.text((W*.5,H*.42),'العِلمُ نورٌ',font=F,fill=(46,112,48),anchor='mm',direction='rtl',stroke_width=2,stroke_fill=(46,112,48))
    for x in(.40,.425,.45,.60,.625,.65,.675): d.ellipse((W*x-13,H*.17-13,W*x+13,H*.17+13),fill=(126,20,28))
mural()
def plaque(): im,d=item('plaque',1.5,.75,420,(244,244,246));W,H=im.size;d.rectangle((6,6,W-6,H-6),outline=(150,130,80),width=5);book(d,W*.86,H*.38,H*.30,(98,38,116));T(d,(W*.42,H*.32),'مدارس الفرسان المكية الأهلية',FA(H*.13,800),DK,mw=W*.62);T(d,(W*.42,H*.55),'أهلًا بكم في مدرستكم',FA(H*.10),(98,38,116));d.line((W*.15,H*.74,W*.70,H*.74),fill=(150,130,80),width=3)
plaque()
for k,c,L in(('u_clin',GR,[(.16,'العيادة',.062,800),(.24,'الطبية',.062,800),(.36,'صحتك تهمنا',.036,700)]),('u_teach',(28,44,120),[(.16,'شكرًا',.075,800),(.26,'معلّمنا',.075,800),(.42,'معكم',.055,800),(.51,'نحقق طموحنا',.045,700)]),('u_vio',PU,[(.16,'مرحبًا بكم',.06,800),(.28,'في مدرستكم',.045,700)]),('u_blue',(30,120,170),[(.12,'شباب ممكّن',.062,800),(.22,'مستقبل واعد',.055,700)])):
    im,d=item(k,.80,2.0,270,c);W,H=im.size;d.ellipse((-W*.3,H*.62,W*1.3,H*1.4),fill=tuple(int(v*.72) for v in c));d.ellipse((W*.22,H*.66,W*.78,H*.88),fill=WH);book(d,W*.5,H*.77,H*.10,c);book(d,W*.5,H*.06,H*.045,WH);[T(d,(W*.5,H*y),t,FA(H*s,wt),WH,mw=W*.86) for y,t,s,wt in L]
def sign(k,w,h,bg,t,c=WH,ppm=520,arrow=0,s=.5,wt=800):
    im,d=item(k,w,h,ppm,bg);W,H=im.size;y=H*(.36 if arrow else .5);T(d,(W*.5,y),t,FA(H*(s if not arrow else s*.8),wt),c,mw=W*.86)
    if arrow: a,b=(W*.22,W*.78) if arrow>0 else (W*.78,W*.22);q=H*.09*(1 if arrow>0 else -1);d.line((a,H*.76,b,H*.76),fill=c,width=int(H*.07));d.polygon([(b+q*1.4,H*.76),(b-q*.6,H*.64),(b-q*.6,H*.88)],fill=c)
sign('toPray',.95,.55,(92,34,110),'إلى المصلى',arrow=1,s=.52);sign('toPrayL',.95,.55,(92,34,110),'إلى المصلى',arrow=-1,s=.52);sign('mgmt',2.6,.42,(104,26,30),'موقف خاص بالإدارة العامة',(236,196,110),330);sign('g_thea',1.3,.36,(92,34,110),'المسرح',arrow=0);sign('g_exit',1.6,.36,(18,122,70),'مخرج السيارات',arrow=0);sign('g_gen',.9,.28,(200,30,24),'غرفة المولد',arrow=0);sign('g_ele',.9,.28,(18,122,70),'المصعد والاستقبال');sign('g_cor',1.1,.28,(18,122,70),'الاستقبال');sign('g_bus',1.6,.36,(230,150,10),'مواقف الباصات',DK);sign('noshoes',.6,.4,(92,34,110),'ضع حذاءك هنا',s=.34);sign('wudu',.7,.26,(92,34,110),'الوضوء');sign('women',.1,.1,WH,'')
im,d=item('exit',.42,.17,520,(16,140,80));W,H=im.size;T(d,(W*.66,H*.5),'مخرج',FA(H*.55,800),WH);d.polygon([(W*.08,H*.5),(W*.24,H*.25),(W*.24,H*.42),(W*.38,H*.42),(W*.38,H*.58),(W*.24,H*.58),(W*.24,H*.75)],fill=WH)
im,d=item('nofire',.62,.22,620,(206,96,112));W,H=im.size;d.rectangle((5,5,W-5,H-5),outline=WH,width=3);T(d,(W*.5,H*.40),'الرجاء عدم استخدام المصعد',FA(H*.22,800),WH,mw=W*.8);T(d,(W*.5,H*.70),'في حالة الحريق',FA(H*.22,800),WH)
im,d=item('fdep',.44,.44,420,(206,208,210));W,H=im.size;d.rounded_rectangle((W*.12,H*.16,W*.88,H*.84),12,outline=(176,40,36),width=5);T(d,(W*.5,H*.38),'صندوق',FA(H*.18,800),(176,40,36));T(d,(W*.5,H*.62),'الإطفاء',FA(H*.18,800),(176,40,36))
im,d=item('elv',.24,1.0,520,(150,152,156));W,H=im.size;d.rectangle((W*.1,H*.03,W*.9,H*.20),fill=(16,10,10));d.text((W*.5,H*.115),'G',font=FL(H*.13,700),fill=(255,60,40),anchor='mm')
for i in range(6):
    y=H*(.30+.095*i);d.ellipse((W*.5-H*.036,y-H*.036,W*.5+H*.036,y+H*.036),fill=(214,216,220),outline=(90,92,96),width=4);d.text((W*.5,y),'54321G'[i],font=FL(H*.045,700),fill=DK,anchor='mm')
im,d=item('floor0',.20,.12,640,(14,8,8));W,H=im.size;d.text((W*.5,H*.5),'G',font=FL(H*.8,700),fill=(255,60,40),anchor='mm')
im,d=item('clockp',.9,.5,420,(12,14,18));W,H=im.size;d.rectangle((8,8,W-8,H-8),outline=(190,160,80),width=6);T(d,(W*.5,H*.24),'أوقات الصلاة',FA(H*.18,800),(240,210,120));[T(d,(W*(.90-.2*i),H*.52),t,FA(H*.10,700),WH) for i,t in enumerate(('الفجر','الظهر','العصر','المغرب','العشاء'))];[d.rounded_rectangle((W*(.90-.2*i)-W*.075,H*.66,W*(.90-.2*i)+W*.075,H*.86),6,fill=(40,14,12)) for i in range(5)]
im,d=item('mic_',.4,.3,300,(30,32,36));W,H=im.size;[d.rectangle((W*(.05+.09*i),H*.1,W*(.05+.09*i)+W*.05,H*.55),fill=(70,74,80)) for i in range(10)];[d.ellipse((W*(.05+.09*i),H*(.62+.12*j),W*(.05+.09*i)+W*.05,H*(.62+.12*j)+W*.05),fill=random.Random(i+j).choice(((230,60,50),(240,200,60),(80,200,90),(230,230,230)))) for i in range(10) for j in range(3)]
for i in range(1,31):
    t=''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(i));im,d=item('n%d'%i,.5,.5,120,(250,196,20));W,H=im.size;T(d,(W/2,H*.5),t,FA(H*.72,800),DK)
# زجاج مصنفر بزخرفة
def frost():
    im,d=item('frost',1.0,2.2,200,(206,220,216));W,H=im.size;s=W/4
    for i in range(-1,6):
        for j in range(-1,12):
            x,y=(i+.5*(j%2))*s,j*s*.86;P=[(x+math.cos(a)*s*(.52 if k%2 else .30),y+math.sin(a)*s*(.52 if k%2 else .30)) for k,a in enumerate([math.pi*q/6 for q in range(12)])];d.line(P+P[:1],fill=(172,190,188),width=7,joint='curve')
frost()
def fieldm():   # بساط مسابقة الروبوت
    im,d=item('field',2.0,1.1,260,(244,244,244));W,H=im.size;d.rectangle((0,0,W*.18,H),fill=(210,50,46));d.rectangle((W*.82,0,W,H),fill=(40,90,190));d.line([(W*.1,H*.2),(W*.45,H*.2),(W*.45,H*.75),(W*.9,H*.75)],fill=DK,width=12,joint='curve');d.line([(W*.3,0),(W*.3,H)],fill=(60,160,220),width=8);[d.rectangle((W*x,H*y,W*x+40,H*y+40),fill=c) for x,y,c in((.55,.2,(250,200,40)),(.65,.4,(60,170,80)),(.35,.55,(210,50,46)),(.7,.15,(40,90,190)))]
fieldm()
im,d=item('car_p',.52,.11,300,(248,248,248));W,H=im.size;d.rectangle((2,2,W-3,H-3),outline=DK,width=2)
im,d=item('bus_t',2.2,.30,240,(246,170,20));W,H=im.size;T(d,(W*.5,H*.5),'مدارس الفرسان المكية الأهلية',FA(H*.62,800),(70,30,90),mw=W*.92)
im,d=item('van_t',1.5,.26,240,(240,240,240));W,H=im.size;T(d,(W*.5,H*.5),'مدارس الفرسان المكية الأهلية',FA(H*.6,800),(98,38,116),mw=W*.92)
im,d=item('monit',.5,.3,300,(26,60,110));W,H=im.size;d.rectangle((0,H*.9,W,H),fill=(14,30,60));d.ellipse((W*.3,H*.2,W*.7,H*.7),fill=(44,96,160))
im,d=item('quran',.17,.24,640,(20,62,50));W,H=im.size;d.rectangle((W*.07,H*.05,W*.93,H*.95),outline=(206,170,84),width=5);d.ellipse((W*.22,H*.30,W*.78,H*.70),outline=(206,170,84),width=5);d.ellipse((W*.36,H*.40,W*.64,H*.60),fill=(206,170,84))
def art():
    im,d=item('tree',.6,.8,300,(236,230,214));W,H=im.size;d.rectangle((W*.47,H*.5,W*.53,H*.85),fill=(104,72,48));R=random.Random(2);[d.ellipse((x-r,y-r,x+r,y+r),fill=R.choice(((90,150,60),(130,180,70),(230,160,50),(200,80,60)))) for x,y,r in((W*.5+math.cos(a)*q,H*.36+math.sin(a)*q*.8,R.uniform(9,20)) for a,q in((R.random()*6.3,R.random()*W*.32) for _ in range(90)))]
art()

poster('p_yel',.62,.86,(250,186,30),[(.24,'العودة',.17,(70,50,140),800),(.42,'للدراسة',.15,(196,40,110),800),(.60,'نتعلم أفضل، ننجح أكثر',.055,(70,50,140),700)],deco=waves((92,52,150),(196,40,110)))
poster('p_bag',.62,.86,(74,52,150),[(.14,'تعليم متميز، منافس، بنّاء',.06,WH,800),(.86,'واصل حلمك',.06,WH,700)]);im=IT['p_bag'][0];d=ImageDraw.Draw(im);W,H=im.size;d.rounded_rectangle((W*.26,H*.32,W*.74,H*.74),26,fill=(96,196,224));d.rounded_rectangle((W*.34,H*.52,W*.66,H*.70),14,fill=(60,160,200));d.arc((W*.40,H*.24,W*.60,H*.40),180,360,fill=(60,160,200),width=9)
def cban():   # ستاند مقوس: رسمة عامة بلا صور أشخاص
    im,d=item('c_ban',2.6,2.05,260,(232,224,208));W,H=im.size
    for i in range(H): t=i/H;d.line((0,i,W,i),fill=(int(236-22*t),int(230-34*t),int(214-54*t)))
    R=random.Random(8);x=0
    while x<W: w=R.uniform(.03,.07)*W;h=R.uniform(.10,.30)*H;d.rectangle((x,H*.80-h,x+w,H*.80),fill=(196,176,146));x+=w*1.08
    d.polygon([(W*.74,H*.80),(W*.76,H*.38),(W*.80,H*.38),(W*.82,H*.80)],fill=(150,122,92));d.ellipse((W*.752,H*.44,W*.808,H*.52),fill=(232,224,208));d.rectangle((W*.86,H*.44,W*.90,H*.80),fill=(150,122,92));d.polygon([(W*.855,H*.44),(W*.88,H*.32),(W*.905,H*.44)],fill=(150,122,92))
    d.rectangle((0,H*.80,W,H),fill=(98,38,116));d.rectangle((0,H*.80,W,H*.815),fill=(124,190,40));book(d,W*.10,H*.13,H*.10,(98,38,116));T(d,(W*.42,H*.22),'مدارس الفرسان المكية الأهلية',FA(H*.085,800),(98,38,116),mw=W*.62);T(d,(W*.42,H*.36),'وطنٌ نفخر به',FA(H*.10,800),(60,110,50));T(d,(W*.5,H*.90),'أهلًا بكم في القسم الثانوي',FA(H*.07,800),WH)
cban()
def calg():   # خط أسود على جدار الكراج
    im,d=item('g_calg',3.0,2.2,170,(236,236,234));W,H=im.size
    for y,t,a in((.24,'العلم',.30),(.52,'نورٌ وضياء',.24),(.80,'والقراءة حياة',.18)): T(d,(W*.5,H*y),t,FA(H*a,800),(26,26,28),mw=W*.94)
calg()
sign('p_roof',.95,.22,PU,'للسلامة: ممنوع الصعود إلى السطح',s=.42)
im,d=item('p_dir',1.9,.95,330,PU);W,H=im.size;d.ellipse((-W*.24,-H*.3,W*.30,H*1.3),fill=(124,190,40));d.ellipse((-W*.27,-H*.25,W*.27,H*1.25),fill=(66,40,60));book(d,W*.88,H*.22,H*.24,WH);T(d,(W*.62,H*.46),'مدارس الفرسان العالمية',FA(H*.13,800),WH,mw=W*.56);T(d,(W*.62,H*.66),'القسم الابتدائي',FA(H*.12,700),(232,216,244),mw=W*.5);d.polygon([(W*.44,H*.85),(W*.50,H*.78),(W*.50,H*.83),(W*.62,H*.83),(W*.62,H*.87),(W*.50,H*.87),(W*.50,H*.92)],fill=WH)
# ---------- الرص
A=4096;names=sorted(IT,key=lambda k:-IT[k][0].size[1]);x=y=rowh=0;UV={};at=Image.new('RGB',(A,A),(128,128,128));mask=Image.new('L',(A,A),255);G=6
for k in names:
    im=IT[k][0];w,h=im.size
    if x+w+2*G>A: x=0;y+=rowh+2*G;rowh=0
    assert y+h+2*G<=A,(k,y);b=Image.new('RGB',(w+2*G,h+2*G));b.paste(im.resize((w+2*G,h+2*G)));b.paste(im,(G,G));at.paste(b,(x,y))
    if len(IT[k])>3: mask.paste(IT[k][3],(x+G,y+G))
    UV[k]=[(x+G)/A,(y+G)/A,(x+G+w)/A,(y+G+h)/A,IT[k][1],IT[k][2]];x+=w+2*G;rowh=max(rowh,h)
print('atlas used',y+rowh);HH=2048 if y+rowh<=2048 else 4096 if y+rowh>3072 else 3072
at=at.crop((0,0,A,HH));mask=mask.crop((0,0,A,HH))
for k in UV: UV[k][1]*=A/HH;UV[k][3]*=A/HH
at.save(O+'atlas.png');mask.save(O+'atlas_a.png');json.dump(UV,open(O+'atlas.json','w'),ensure_ascii=False);print(len(UV),HH)

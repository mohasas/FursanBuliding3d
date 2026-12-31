# لوحات وملصقات مرسومة من جديد على شكل الموجود بالصور: بدون شعارات جهات ولا أرقام تواصل ولا صور أشخاص
import numpy as np,math,json,cv2,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
random.seed(8);rng=np.random.default_rng(8);F='/home/claude/w/v7/fonts/';AB,AX,LT,AM='tajawal-arabic-700','tajawal-arabic-800','tajawal-latin-700','amiri-arabic-700'
fo=lambda n,s:ImageFont.truetype(F+n+'.ttf',int(s))
def tx(d,xy,t,s,c,f=AB,an='mm'): d.text(xy,t,font=fo(f,s),fill=c,anchor=an,**({} if f==LT else {'direction':'rtl'}))
def noise(w,h,s): return cv2.resize(rng.normal(size=(h//s+3,w//s+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def fbm(w,h,s): return sum(noise(w,h,max(2,int(s/2**k)))*.55**k for k in range(5))
AT={}
def reg(n,im): AT[n]=im.convert('RGB')
def new(w,h,c=(255,255,255)): im=Image.new('RGB',(w,h),c);return im,ImageDraw.Draw(im)
PU,GR=(92,34,104),(140,186,38)
def book(d,x,y,s,c,dot=None,w=None):   # كتاب مفتوح عام
    w=w or max(2,int(s*.12));d.line([(x-s,y-s*.62),(x-s,y+s*.55),(x,y+s*.80),(x+s,y+s*.55),(x+s,y-s*.62),(x,y-s*.30),(x-s,y-s*.62)],fill=c,width=w,joint='curve');d.line([(x,y-s*.30),(x,y+s*.80)],fill=c,width=w)
    if dot: d.ellipse([x-s*.26,y-s*1.12,x+s*.26,y-s*.60],fill=dot)
def para(d,x0,x1,y,n,lh,c,last=.6):   # أسطر كلام صغيرة
    for i in range(n):
        x=x1;e=x0 if i<n-1 else x1-(x1-x0)*last
        while x>e+lh: w=random.uniform(lh*.6,lh*2.6);d.rounded_rectangle([max(e,x-w),y+i*lh-lh*.17,x,y+i*lh+lh*.17],2,fill=c);x-=w+lh*.35
def corner(d,w,s):   # تموّج أخضر بزاوية البوستر
    for k,c in((1.,(196,200,178)),(.80,(124,178,160)),(.56,(40,140,110)),(.32,(6,98,72))): d.polygon([(w*(1-.62*k),0),(w,0),(w,s*k)]+[(w*(1-.62*k*t),s*k*(1-t)**1.8) for t in np.linspace(0,1,14)],fill=c)
# ---- بوستر حمى الضنك
w,h=760,1060;im,d=new(w,h,(250,250,248));corner(d,w,140);d.rectangle([352,34,408,108],fill=(196,28,36));tx(d,(380,58),'كرت',17,(255,255,255));tx(d,(380,80),'أحمر',17,(255,255,255));d.polygon([(364,108),(396,108),(402,150),(358,150)],fill=(214,170,140))
for x in(312,448): d.ellipse([x-22,86,x+22,130],outline=(206,30,38),width=5);d.line([(x-15,93),(x+15,123)],fill=(206,30,38),width=5);d.ellipse([x-7,102,x+7,112],fill=(40,40,44));[d.line([(x,107),(x+dx,107+dy)],fill=(40,40,44),width=2) for dx,dy in((-16,-12),(-16,12),(16,-12),(16,12))]
tx(d,(96,72),'توعية صحية',24,(12,110,82));tx(d,(96,102),'للجميع',19,(120,120,110))
d.polygon([(196,152),(564,152),(548,186),(212,186)],fill=(198,32,40));tx(d,(380,170),'التوعية الصحية بحمى الضنك',25,(255,255,255))
def boxs(x0,y0,x1,y1,c,t,ts=16): d.rectangle([x0,y0,x1,y1],outline=c,width=3);m=(x0+x1)/2;l=min((x1-x0)*.40,150);d.rounded_rectangle([m-l,y0-13,m+l,y0+13],12,fill=c);tx(d,(m,y0+1),t,ts,(255,255,255))
boxs(430,212,736,300,(150,24,96),'ما هي حمى الضنك');para(d,442,726,240,4,16,(150,24,96));boxs(24,212,420,300,(44,40,140),'كيف ينتقل المرض');para(d,34,410,240,4,16,(44,40,140))
boxs(24,328,736,410,(192,52,40),'البعوض الناقل');para(d,34,726,356,4,16,(192,52,40));boxs(24,440,736,556,(20,112,72),'أعراض المرض')
for i,(c,t) in enumerate((((210,214,212),'حمى'),((70,96,130),'ألم خلف العين'),((160,130,90),'غثيان'),((226,150,140),'طفح جلدي'),((150,130,90),'صداع'),((70,120,190),'ألم العضلات'))): x=680-i*118;d.ellipse([x-20,462,x+20,502],fill=c);d.ellipse([x-8,468,x+8,484],fill=(236,200,172));d.pieslice([x-14,482,x+14,512],180,360,fill=(90,90,100));tx(d,(x,518),t,14,(20,112,72))
para(d,120,726,538,1,14,(20,112,72),.9);boxs(24,586,736,650,(134,24,110),'العلاج')
for i,c in enumerate(((60,40,140),(60,150,200),(222,170,60),(196,70,40))): d.rounded_rectangle([296+i*44,604,332+i*44,630],6,fill=c)
para(d,40,720,641,1,12,(134,24,110),.95);d.rounded_rectangle([24,684,736,1016],22,outline=(196,30,38),width=4);d.rounded_rectangle([96,668,664,700],16,fill=(196,30,38));tx(d,(380,684),'طرق مكافحة البعوض والوقاية منه',22,(255,255,255))
IC=[((228,180,50),(90,90,90)),((238,196,180),(220,150,140)),((170,204,190),(110,150,150)),((226,170,40),(60,60,60)),((230,160,70),(206,110,40)),((96,70,40),(230,180,60)),((200,40,44),(240,220,210)),((50,100,170),(240,214,190)),((230,190,70),(90,160,90)),((180,184,184),(110,114,116)),((226,140,50),(60,110,180)),((110,180,220),(50,50,54))]
for i,(a,b) in enumerate(IC): x=88+(i%6)*117;y=758+(i//6)*146;d.ellipse([x-42,y-42,x+42,y+42],fill=(255,255,255),outline=(110,100,80),width=3);d.rounded_rectangle([x-20,y-22,x+16,y+20],8,fill=a);d.ellipse([x-6,y-10,x+24,y+20],fill=b);d.line([(x-26,y+24),(x+26,y+24)],fill=(130,130,130),width=2);para(d,x-46,x+46,y+58,2,12,(60,90,80),.7)
tx(d,(380,1038),'صحتك تهمنا',17,(12,110,82));reg('dng',im)
im2=Image.new('RGB',(w+110,h+120),(250,250,248));im2.paste(im,(55,50));d=ImageDraw.Draw(im2);W,H=im2.size;d.rectangle([0,0,W-1,H-1],outline=(84,206,46),width=17);reg('dgf',im2)
# ---- الربو
def frame_(t=None):
    im,d=new(640,900,(252,252,252))
    for x in(60,200,340,480): d.rectangle([x,0,x+34,900],fill=(246,248,251))
    corner(d,640,120);book(d,424,74,26,PU,GR);tx(d,(318,60),'مدارس الفرسان',19,GR);tx(d,(318,84),'الأهلية',19,GR);d.rectangle([0,876,500,900],fill=(148,190,30));d.rectangle([500,876,640,900],fill=(100,20,130));return im,d
im,d=frame_();d.rounded_rectangle([200,240,440,640],118,fill=(204,226,218));tx(d,(320,300),'ما هي المهيجات',24,(30,140,120));tx(d,(320,330),'التي تثير نوبات',24,(30,140,120));tx(d,(320,366),'الربو',36,(14,120,100),AX)
d.ellipse([288,394,352,450],fill=(36,146,146));d.rounded_rectangle([236,450,404,560],40,fill=(36,146,146));d.ellipse([256,470,310,545],fill=(238,236,222));d.ellipse([330,470,384,545],fill=(238,236,222));d.line([(320,430),(320,486)],fill=(238,236,222),width=9)
for x,y in((260,590),(320,600),(380,590)): d.rounded_rectangle([x-14,y-10,x+14,y+10],8,outline=(110,190,178),width=4)
for x,y,t,c in((520,150,'الضغوط والانفعالات',(240,190,160)),(300,150,'الزكام ونزلات البرد',(60,160,160)),(120,190,'التدخين',(150,150,190)),(110,300,'عث الغبار',(220,110,100)),(110,410,'ملوثات الهواء',(60,140,150)),(110,520,'الحيوانات الأليفة',(230,170,70)),(110,630,'العفن والفطريات',(210,60,50)),(160,740,'حبوب اللقاح',(190,40,80)),(530,270,'بعض الأدوية والأطعمة',(60,150,170)),(530,390,'الرياضة المجهدة',(50,70,190)),(530,510,'حموضة المعدة',(170,50,80)),(530,630,'الروائح القوية',(90,160,130)),(340,760,'الهواء البارد',(130,200,215)),(510,740,'فضلات الحشرات',(200,90,40))): d.ellipse([x-26,y-24,x+26,y+24],fill=c);d.ellipse([x-6,y-16,x+18,y+8],fill=tuple(min(255,v+45) for v in c));d.rounded_rectangle([x-20,y+2,x+4,y+18],5,fill=tuple(int(v*.7) for v in c));tx(d,(x,y+42),t,17,(110,106,96))
reg('ast',im)
# ---- السمنة
im,d=frame_();mr=(134,10,28);tx(d,(490,196),'السمنة',62,mr,AX);tx(d,(230,200),'OBESITY',56,mr,LT)
cx,cy=168,520;d.ellipse([cx-100,cy-100,cx+100,cy+100],outline=(120,40,50),width=3);d.arc([cx-138,cy-138,cx+138,cy+138],-90,90,fill=mr,width=26);d.arc([cx-215,cy-215,cx+215,cy+215],-90,90,fill=(120,60,66),width=3)
for i in range(7): a=math.radians(-90+30*i);d.line([(cx+140*math.cos(a),cy+140*math.sin(a)),(cx+215*math.cos(a),cy+215*math.sin(a))],fill=(160,110,114),width=2)
tx(d,(cx,cy-14),'أسباب زيادة',24,mr);tx(d,(cx,cy+18),'الوزن والسمنة',24,mr)
for i,(t,c) in enumerate((('قلة ممارسة الرياضة',(150,170,190)),('العوامل الوراثية',(190,110,90)),('الأطعمة عالية السعرات',(226,160,60)),('اضطراب النوم',(190,60,60)),('بعض الأمراض',(180,30,50)),('بعض الأدوية',(160,90,30)))): a=math.radians(-75+30*i);x,y=cx+177*math.cos(a),cy+177*math.sin(a);d.rounded_rectangle([x-19,y-19,x+19,y+19],9,fill=c);d.ellipse([x-6,y-10,x+13,y+9],fill=tuple(min(255,v+50) for v in c));x2=cx+228*math.cos(a);d.line([(x2,cy+228*math.sin(a)),(x2+34,cy+228*math.sin(a))],fill=mr,width=2);d.ellipse([x2+34,cy+228*math.sin(a)-5,x2+44,cy+228*math.sin(a)+5],fill=mr);tx(d,(x2+50,cy+228*math.sin(a)),t,16,(110,50,56),an='lm')
reg('obs',im)
# ---- غسل اليدين (إطار فضي جنب باب دورة المياه)
im,d=new(420,560,(84,150,206))
for i in range(560): d.line([(0,i),(420,i)],fill=(int(70+i*.07),int(140+i*.08),int(200+i*.05)))
tx(d,(210,54),'خطوات غسل اليدين',40,(255,255,255),AX)
for i in range(6): x=78+(i%3)*132;y=170+(i//3)*150;d.ellipse([x-56,y-56,x+56,y+56],fill=(248,214,92),outline=(255,255,255),width=5);d.rounded_rectangle([x-30,y-6,x+14,y+26],13,fill=(236,186,150));d.rounded_rectangle([x-12,y-22,x+32,y+8],13,fill=(246,204,170));[d.ellipse([x+dx-6,y+dy-6,x+dx+6,y+dy+6],fill=(214,238,250)) for dx,dy in((-26,-26),(26,-32),(34,20))];d.ellipse([x-52,y-54,x-26,y-28],fill=(224,120,40));tx(d,(x-39,y-41),'%d'%(i+1),20,(255,255,255),LT)
d.rounded_rectangle([40,452,380,520],22,fill=(255,255,255));tx(d,(210,487),'نظافتك.. صحتك',32,(40,110,170));reg('hnd',im)
# ---- قيّم خدماتنا
def qr(d,x,y,s,c,seed):
    g=np.random.default_rng(seed);n=25;u=s/n
    for i in range(n):
        for j in range(n):
            f=[(a,b) for a,b in((0,0),(0,18),(18,0)) if a<=i<a+7 and b<=j<b+7]
            if f: a,b=i-f[0][0],j-f[0][1];on=a in(0,6) or b in(0,6) or 2<=a<=4 and 2<=b<=4
            elif i<8 and j<8 or i<8 and j>16 or i>16 and j<8: on=False
            else: on=g.random()<.5
            if on: d.rectangle([x+j*u,y+i*u,x+(j+1)*u,y+(i+1)*u],fill=c)
for n_,t,sd in(('qrw','الحمامات',4),('qrt','قاعة التدريب',5)):
    im,d=new(300,420,(238,238,244));d.rectangle([14,14,286,344],fill=(92,58,128));book(d,214,64,20,(255,255,255),(255,255,255));tx(d,(140,50),'قـيّـم',26,(255,255,255));tx(d,(140,78),'خدماتنا',26,(255,255,255));tx(d,(150,120),'امسح الرمز وشاركنا رأيك',15,(210,200,226));tx(d,(150,142),t,17,(240,196,60));d.rectangle([92,160,208,276],fill=(238,236,244));qr(d,97,165,106,(76,46,112),sd)
    for k in range(5): x=78+k*36;r=17 if k==2 else 14;d.polygon([(x+(r if j%2==0 else r*.42)*math.sin(j*math.pi/5),316-(r if j%2==0 else r*.42)*math.cos(j*math.pi/5)) for j in range(10)],fill=(240,186,44))
    tx(d,(150,378),'رأيك يهمنا',20,(120,100,150));reg(n_,im)
# ---- لوحات الأبواب
for n_,t in(('pw','دورة ميــاه'),('pc','غرفـة التحكـــم'),('pt','قــاعــة تــدريب'),('pk','العيــــادة')):
    im,d=new(680,132,(244,246,247));d.rectangle([56,8,178,84],fill=(150,16,96));book(d,117,48,24,(255,255,255),(255,255,255));d.line([(58,84),(58,124)],fill=(150,16,96),width=4);d.line([(176,8),(176,124)],fill=(150,16,96),width=4);tx(d,(404,66),t,58,(150,16,96),AX);reg(n_,im)
# ---- ملصق السلامة
im,d=new(900,270,(126,42,128))
for i in range(12):
    for y0,y1 in((14,58),(212,256)): x=i*92-20;d.polygon([(x,y1),(x+56,y0),(x+84,y0),(x+28,y1)],fill=(250,248,252))
d.rectangle([0,62,900,208],fill=(126,42,128));tx(d,(450,108),'لســلامتك لا تضــع يــدك على الأسطح',52,(250,248,252));tx(d,(450,170),'FOR YOUR SAFETY DO NOT PUT YOUR HAND ON THE ROOFS',28,(250,248,252),LT);reg('saf',im)
# ---- لوحة القسم البنفسجية الكبيرة
w,h=1560,720;im,d=new(w,h,(88,24,98));d.polygon([(0,h-96),(w,h-60),(w,h),(0,h)],fill=(246,246,248));[d.line([(30+i*4,h-66+k*20+9*math.sin(i*.55)) for i in range(34)],fill=(160,196,60),width=5) for k in range(3)]
book(d,360,110,46,(255,255,255),(255,255,255));d.line([(276,50),(276,170)],fill=(200,170,206),width=3);[tx(d,(166,62+k*48),t,40,(255,255,255)) for k,t in enumerate(('مــدارس','الفرسان','الأهليــة'))]
tx(d,(500,290),'AL-Fursan International School',66,(255,255,255),LT);tx(d,(540,400),'(F.I.S) American Division',64,(255,255,255),LT);d.polygon([(320,520),(372,474),(372,566)],fill=(255,255,255));[d.ellipse([388+i*16,492+j*16,396+i*16,500+j*16],fill=(255,255,255)) for i in range(5) for j in range(4)];tx(d,(590,520),'Floor',60,(255,255,255),LT)
A=Image.new('L',(w,h),0);a=ImageDraw.Draw(A);a.ellipse([1130,-190,2230,h+190],fill=255);d.ellipse([1070,-250,2290,h+250],fill=(246,246,248));d.ellipse([1106,-214,2254,h+214],fill=(150,196,40))
P,p=new(w,h,(222,214,200))   # رسم معمل روبوت بدل صورة الطلاب
for i in range(6): p.rectangle([1120+i*80,60,1186+i*80,300],fill=[(196,186,170),(170,190,200),(206,196,150)][i%3]);[p.rectangle([1126+i*80,80+k*56,1180+i*80,110+k*56],fill=random.choice(((190,60,60),(60,110,180),(230,180,60),(80,150,90)))) for k in range(4)]
p.polygon([(1080,520),(w,430),(w,h),(1080,h)],fill=(120,180,70));p.polygon([(1180,600),(1500,520),(1540,590),(1220,680)],fill=(240,220,80))
p.rounded_rectangle([1300,430,1440,560],16,fill=(200,204,210));p.ellipse([1290,530,1350,590],fill=(40,42,46));p.ellipse([1392,530,1452,590],fill=(40,42,46));p.rectangle([1340,360,1400,430],fill=(200,50,44));p.rectangle([1360,300,1374,362],fill=(90,94,100));p.ellipse([1350,286,1384,316],fill=(50,110,200))
im.paste(P,(0,0),A);d=ImageDraw.Draw(im);d.polygon([(1010,20),(1130,20),(1100,90),(1010,90)],fill=(150,196,40));reg('dir',im)
# ---- رول أب كرة القدم + العودة للمدارس
w,h=560,1360;im,d=new(w,h,(246,247,248));d.polygon([(0,0),(150,0),(0,70)],fill=(92,30,120));d.polygon([(380,0),(w,0),(w,150)],fill=(110,176,50));book(d,440,110,30,PU,GR);tx(d,(150,120),'نادي الفرسان',34,(20,90,60),AX)
d.rounded_rectangle([60,215,500,400],24,fill=(22,58,36));d.ellipse([80,330,480,470],fill=(30,92,50));tx(d,(280,262),'سجّل الآن وانضم',46,(255,255,255),AX);tx(d,(280,326),'لنجوم الفرسان',50,(236,220,90),AX)
def ball(x,y,r): d.ellipse([x-r,y-r,x+r,y+r],fill=(250,250,250),outline=(60,60,60),width=3);[d.regular_polygon((x+r*.62*math.cos(a),y+r*.62*math.sin(a),r*.26),5,fill=(40,40,44)) for a in np.linspace(0,6.283,5,endpoint=False)];d.regular_polygon((x,y,r*.3),5,fill=(40,40,44))
ball(462,372,36);ball(150,640,86);para(d,270,500,540,5,46,(90,104,104),.5)
[d.polygon([(280+x*1.0*s,960+y*.42*s) for x,y in((-1,-.6),(1,-.6),(1,.6),(-1,.6))],fill=c) for s,c in((190,(214,220,224)),(160,(180,190,196)),(120,(70,160,70)))];d.line([(280,930),(280,990)],fill=(255,255,255),width=4);d.ellipse([256,946,304,974],outline=(255,255,255),width=4)
[d.polygon([(280,1090),(280+900*math.cos(a),1090+900*math.sin(a)),(280+900*math.cos(a+.1),1090+900*math.sin(a+.1))],fill=(112,50,150)) for a in np.arange(.0,3.2,.2)] if 0 else None
d.rectangle([0,1110,w,h],fill=(88,28,124));[d.polygon([(280,1110),(280+(k-7)*110,h),(280+(k-7)*110+50,h)],fill=(104,42,142)) for k in range(15)];tx(d,(280,1240),'نادي مدارس الفرسان لكرة القدم',34,(240,232,248));reg('ru1',im)
im,d=new(w,h,(40,140,190))
for i in range(h): d.line([(0,i),(w,i)],fill=(int(30+i*.06),int(120+i*.07),int(178+i*.04)))
d.rectangle([0,0,w,190],fill=(232,244,250));tx(d,(400,90),'العودة للدراسة',46,(24,70,150),AX);tx(d,(400,140),'Back to School',32,(24,70,150),LT);book(d,110,96,34,PU,GR);d.polygon([(0,230),(w,212),(w,296),(0,314)],fill=(120,34,130));tx(d,(280,264),'مدارس الفرسان الأهلية',38,(255,255,255));tx(d,(280,400),'عودًا حميدًا',84,(252,220,110),AM);tx(d,(280,510),'عام دراسي حافل',54,(255,255,255),AX);tx(d,(280,580),'بالإنجاز والتميز',50,(255,255,255),AX);tx(d,(280,660),'١٤٤٨',60,(252,220,110),AX)
d.polygon([(80,980),(280,900),(480,980),(480,1130),(80,1130)],fill=(90,60,40)) if 0 else None
for i,c in enumerate(((206,60,54),(240,180,60),(70,150,90),(60,90,170))): d.rounded_rectangle([120+i*6,1090-i*52,440-i*10,1136-i*52],8,fill=c);d.rectangle([132+i*6,1100-i*52,430-i*10,1108-i*52],fill=(250,248,240))
d.ellipse([236,806,324,900],fill=(214,50,44));d.line([(280,806),(290,780)],fill=(90,60,30),width=7);[d.polygon([(x,1090),(x+16,1090),(x+8+dx,880)],fill=c) for x,dx,c in((462,10,(240,190,60)),(486,24,(220,80,60)))];d.rectangle([452,1040,516,1140],fill=(40,60,120))
d.polygon([(0,1200),(w,1170),(w,1270),(0,1300)],fill=(120,34,130));tx(d,(280,1236),'معًا نصنع المستقبل',40,(255,255,255));reg('ru2',im)
# ---- بساط مهمات الروبوت
w,h=1300,640;im,d=new(w,h,(122,104,128));n=fbm(w,h,160);a=np.asarray(im).astype(np.float32);a+=(n*9)[...,None]*np.array((1,.7,1));im=Image.fromarray(a.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(im)
def blob(x,y,rx,ry,c,k=14): d.polygon([(x+rx*(1+.22*math.sin(3*t+x)+.12*math.sin(5*t))*math.cos(t),y+ry*(1+.2*math.cos(2*t+y))*math.sin(t)) for t in np.linspace(0,6.283,40)],fill=c)
blob(1080,170,230,150,(92,150,60));blob(1000,520,250,110,(104,162,70));blob(180,480,200,130,(128,92,66));blob(420,150,170,110,(150,100,160));blob(700,330,200,110,(150,146,156));blob(180,140,150,90,(70,120,130))
for i in range(5): t=[(1010+i*46+20*math.cos(a)*(1+.5*math.sin(6*a)),500+22*math.sin(a)*(1+.4*math.cos(5*a))) for a in np.linspace(0,6.28,24)];d.polygon(t,fill=(160,206,60))
for x0,y0,x1,y1 in((560,60,600,560),(880,240,1270,280),(60,300,460,336)): d.rectangle([x0,y0,x1,y1],fill=(246,246,246));m=(x1-x0>y1-y0);d.rectangle([x0,(y0+y1)//2-7,x1,(y0+y1)//2+7] if m else [(x0+x1)//2-7,y0,(x0+x1)//2+7,y1],fill=(18,18,20))
for x,y in((740,90),(760,520),(300,420),(960,360)): d.rectangle([x,y,x+110,y+70],fill=(250,250,250));[d.rectangle([x+i*13+4,y,x+i*13+8,y+70],fill=(20,20,22)) for i in range(0,8,2)]
[d.rounded_rectangle([x,y,x+60,y+34],8,fill=c) for x,y,c in((640,200,(226,60,120)),(480,440,(60,160,200)),(820,120,(240,200,60)),(120,560,(210,240,60)),(1180,60,(60,110,200)))];[d.line([(40+i*28,604),(56+i*28,604)],fill=(240,220,80),width=9) for i in range(18)];reg('msn',im)
# ---- علب ومستلزمات
im,d=new(420,220,(244,244,240));d.rectangle([0,0,420,96],fill=(30,48,92));tx(d,(210,48),'FACE MASK',54,(255,255,255),LT);tx(d,(130,140),'3 PLY  50 PCS',28,(30,48,92),LT);[d.arc([240+k*4,110+k*9,404-k*4,200+k*5],10,170,fill=(30,48,92),width=5) for k in range(4)];reg('fmk',im)
im,d=new(420,200,(236,244,236));d.rectangle([0,140,420,200],fill=(70,160,90));tx(d,(210,70),'ALCOHOL PAD',46,(40,120,70),LT);tx(d,(210,170),'100 PCS',30,(255,255,255),LT);reg('alc',im)
im,d=new(420,200,(238,244,250));d.rectangle([0,0,110,200],fill=(60,120,190));tx(d,(260,76),'GLOVES',50,(40,90,160),LT);tx(d,(260,140),'POWDER FREE',28,(90,110,140),LT);reg('glv',im)
im,d=new(360,240,(250,250,250));d.pieslice([140,24,220,104],40,320,fill=(200,24,32));d.ellipse([164,34,222,94],fill=(250,250,250));tx(d,(180,140),'إسعافات أولية',40,(200,24,32));tx(d,(180,196),'FIRST AID',46,(200,24,32),LT);reg('fst',im)
im,d=new(200,260,(252,252,252));d.rectangle([0,0,22,260],fill=(40,60,150));tx(d,(112,36),'SALINE',34,(40,60,150),LT);para(d,40,190,80,9,18,(90,90,110));reg('sal',im)
im,d=new(240,120,(30,31,34));tx(d,(120,60),'ER',84,(86,86,92),LT);reg('er',im)
im,d=new(300,400,(250,250,252));d.rectangle([20,20,280,56],fill=(60,110,190));para(d,24,276,84,14,20,(110,120,160));d.rectangle([24,360,276,380],fill=(230,150,60));reg('shp',im)
# ---- لوحات العرض: شجرة الأيادي ولوحتين
w,h=420,620;im,d=new(w,h,(250,250,250));d.rectangle([0,0,w,h],outline=(96,54,30),width=22);d.polygon([(196,560),(224,560),(216,330),(204,330)],fill=(60,40,30));[d.line([(210,380-k*20),(210+math.cos(a)*120,250+math.sin(a)*90)],fill=(60,40,30),width=6) for k,a in enumerate((-2.8,-2.2,-1.6,-1.0,-.4))]
for i in range(58): a=random.uniform(0,6.28);r=random.uniform(.1,1)**.5;x,y=210+150*r*math.cos(a),215+130*r*math.sin(a);c=random.choice(((214,60,50),(240,190,50),(70,150,80),(50,110,190),(230,130,40),(150,60,140)));d.ellipse([x-12,y-9,x+12,y+13],fill=c);[d.line([(x+k*6-9,y),(x+k*7-10,y-20)],fill=c,width=5) for k in range(4)]
d.rectangle([40,560,380,586],fill=(190,220,226));reg('tre',im)
im,d=new(400,300,(16,96,96));d.rectangle([0,0,400,300],outline=(70,44,26),width=18);[d.rounded_rectangle([random.randint(40,300),random.randint(40,200),random.randint(301,360),random.randint(201,260)],10,outline=random.choice(((240,210,90),(120,210,190),(240,240,240))),width=6) for _ in range(7)];d.ellipse([160,100,240,180],fill=(240,190,60));reg('ar1',im)
im,d=new(400,300,(250,250,250));d.rectangle([0,0,400,300],outline=(70,44,26),width=18);[d.ellipse([200+110*math.cos(a)*random.random()-28,150+70*math.sin(a)*random.random()-20,200+110*math.cos(a)*random.random()+28,150+70*math.sin(a)*random.random()+24],fill=random.choice(((70,170,60),(110,200,80),(40,130,50)))) if False else None for a in range(3)]
for i in range(60): a=random.uniform(0,6.28);r=random.random()**.5;x,y=200+120*r*math.cos(a),140+76*r*math.sin(a);d.ellipse([x-18,y-12,x+18,y+12],fill=random.choice(((70,170,60),(120,206,84),(40,130,50))))
d.rectangle([188,200,212,262],fill=(110,74,40));reg('ar2',im)
im,d=new(520,150,(126,42,128));tx(d,(200,76),'لوحــات تعبيريـــة',52,(255,255,255),AX);d.polygon([(400,0),(520,0),(520,150),(440,150)],fill=(236,232,240));book(d,470,76,24,PU,GR);reg('hdb',im)
# ---- شالات وأعلام اليوم الوطني
im,d=new(130,800,(28,124,50));t=Image.new('RGB',(800,130),(28,124,50));e=ImageDraw.Draw(t);tx(e,(400,62),'الوطن في قلوبنا',66,(246,246,240),AX);[e.regular_polygon((x,62,22),4,rotation=45,fill=(246,246,240)) for x in(60,740)];im.paste(t.rotate(90,expand=1),(0,0));reg('scf',im)
im,d=new(130,560,(250,248,240));[d.arc([random.randint(-30,90),random.randint(-30,540),random.randint(91,170),random.randint(541,640) if 0 else random.randint(0,560)+60],0,300,fill=(190,150,70),width=7) if False else None for _ in range(1)]
for i in range(95): x,y=random.randint(0,130),random.randint(0,560);r=random.randint(12,34);d.arc([x-r,y-r,x+r,y+r],random.randint(0,360),random.randint(361,620),fill=random.choice(((190,148,66),(212,176,96),(170,128,52))),width=random.randint(4,8))
reg('scg',im)
im,d=new(260,200,(20,112,48));tx(d,(130,84),'دام عزك',52,(248,248,244),AX);tx(d,(130,142),'يا وطن',50,(248,248,244),AX);reg('fgn',im)
im,d=new(150,420,(24,116,46));[d.rectangle([random.randint(0,120),y,random.randint(121,150),y+22],fill=random.choice(((250,248,240),(206,166,70),(16,84,34),(60,160,80)))) for y in range(0,420,38)];tx(d,(75,210),'٩٥',50,(206,166,70),AX);reg('sc3',im)
# ---- شريط حافة طاولة الروبوت، وأرقام صغيرة
im,d=new(1200,64,(244,246,248));d.rectangle([0,0,130,64],fill=(110,190,226));d.rectangle([130,0,200,64],fill=(244,206,60));x=230
while x<1150: w_=random.randint(40,120);d.rounded_rectangle([x,18,x+w_,46],6,fill=random.choice(((60,110,190),(120,130,140),(90,170,110),(230,150,60),(150,160,170))));x+=w_+26
reg('stk',im);im,d=new(900,64,(110,186,216));d.rectangle([0,0,70,64],fill=(244,206,60));d.rectangle([830,0,900,64],fill=(244,206,60));tx(d,(450,33),'Table D1',46,(250,252,255),LT);reg('td1',im)
im,d=new(90,48,(246,246,246));tx(d,(45,25),'G11',34,(60,60,60),LT);reg('g11',im)
im,d=new(180,260,(176,20,24));tx(d,(90,30),'FIRE',38,(255,255,255),LT);[d.line([(30,64+i*9),(150,64+i*9)],fill=(110,10,14),width=3) for i in range(7)];d.rounded_rectangle([36,150,144,226],16,fill=(236,240,244));d.rounded_rectangle([52,164,128,212],10,fill=(200,210,220));reg('fir',im)
im,d=new(300,300,(232,234,236));d.rectangle([30,30,270,270],outline=(200,30,34),width=10);tx(d,(150,110),'صندوق',62,(200,30,34),AX);tx(d,(150,190),'الإطفاء',62,(200,30,34),AX);reg('fdp',im)
im,d=new(240,300,(200,28,32));tx(d,(120,70),'طفاية',56,(255,255,255),AX);tx(d,(120,130),'حريق',56,(255,255,255),AX);d.rounded_rectangle([90,176,150,276],14,fill=(255,255,255));d.rectangle([108,158,132,178],fill=(255,255,255));reg('exs',im)
im,d=new(1024,560,(34,32,40));d.rectangle([0,0,1024,36],fill=(24,22,28));d.rounded_rectangle([40,150,984,250],40,fill=(196,120,60));tx(d,(700,200),'الحصة الأولى',48,(255,240,220));tx(d,(260,200),'7:30',54,(255,240,220),LT);[d.rounded_rectangle([900-i*170,300+j*60,1000-i*170,326+j*60],6,fill=(62,60,72) if (i+j)%3 else (30,110,90)) for i in range(6) for j in range(4)];reg('scr10',im)
# ---- ترصيص
S=2048;ks=sorted(AT,key=lambda k:-AT[k].height)
def layout(sc):   # أفق: نحط كل قطعة بأوطى مكان
    B=sorted(ks,key=lambda k:-AT[k].height*AT[k].width**.3);sky=[(0,0,S)];o={}
    for k in B:
        w,h=int(AT[k].width*sc)+8,int(AT[k].height*sc)+8;best=None
        for i,(x,_,_) in enumerate(sky):
            if x+w>S: continue
            y=0;r=w;j=i
            while r>0 and j<len(sky): y=max(y,sky[j][1]);r-=sky[j][2];j+=1
            if y+h<=S and (best is None or (y+h,x)<best[:2]): best=(y+h,x,y)
        if best is None: return None
        _,x,y=best;o[k]=(x+4,y+4,w-8,h-8);n=[]
        for a,b,c in sky:
            if a+c<=x or a>=x+w: n.append((a,b,c));continue
            if a<x: n.append((a,b,x-a))
            if a+c>x+w: n.append((x+w,b,a+c-x-w))
        n.append((x,y+h,w));sky=sorted(n)
    return o
sc=1.
while layout(sc) is None: sc*=.985
at=Image.new('RGB',(S,S),(200,200,200));uv={}
for k,(x,y,w,h) in layout(sc).items(): i=AT[k].resize((w,h),Image.LANCZOS);at.paste(i.resize((w+8,h+8)),(x-4,y-4));at.paste(i,(x,y));uv[k]=[round(v,5) for v in((x+.5)/S,1-(y+h-.5)/S,(x+w-.5)/S,1-(y+.5)/S)]+[AT[k].width/AT[k].height]
at.save('tex/atx.jpg',quality=92,subsampling=0);json.dump(uv,open('atx.json','w'));print('scale',round(sc,3),len(uv))

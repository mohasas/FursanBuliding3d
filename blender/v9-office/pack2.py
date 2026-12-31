# يكتب ملفات الجناح بصيغة الموقع الجديدة: assets/of/*  (نفس ترتيب tools/split.py)
import sys,os,json,re,base64,zlib,io,numpy as np
from PIL import Image
R=sys.argv[1];O=R+'/assets/of/';os.makedirs(O,exist_ok=True)
src=open(R+'/tools/split.py',encoding='utf8').read();src=src[:src.index('page = open(')];src=src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')","'/tmp/spl'");exec(src)
s=open('/mnt/user-data/outputs/v9/site/office.js').read();F=json.loads(s[len('window.OF9='):-2]);b=lambda k:base64.b64decode(F[k])
def sv(n,x): open(O+n,'wb').write(x);print('%-16s %8d'%(n,len(x)))
z=zlib.decompress(b('geo'),-15);n=int.from_bytes(z[:4],'little');h=json.loads(z[4:4+n]);B=z[4+n:];man=h.pop('man');sec={};out=[]
for e in man: sec.setdefault('leaf_'+e['t'] if e['t'] in('gsup','gmtg') else 'r_'+e['t'],[]).append(e)
h['sec']=list(sec)
for k,L in sec.items():
    es=[]
    for e in L:
        v,i=e['v'],e['i'];r={'n':e['n'],'v':v,'i':i,'u':1,'w':1,'uo':e['uo']};out.append(planes16(np.frombuffer(B,np.uint16,v*3,e['p']).reshape(-1,3)));out.append(np.frombuffer(B,np.uint8,v*3,e['m']).reshape(-1,3).T.tobytes());out.append(planes16(np.frombuffer(B,np.uint16,v*2,e['l']).reshape(-1,2)));out.append(planes16(np.frombuffer(B,np.uint16,v*2,e['u']).reshape(-1,2)))
        d=np.diff(np.frombuffer(B,np.uint32,i,e['x']),prepend=np.uint32(0)).astype(np.int32);out.append(((d<<1)^(d>>31)).astype(np.uint32).view(np.uint8).reshape(-1,4).T.tobytes());es.append(r)
    h[k]=es
j=json.dumps(h,ensure_ascii=False,separators=(',',':')).encode();c=zlib.compressobj(9,zlib.DEFLATED,-15);sv('of.bin',c.compress(len(j).to_bytes(4,'little')+j+b''.join(out))+c.flush())
def web(im,q): o=io.BytesIO();im.save(o,'WEBP',quality=q,method=6);return o.getvalue()
def jp(im,q): o=io.BytesIO();im.save(o,'JPEG',quality=q,subsampling=0,optimize=True);return o.getvalue()
for k,f,m in(('day',86,86),('nl',86,86)): im=pic(b(k));sv(k+'.webp',web(im,f));sv(k+'-m.webp',web(im.resize((im.width//2,im.height//2),Image.LANCZOS),m))
for k in h['tex']:
    im=pic(open('/home/claude/w/of/tex/%s.jpg'%k,'rb').read());m=im.resize((im.width//2,im.height//2),Image.LANCZOS)
    if k.endswith('_n'): sv(k+'.jpg',jp(im,86));sv(k+'-m.jpg',jp(m,84))
    else: sv(k+'.webp',web(im,86));sv(k+'-m.webp',web(m,84))
for k in('sec','sup','mtg'): sv('e_'+k+'.png',b('e_'+k))
# الداخل بدون الجناح القديم
OUT=R+'/assets';ins=open('/mnt/user-data/outputs/v9/site/inside.js',encoding='utf8').read();I=json.loads(ins[ins.index('{'):ins.rindex('}')+1]);geo('in.bin',base64.b64decode(I['geo']))

"""يولد خامات الجرانيت والخشب في tex/ (pip install numpy opencv-python)
  python make_stone.py"""
import numpy as np,cv2,sys,os
O=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
def save(p,im,q): open(p,'wb').write(cv2.imencode('.jpg',im,q)[1].tobytes())
rng=np.random.default_rng(4);N=1536   # 1.8m
def nz(sig,seed):
    a=np.random.default_rng(seed).standard_normal((N,N)).astype(np.float32);k=np.fft.fftfreq(N)[:,None]**2+np.fft.fftfreq(N)[None]**2
    b=np.fft.ifft2(np.fft.fft2(a)*np.exp(-2*(np.pi*sig)**2*k)).real;return (b-b.mean())/b.std()
def gran(base,con,tile,fn,dark=.9):
    a=nz(1.5,1);b=nz(1.9,2);c=nz(4,3);v=np.full((N,N),0.)
    v+=np.where(a>.7,1,0)*con*.9-np.where(b>.85,1,0)*con*dark*1.5+c*con*.18+nz(1,5)*con*.18
    im=np.clip(np.array(base)[None,None]+v[...,None]*np.array([1,1,.98]),8,250)
    if tile:
        g=N//3
        t=np.random.default_rng(9).uniform(-7,7,(3,3))
        for i in range(3):
            for j in range(3): im[i*g:(i+1)*g,j*g:(j+1)*g]+=t[i,j]
        for i in range(3): im[i*g:i*g+2]*=.72;im[:,i*g:i*g+2]*=.72
    im=cv2.GaussianBlur(im.astype(np.float32),(0,0),.45);save(O+'/'+fn,im[...,::-1].clip(0,255).astype(np.uint8),[1,92])
gran((163,162,165),66,1,'g_floor.jpg');gran((138,139,141),64,0,'g_wall.jpg');gran((170,147,113),14,0,'g_brown.jpg',.5);gran((78,76,68),9,0,'g_olive.jpg',.5);gran((17,17,19),4,0,'g_black.jpg',.4)
# walnut, horizontal grain
y=np.arange(1024);r=np.random.default_rng(3);g=np.zeros((1024,1024))
for k,s in((9,.35),(25,.3),(70,.2),(200,.15)):
    p=np.interp(y,np.linspace(0,1024,k),r.standard_normal(k));w=np.interp(y,np.linspace(0,1024,6),r.standard_normal(6))*14
    for x in range(0,1024): g[:,x]+=s*np.interp(y+w[x]*.6,y,p)
im=np.array([74,55,47])[None,None]*(1+.33*g[...,None]);save(O+'/wood.jpg',im[...,::-1].clip(10,190).astype(np.uint8),[1,92])

import cv2,numpy as np
a=cv2.imread('ref/1644.jpg').astype(np.float32);Hh,Ww=a.shape[:2]
T=[(239,1940),(1341,2528),(2191,2767),(2975,2865),(3820,2842)];B=[(275,6532),(1362,5842),(2160,5515),(2929,5417),(3748,5461)]
c=np.array((Ww/2,Hh/2))
for i in range(4):
    H=cv2.getPerspectiveTransform(np.float32([(0,0),(1,0),(1,1),(0,1)]),np.float32([np.array(p)-c for p in(T[i],T[i+1],B[i+1],B[i])]))
    h1,h2=H[:,0],H[:,1];f2=-(h1[0]*h2[0]+h1[1]*h2[1])/(h1[2]*h2[2]);out=[]
    for f in(4200,4800,5400,6000): w=np.array((1/f,1/f,1));out.append(round(float(np.linalg.norm(h1*w)/np.linalg.norm(h2*w)),3))
    print(i,'f',np.sqrt(abs(f2)),np.sign(f2),out)

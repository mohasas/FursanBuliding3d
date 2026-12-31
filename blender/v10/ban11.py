# اللوحة من صورة المستخدم 1644 نفسها: فرد كل لوح لحاله وتعديل الميلان والإضاءة. بدون أي تغيير على الوجوه
import cv2,numpy as np
from rect import a,T,B
PW,PH=512*2,1652*2;o=np.zeros((PH,PW*4,3),np.float32)
for i in range(4):
    H=cv2.getPerspectiveTransform(np.float32([(0,0),(PW,0),(PW,PH),(0,PH)]),np.float32([T[i],T[i+1],B[i+1],B[i]]))
    o[:,i*PW:(i+1)*PW]=cv2.warpPerspective(a,H,(PW,PH),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
o=o.clip(0,255);np.save('ban_raw.npy',o.astype(np.uint8));cv2.imwrite('b2.jpg',cv2.resize(o,(1600,1290),interpolation=cv2.INTER_AREA))

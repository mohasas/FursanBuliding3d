# تنعيم خرائط الإضاءة بفلتر RTLightmap
import sys,ctypes,numpy as np,cv2,os
L=ctypes.CDLL([os.path.join('/usr/local/lib/python3.13/site-packages/oidn/lib.linux.x64',f) for f in os.listdir('/usr/local/lib/python3.13/site-packages/oidn/lib.linux.x64') if f.startswith('libOpenImageDenoise.so')][0])
V=ctypes.c_void_p;S=ctypes.c_size_t
L.oidnNewDevice.restype=V;L.oidnNewDevice.argtypes=[ctypes.c_int];L.oidnCommitDevice.argtypes=[V];L.oidnNewFilter.restype=V;L.oidnNewFilter.argtypes=[V,ctypes.c_char_p]
L.oidnSetSharedFilterImage.argtypes=[V,ctypes.c_char_p,V,ctypes.c_int,S,S,S,S,S];L.oidnSetFilter1b.argtypes=[V,ctypes.c_char_p,ctypes.c_bool];L.oidnCommitFilter.argtypes=[V];L.oidnExecuteFilter.argtypes=[V];L.oidnGetDeviceError.argtypes=[V,ctypes.POINTER(ctypes.c_char_p)];L.oidnGetDeviceError.restype=ctypes.c_int
exec(open('/mnt/user-data/outputs/v2/code/lightmap-fill.py',encoding='utf8').read())
def run(src,dst):
    a=cv2.imread(src);m=a.max(2)==0;f=fill(a);x=(f.astype(np.float32)/255)**2*2;x=np.ascontiguousarray(x);y=np.zeros_like(x);d=L.oidnNewDevice(0);L.oidnCommitDevice(d);h,w=x.shape[:2]
    q=L.oidnNewFilter(d,b'RTLightmap');L.oidnSetSharedFilterImage(q,b'color',x.ctypes.data,3,w,h,0,0,0);L.oidnSetSharedFilterImage(q,b'output',y.ctypes.data,3,w,h,0,0,0);L.oidnCommitFilter(q);L.oidnExecuteFilter(q);e=ctypes.c_char_p();print(src[-12:],'err',L.oidnGetDeviceError(d,ctypes.byref(e)),e.value,float(y.mean()),float(x.mean()))
    cv2.imwrite(dst,np.round(np.sqrt(np.clip(y/2,0,1))*255).astype(np.uint8))
run(sys.argv[1],sys.argv[2])

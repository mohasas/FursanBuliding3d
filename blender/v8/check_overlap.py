# فحص تداخل قطع الأثاث: python3 ov8.py
import re
s=open('/home/claude/w/v8/b8.py').read()
exec(s.split("t=time.time();g=")[0])
src=rd(P+'v8/build7.py')
g={'__name__':'a'}
_in=popen
def popen2(f,*a,**k):
    r=_in(f,*a,**k)
    if str(f).endswith('in7.py'):
        import io;t=r.read();a_="b0=len(q.v);q.v+=P\n";assert t.count(a_)==1
        t=t.replace(a_,a_+"    if ATD==0 and P: OBJ.append((getattr(fn,'__name__','?'),ZN,round(x,2),round(y,2),deg,[(v[0]*1.25,v[1]*1.25,v[2]) for v in P],[tuple(f) for f in t.f]))\n").replace("K8=1.25;ATD=0","K8=1.25;ATD=0;OBJ=[]");return io.StringIO(t)
    return r
builtins.open=popen2;exec(compile(src,'build7','exec'),g);builtins.open=_o
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
O=g['OBJ'];print(len(O))
SK={'pic','plant','split','cam_','<lambda>','fpic','xbar','extg','swins'}
B=[]
for n,z,x,y,d,P_,F in O:
    X,Y,Z=zip(*P_);B.append((min(X),max(X),min(Y),max(Y),min(Z),max(Z)))
T=[None]*len(O);R_=[]
def tr(i):
    if T[i] is None: T[i]=BVHTree.FromPolygons([V(v) for v in O[i][5]],O[i][6])
    return T[i]
for i in range(len(O)):
    for j in range(i+1,len(O)):
        if O[i][1]!=O[j][1]: continue
        a,b=B[i],B[j];dx=min(a[1],b[1])-max(a[0],b[0]);dy=min(a[3],b[3])-max(a[2],b[2]);dz=min(a[5],b[5])-max(a[4],b[4])
        if min(dx,dy,dz)<.012: continue
        if abs(a[4]-b[4])>.15 and (a[4]>b[4]+.4 or b[4]>a[4]+.4) and dz<.03: continue
        ov=tr(i).overlap(tr(j))
        if ov: R_.append((min(dx,dy),len(ov),O[i][:5],O[j][:5],round(dz,2)))
R_.sort(key=lambda e:-e[0])
for r in R_: print(round(r[0],3),r[1],r[2],r[3],r[4])

# مسار فتح الأبواب
import math
D=g['DOORS'];LW=g['LW'];hit=[]
for d in D:
    px,py,pz=d['p'];w=LW[d['k']]
    for t in(.0,.25,.5,.75,1):
        a=d['c']+(d['o']-d['c'])*t
        for h in(.35,.8,1.4):
            A=V((px*1.25,py*1.25,pz+h));dr=V((math.cos(a),math.sin(a),0))
            for i in range(len(O)):
                if O[i][1]!=d['zn'] or O[i][0] in('pic','<lambda>','strip_'): continue
                b=B[i];e=A+dr*w
                if max(A.x,e.x)<b[0] or min(A.x,e.x)>b[1] or max(A.y,e.y)<b[2] or min(A.y,e.y)>b[3] or not b[4]<A.z<b[5]: continue
                r=tr(i).ray_cast(A+dr*.05,dr,w-.05)
                if r[0] is not None: hit.append((d['n'],round(px,1),round(py,1),O[i][0],O[i][2],O[i][3]))
print('DOORHIT',sorted(set(hit)))

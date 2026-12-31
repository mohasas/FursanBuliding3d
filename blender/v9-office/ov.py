import sys;sys.path.insert(0,'.')
from office import *
C=q.COL;print(len(C))
for i in range(len(C)):
    for j in range(i):
        a,b=C[i],C[j];ox=min(a[1],b[1])-max(a[0],b[0]);oy=min(a[3],b[3])-max(a[2],b[2]);oz=min(a[5],b[5])-max(a[4],b[4])
        if ox>.005 and oy>.005 and oz>.01: print(i,j,[round(v,2) for v in a[:4]],[round(v,2) for v in b[:4]],'ov',round(ox,2),round(oy,2))
# جدران وأبواب وممرات
R={'sec':(WX0,WX1,S0,NY),'sup':(OX0,GX,S0,NM),'mtg':(MX0,MX1,S0,NM)}
for c in C:
    if not any(r[0]-.005<=c[0] and c[1]<=r[1]+.005 and r[2]-.005<=c[2] and c[3]<=r[3]+.005 for r in R.values()): print('خارج',c)
W=[(WX0,.0,WX1,NY)]
def sweep(h,r,a0,a1,n):
    for c in C:
        for t in np.linspace(a0,a1,30):
            for k in np.linspace(.05,1,14):
                x,y=h[0]+r*k*math.cos(math.radians(t)),h[1]+r*k*math.sin(math.radians(t))
                if c[0]<x<c[1] and c[2]<y<c[3] : print('باب',n,[round(v,2) for v in c]);break
            else: continue
            break
sweep((.7625,7.5),.975,0,-88,'ممر');sweep((5.5,GY1),1.0,-90,-180,'زجاج');sweep((13.07,MY1),.95,-90,0,'اجتماعات')
# وصول المشي بنصف قطر .22
g=.05;S=np.zeros((int(21/g)+1,int(7.6/g)+1),bool);r=.23
free=np.ones_like(S)
X,Y=np.meshgrid(np.arange(S.shape[0])*g,np.arange(S.shape[1])*g,indexing='ij')
def inn(a,b,c,d): return (X>a+r)&(X<b-r)&(Y>c+r)&(Y<d-r)
free=inn(WX0,WX1,S0,NY)|inn(OX0,GX,S0,NM)|inn(MX0,MX1,S0,NM)|((X>WX1-.3)&(X<OX0+.3)&(Y>GY0+r)&(Y<GY1-r))|((X>GX-.3)&(X<MX0+.3)&(Y>MY0+r)&(Y<MY1-r))
free&=~((X>PX0-r)&(X<PX1+r)&(Y<PY+r))
for c in C: free&=~((X>c[0]-r)&(X<c[1]+r)&(Y>c[2]-r)&(Y<c[3]+r))
st=[(int(1.25/g),int(6.9/g))];S[st[0]]=1
while st:
    i,j=st.pop()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        k=(i+a,j+b)
        if 0<=k[0]<S.shape[0] and 0<=k[1]<S.shape[1] and free[k] and not S[k]: S[k]=1;st.append(k)
for n,p in(('خلف مكتب السكرتير',(4.9,3.4)),('وسط المشرف',(9,4.8)),('عند الكنب',(8.2,1.7)),('خلف المكتب',(12.1,4.6)),('باب الاجتماعات',(12.8,6.1)),('شرق الاجتماعات',(20,5.4)),('جنوب الطاولة',(17,1.2))): print(n,bool(S[int(p[0]/g),int(p[1]/g)]))
for j in range(0,S.shape[1],4)[::-1]: print(''.join('.' if S[i,j] else 'o' if free[i,j] else '#' for i in range(0,S.shape[0],4)))

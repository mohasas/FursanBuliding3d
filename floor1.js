// سيب الدور الأول. الملف يطلع من tools/floor1.py، لا تعدله بيدك
window.F1SITE=true;
window.F1ENV=`vec3 envC(vec3 p,vec3 r){float H=2.505,D=2.5,tw=D/max(length(r.xz),1e-3),h=p.y+r.y*tw;
 if(h>H){vec2 q=p.xz+r.xz*(H-p.y)/r.y,g=abs(fract(q/vec2(2.4,1.8)+.5)-.5)*vec2(2.4,1.8),j=abs(fract(q/.6)-.5)*.6;float w=fwidth(q.x)+fwidth(q.y)+.004,l=1.-smoothstep(.285-w,.285+w,max(g.x,g.y));return mix(vec3(.74,.76,.77)*(1.-.16*smoothstep(.285-w,.297,max(j.x,j.y))),vec3(4.2,4.25,4.3),l);}
 if(h<0.){return vec3(.40,.41,.42);}
 float w=fwidth(h)+.004;vec3 c=mix(vec3(.045),vec3(.33,.34,.35),smoothstep(.13-w,.13+w,h));c=mix(c,vec3(.045),smoothstep(1.03-w,1.03+w,h));return mix(c,vec3(.78,.79,.80),smoothstep(1.19-w,1.19+w,h));}`;
// الدور الأول، مدارس الفرسان. X شرق، Y شمال، Z فوق (متر). المقاسات محسوبة من الفيديو والصور.
window.makeFloor1=function(){
const T=THREE,PI=Math.PI;
const B3=(x,y,z)=>new T.Vector3(x,z,-y);
const lin=h=>{const c=new T.Color(h);return[c.r,c.g,c.b].map(v=>v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4))};
// أنواع السطح: 0 سادة، 1 جرانيت الجدار، 2 جرانيت الأرض، 3 بلاط أرض، 4 بلاط سقف، 5 خشب، 6 سيراميك جدار، 7 شبك تكييف، 8 زخرفة، 9 مضيء، 10 معدن، 11 سلة منقطة
const M=(c,k,g)=>({c:lin(c),k:k||0,g:g===undefined?.08:g});
const mt={
 white:M('#eceded',0,.06),gran:M('#d6d8da',1,.45),black:M('#1d1f22',0,.5),floorG:M('#dfe1e3',2,.5),tri1:M('#26282b',0,.5),tri2:M('#b09a76',2,.5),tri3:M('#5f6062',2,.5),
 tile:M('#cfcbc6',3,.4),tileW:M('#dcdad5',3,.45),tileP:M('#d9c4bb',3,.4),ceil:M('#e3e5e7',4,.03),ceilP:M('#e6e8ea',0,.03),led:M('#ffffff',9),grille:M('#d5d8da',7),
 cwall:M('#c4c9cc',0,.12),ctv:M('#9da8b8',0,.12),csof:M('#929dae',0,.12),dado:M('#85898c',0,.15),skirt:M('#a3a6a8',0,.2),
 door:M('#4f515b',0,.25),frame:M('#3b3e47',0,.3),wood:M('#4a3830',5,.3),woodL:M('#7a5a45',5,.25),woodF:M('#3f302a',5,.3),grey:M('#a9aaa5',0,.3),greyF:M('#a3a49f',0,.3),frW:M('#dfe0dd',0,.35),grB:M('#c3c4c1',0,.30),grB1:M('#bdbebb',0,.28),grB2:M('#b3b4b1',0,.26),grB3:M('#a4a5a2',0,.24),grB4:M('#8d8e8b',0,.2),wTop:M('#e4e5e2',0,.4),wHi:M('#f1f2ef',0,.55),wLo:M('#b3b4b1',0,.2),satin:M('#c6c8c8',10,.62),satD:M('#8b8f91',10,.55),greyL:M('#c2c3bd',0,.3),
 cream:M('#efece1',0,.1),lab:M('#eceeee',0,.3),red:M('#b3222b',0,.3),steel:M('#aeb3b8',10,.8),chrome:M('#c9cdd1',10,.9),blk:M('#141518',0,.35),screen:M('#0b0d11',0,.9),
 brown:M('#7d4630',0,.25),lattice:M('#5a3a28',8,.2),green:M('#0f6b3a',0,.15),wt:M('#eef0f2',6,.55),band:M('#777c92',6,.5),bandK:M('#767b86',6,.5),marble:M('#c9b9a0',0,.6),
 blind:M('#5c6a84',0,.05),blindT:M('#8d97ab',12),sky:M('#e9e4d8',9),beige:M('#d9c3a0',9),paper:M('#f4f4f2',0,.1),gold:M('#b48a3a',10,.6),bin:M('#e9eaeb',11,.3),alu:M('#b5b9bd',10,.6),board:M('#aeb1b3',0,.2),fridge:M('#e8e9ea',0,.4),beigeM:M('#c4bca9',0,.3),blueC:M('#4f7391',0,.1),yel:M('#d9b23a',0,.2),gEd:M('#7fa79b',0,.7),fTop:M('#4a4d57',0,.4),fHi:M('#737783',0,.6),fRv:M('#2c2e35',0,.2),fSt:M('#3a3d46',0,.3),fLo:M('#22242a',0,.2),gTop:M('#a9aaa5',0,.35),gHi:M('#c6c7c2',0,.5),gLo:M('#7d7e7a',0,.2),lTop:M('#d3d5d5',0,.35),lHi:M('#e4e6e6',0,.5),lLo:M('#9a9c9c',0,.2),pf:M('#e3e5e9',0,.4),pfE:M('#b9bdc4',0,.6),pfI:M('#c9ccd2',0,.4),gsk:M('#80848a',0,.2),ac:M('#dfe7e6',0,.7),acE:M('#a9b7b5',0,.8),sn:M('#c3c6ca',0,.6),snH:M('#e4e6e8',0,.8),snL:M('#8e9297',0,.4),ychair:M('#f2b705',13,.5),greyN:M('#aeb2b5',0,.3),card:M('#8a6d5c',0,.08),cardD:M('#6f5748',0,.05),yb:M('#dccb7e',0,.08),basket:M('#eff0ee',0,.32),bag:M('#222327',0,.85),bagD:M('#0c0d0e',0,.3),gapK:M('#1b1c1e',0,.05),dish:M('#7f8487',0,.5),ledG:M('#39e08a',9),ledR:M('#ff3a2e',9),aroK:M('#101114',0,.80),aroD:M('#08090a',0,.25),lidW12:M('#eceded',0,.5),binK:M('#3d4044',0,.30),binD:M('#1b1c1f',0,.12),stk:M('#f1f1ee',0,.25),stkK:M('#1a1b1d',0,.2),stkG:M('#8a8d90',0,.1)};
Object.assign(mt,{dfr:M('#b4b6b7',0,.2),dfA:M('#8d8f90',0,.1),dfB:M('#7c7e80',0,.1),dfK:M('#3f4143',0,.05),blu:M('#c9ccd4',0,.10),orB:M('#eda24f',6,.5),skC:M('#cfc9b8',0,.25),jnt:M('#c9ccce',10,.35),bge:M('#c9c1ae',0,.3),bgeL:M('#d8cfb9',0,.28),bgeH:M('#e6decb',0,.4),bgeD:M('#9f9886',0,.2),mar:M('#5a2338',0,.34),marD:M('#3a1524',0,.2),tbl:M('#2f55c8',0,.40),tblE:M('#16182a',0,.3),glowW:M('#d9c08a',14),glowC:M('#dfe6ea',14),tileB:M('#e4e2da',3,.45),lok:M('#e6e6e0',0,.35),lokK:M('#3b3f45',0,.25),seat:M('#c9cdd0',10,.7),seatD:M('#8f9498',10,.5),binG:M('#3a3d42',0,.2),cardW:M('#f3f2ee',0,.15),blkS:M('#55585c',0,.2),whD:M('#efefec',0,.3)});mt.whD.c=mt.whD.c.map(v=>v*1.25);mt.blu.c=mt.blu.c.map(v=>v*1.5);mt.tileB.c=mt.tileB.c.map(v=>v*1.45);mt.orB.c=mt.orB.c.map(v=>v*1.2);mt.ceil.c=mt.ceil.c.map(v=>v*.80);mt.ceilP.c=mt.ceilP.c.map(v=>v*.88);mt.white.c=mt.white.c.map(v=>v*1.32);mt.gran.c=mt.gran.c.map(v=>v*1.22);
class Geo{
 constructor(){this.p=[];this.n=[];this.c=[];this.k=[]}
 tri(a,b,c,m){const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],v=[c[0]-a[0],c[1]-a[1],c[2]-a[2]];let n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],l=Math.hypot(...n)||1;n=n.map(q=>q/l);
  for(const q of[a,b,c]){const w=this.W?mp(q[0],q[1]):q;this.p.push(w[0],q[2],-w[1]);this.n.push(n[0],n[2],-n[1]);this.c.push(...m.c);this.k.push(m.k,m.g)}}
 quad(a,b,c,d,m){this.tri(a,b,c,m);this.tri(a,c,d,m)}
 box(x0,x1,y0,y1,z0,z1,m,top){if(x0>x1)[x0,x1]=[x1,x0];if(y0>y1)[y0,y1]=[y1,y0];const t=top||m;
  this.quad([x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1],m);this.quad([x1,y1,z0],[x0,y1,z0],[x0,y1,z1],[x1,y1,z1],m);
  this.quad([x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[x1,y0,z1],m);this.quad([x0,y1,z0],[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],m);
  this.quad([x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],t);if(z0>.01)this.quad([x0,y1,z0],[x1,y1,z0],[x1,y0,z0],[x0,y0,z0],m)}
 cyl(a,b,r,m,s=8,r2=r,caps=true){const A=new T.Vector3(...a),B=new T.Vector3(...b),d=B.clone().sub(A).normalize(),u=new T.Vector3(Math.abs(d.x)<.9?1:0,Math.abs(d.x)<.9?0:1,0).cross(d).normalize(),w=d.clone().cross(u);
  const P=(C,R,i)=>{const t=2*PI*i/s;return[C.x+(u.x*Math.cos(t)+w.x*Math.sin(t))*R,C.y+(u.y*Math.cos(t)+w.y*Math.sin(t))*R,C.z+(u.z*Math.cos(t)+w.z*Math.sin(t))*R]};
  for(let i=0;i<s;i++){this.quad(P(A,r,i),P(A,r,i+1),P(B,r2,i+1),P(B,r2,i),m);if(caps){this.tri(P(B,r2,i),P(B,r2,i+1),b,m);this.tri(P(A,r,i+1),P(A,r,i),a,m)}}}
 smooth(from){const mp=new Map(),K=i=>[0,1,2].map(j=>Math.round(this.p[i*3+j]*2e3)).join();for(let i=from;i<this.p.length/3;i++){const k=K(i),s=mp.get(k)||[0,0,0];for(let j=0;j<3;j++)s[j]+=this.n[i*3+j];mp.set(k,s)}
  for(let i=from;i<this.p.length/3;i++){const s=mp.get(K(i)),l=Math.hypot(...s)||1;for(let j=0;j<3;j++)this.n[i*3+j]=s[j]/l}}
 smooth2(from){const o=this.n.slice(from*3),mp=new Map(),K=i=>[0,1,2].map(j=>Math.round(this.p[i*3+j]*2e4)).join();for(let i=from;i<this.p.length/3;i++){const k=K(i),a=mp.get(k)||[];a.push(o.slice((i-from)*3,(i-from)*3+3));mp.set(k,a)}for(let i=from;i<this.p.length/3;i++){const m=o.slice((i-from)*3,(i-from)*3+3),s=[0,0,0];for(const q of mp.get(K(i)))if(q[0]*m[0]+q[1]*m[1]+q[2]*m[2]>.5)for(let j=0;j<3;j++)s[j]+=q[j];const l=Math.hypot(...s)||1;for(let j=0;j<3;j++)this.n[i*3+j]=s[j]/l}}
 build(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(this.n,3));g.setAttribute('col',new T.Float32BufferAttribute(this.c,3));g.setAttribute('kg',new T.Float32BufferAttribute(this.k,2));return g}}

const XG={p:[],n:[],c:[],k:[],u:[]},XS=[];
const G=new Geo(),FL=new Geo(),GL=[],BX=[],ROOMS=[],DOORS=[],SIGNS=[],PH=[],OCC=[],INST={desk:[],chair:[],stool:[],office:[]};G.W=FL.W=true;
// التوسيع: كل قص [مكان، زيادة] يضيف أمتار في نص الغرفة، والأثاث ينتقل كقطعة وحدة بدون ما يتمدد
const CX=[],CY=[];
let MP=false,RG=null;
const sh=(C,v)=>C.reduce((t,q)=>v>q[0]?t+q[1]:t,v),w0=(x,y)=>[x,y];
function mp(x,y){return!MP?[x,y]:RG?[x+RG[0],y+RG[1]]:w0(x,y)}
function rigid(x,y,f){if(!MP||RG)return f();const q=w0(x,y);RG=[q[0]-x,q[1]-y];try{return f()}finally{RG=null}}
const onPush=(A,f)=>{A.push=(...a)=>{a.forEach(v=>Array.prototype.push.call(A,f(v)));return A.length}},uc=s=>{const x=s.ax==='x',q=x?mp(s.u,s.c):mp(s.c,s.u);s.u=q[x?0:1];s.c=q[x?1:0];return s};
const ln3=(ax,c,a,b)=>{const x=ax==='x',p=x?mp(a,c):mp(c,a),q=x?mp(b,c):mp(c,b);return[p[x?1:0],p[x?0:1],q[x?0:1]]};
onPush(SIGNS,uc);onPush(PH,uc);onPush(GL,q=>{const r=ln3(...q);return[q[0],...r,...q.slice(4)]});onPush(DOORS,d=>{[d.c,d.a,d.b]=ln3(d.ax,d.c,d.a,d.b);return d});
onPush(ROOMS,r=>{const p=mp(r.x0,r.y0),q=mp(r.x1,r.y1);r.x0=p[0];r.y0=p[1];r.x1=q[0];r.y1=q[1];r.L=r.L.map(l=>[...mp(l[0],l[1]),...l.slice(2)]);return r});onPush(INST.stool,v=>[...mp(v[0],v[1]),...v.slice(2)]);
const mbox=(x0,x1,y0,y1)=>{const p=mp(Math.min(x0,x1),Math.min(y0,y1)),q=mp(Math.max(x0,x1),Math.max(y0,y1));return[p[0],q[0],p[1],q[1]]};
const DH=2.215,TH=.16,HC=2.505,HR=2.505;
let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const solid=(x0,x1,y0,y1,z0=0,z1=3)=>BX.push([...mbox(x0,x1,y0,y1),z0,z1]);
const occ=(x0,x1,y0,y1,s=1)=>OCC.push([...mbox(x0,x1,y0,y1),s]);

// ---------- الجدران. كل وجه له نمط: مناطق بالارتفاع [z0,z1,خامة,بروز]
const ST={
 gran:h=>[[0,.13,mt.black,.022],[.13,1.03,mt.gran,.008],[1.03,1.19,mt.black,.026],[1.19,h,mt.white,0]],
 cls:h=>[[0,.09,mt.skirt,.008],[.09,.8,mt.cwall,0],[.8,.95,mt.dado,.018],[.95,h,mt.cwall,0]],
 tv:h=>[[0,.09,mt.skirt,.008],[.09,h,mt.ctv,0]],
 end:h=>[[0,.13,mt.black,.022],[.13,h,mt.white,0]],
 plain:h=>[[0,.09,mt.skirt,.008],[.09,h,mt.white,0]],
 cream:h=>[[0,.09,mt.skirt,.008],[.09,h,mt.cream,0]],
 wc:h=>[[0,.95,mt.wt,0],[.95,1.35,mt.band,.002],[1.35,h,mt.wt,0]],
 granF:h=>[[0,.13,mt.black,.018],[.13,1.03,mt.gran,.0],[1.03,1.19,mt.black,.018],[1.19,h,mt.gran,.0]],
 kit:h=>[[0,.8,mt.wt,0],[.8,1.2,mt.bandK,.002],[1.2,h,mt.wt,0]],
 bk:h=>[[0,h,mt.cwall,-.004]],
 orng:h=>[[0,.94,mt.wt,0],[.94,1.15,mt.orB,.002],[1.15,h,mt.blu,0]],
 bluT:h=>[[0,.09,mt.skC,.010],[.09,h,mt.blu,0]],
 none:null};
// ax='x' يمتد مع X عند y=c، وax='y' يمتد مع Y عند x=c. A الوجه الأصغر، وB الأكبر. op: [من,إلى,z0,z1,نوع]
function wall(ax,c,a,b,A,B,op=[],h=2.9){
 const pt=(u,d,z)=>ax==='x'?[u,c+d,z]:[c+d,u,z],t=TH/2;
 for(const s of[-1,1]){const nm=s<0?A:B;if(!ST[nm])continue;const Z=ST[nm](h);
  const us=new Set([a,b]),zs=new Set();Z.forEach(z=>{zs.add(z[0]);zs.add(z[1])});
  op.forEach(o=>{us.add(o[0]);us.add(o[1]);zs.add(o[2]);zs.add(o[3]);if((nm==='gran'||nm==='granF')&&o[2]===0&&!o[5]&&!o[7]){us.add(Math.max(a,o[0]-.20));us.add(Math.min(b,o[1]+.20))}});
  const U=[...us].sort((p,q)=>p-q),W=[...zs].sort((p,q)=>p-q);
  for(let i=0;i<U.length-1;i++)for(let j=0;j<W.length-1;j++){const cu=(U[i]+U[i+1])/2,cz=(W[j]+W[j+1])/2;if(U[i+1]-U[i]<1e-4||op.some(o=>cu>o[0]&&cu<o[1]&&cz>o[2]&&cz<o[3]))continue;
   let z=Z.find(q=>cz>=q[0]&&cz<=q[1])||Z[Z.length-1],m=z[2],d=z[3];if(m===mt.gran&&cz<1.1&&op.some(o=>o[2]===0&&!o[5]&&!o[7]&&((cu>o[0]-.20&&cu<o[0])||(cu<o[1]+.20&&cu>o[1])))){m=mt.black;d=.024}
   let ua=U[i],ub=U[i+1];if(d>.005)for(const o of op)if(o[2]===0&&cz<o[3]&&(o[4]===mt.frame||o[4]===mt.greyF||o[4]===mt.greyL||o[4]===mt.frW)){if(Math.abs(ua-o[1])<1e-6)ua+=.03;if(Math.abs(ub-o[0])<1e-6)ub-=.03}
   const D=s*(t+d),q=[pt(ua,D,W[j]),pt(ub,D,W[j]),pt(ub,D,W[j+1]),pt(ua,D,W[j+1])],fl=(ax==='x')===(s>0);if(fl)q.reverse();G.quad(...q,m);
   if(d>.005&&(nm==='gran'||nm==='granF'))for(const e of[ua,ub]){const r=[pt(e,s*t,W[j]),pt(e,D,W[j]),pt(e,D,W[j+1]),pt(e,s*t,W[j+1])];G.quad(...r,m);G.quad(r[3],r[2],r[1],r[0],m)}if(d>.015&&W[j+1]===z[1]){const e=s*t,r=[pt(ua,D,z[1]),pt(ub,D,z[1]),pt(ub,e,z[1]),pt(ua,e,z[1])];if(fl)r.reverse();G.quad(...r,m)}}}
 // سماكة الفتحات
 op.forEach(o=>{const m=o[4]||mt.white,q=(p,r,s,v,f)=>f?G.quad(v,s,r,p,m):G.quad(p,r,s,v,m),X=ax==='x';
  q(pt(o[0],-t,o[2]),pt(o[0],-t,o[3]),pt(o[0],t,o[3]),pt(o[0],t,o[2]),X);q(pt(o[1],-t,o[2]),pt(o[1],t,o[2]),pt(o[1],t,o[3]),pt(o[1],-t,o[3]),X);
  q(pt(o[0],-t,o[3]),pt(o[1],-t,o[3]),pt(o[1],t,o[3]),pt(o[0],t,o[3]),X);if(o[2]>0)q(pt(o[0],-t,o[2]),pt(o[0],t,o[2]),pt(o[1],t,o[2]),pt(o[1],-t,o[2]),X)});
 // حشوة داخل الجدار عشان ما يبان خط ضوء بين القطع
 for(const[e,k]of[[a,a+.03],[b-.03,b]])ax==='x'?G.box(e,k,c-.07,c+.07,0,h-.01,mt.white):G.box(c-.07,c+.07,e,k,0,h-.01,mt.white);
 op.forEach(o=>ax==='x'?G.box(o[0]-.01,o[1]+.01,c-.07,c+.07,o[3]+.004,o[3]+.03,o[4]||mt.white):G.box(c-.07,c+.07,o[0]-.01,o[1]+.01,o[3]+.004,o[3]+.03,o[4]||mt.white));
 // التصادم
 let u=a;op.filter(o=>o[2]===0&&!o[6]).sort((p,q)=>p[0]-q[0]).concat([[b,b]]).forEach(o=>{if(o[0]-u>.01)ax==='x'?solid(u,o[0],c-t,c+t):solid(c-t,c+t,u,o[0]);u=o[1]});
 WALLS.push([ax,...ln3(ax,c,a,b)])}
const WALLS=[];
const wb=(ax,c,u0,u1,d0,d1,z0,z1,m)=>ax==='x'?G.box(u0,u1,c+d0,c+d1,z0,z1,m):G.box(c+d0,c+d1,u0,u1,z0,z1,m);
// باب: إطار ثابت + درفة تنفتح لما تقرب. side: جهة الغرفة، hinge: طرف المفصلة
function door(ax,c,u0,u1,o){o=Object.assign({h:DH,side:1,hinge:0,leaf:'dark',fr:mt.frame,auto:true,double:false,fw:.085},o);const t=TH/2;
 for(const s of[-1,1])casing(ax,c+s*t,s,u0,u1,o.h,o.fr,o.fw/.085);
 {const d1=o.side*(t-.04-.024),d0=d1-o.side*.014,m=o.fr===mt.frame?mt.fSt:o.fr;wb(ax,c,u0,u0+.014,d0,d1,0,o.h,m);wb(ax,c,u1-.014,u1,d0,d1,0,o.h,m);wb(ax,c,u0,u1,d0,d1,o.h-.014,o.h,m)}
 const add=(a,b,hg,x_)=>DOORS.push({...{ax,c,a,b,hinge:hg,side:o.side,leaf:o.leaf,h:o.h,auto:o.auto,poster:o.poster,glow:o.glow,nh:o.nh,ang:o.ang,open:o.open||0,win:o.win!==false},...x_});
 if(o.double){const m=(u0+u1)/2;add(u0,m,0,o.L);add(m,u1,1,o.R)}else add(u0,u1,o.hinge);
 if(!o.auto&&!o.open)ax==='x'?solid(u0,u1,c-t,c+t):solid(c-t,c+t,u0,u1)}
// نقطة على جدار: u على طول الجدار، d بعدها عن وجه الجدار
const WP=(ax,f,s)=>(u,d,z)=>ax==='x'?[u,f+s*d,z]:[f+s*d,u,z];
const facing=(pts,n,m)=>{const[a,b,c]=pts,u=[0,1,2].map(i=>b[i]-a[i]),v=[0,1,2].map(i=>c[i]-a[i]),q=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];(q[0]*n[0]+q[1]*n[1]+q[2]*n[2]<0)?G.quad(pts[3],pts[2],pts[1],pts[0],m):G.quad(pts[0],pts[1],pts[2],pts[3],m)};
// path: نقاط [u,z,ou,oz] مع اتجاه الخارج، pr: مقطع [w,d]، ms: خامة لكل جزء
function sweep(ax,f,s,path,pr,ms,closed){const P=WP(ax,f,s),n=path.length;for(let i=0;i<(closed?n:n-1);i++){const A=path[i],B=path[(i+1)%n],tu=B[0]-A[0],tz=B[1]-A[1];let o=[tz,-tu],l=Math.hypot(...o)||1;o=o.map(q=>q/l);if(o[0]*(A[2]+B[2])+o[1]*(A[3]+B[3])<0)o=[-o[0],-o[1]];
  for(let k=0;k<pr.length-1;k++){const a=pr[k],b=pr[k+1],dw=b[0]-a[0],dd=b[1]-a[1],q=(X,p)=>P(X[0]+X[2]*p[0],p[1],X[1]+X[3]*p[0]),nw=-dd,nd=dw,nn=ax==='x'?[nw*o[0],nd*s,nw*o[1]]:[nd*s,nw*o[0],nw*o[1]];facing([q(A,a),q(B,a),q(B,b),q(A,b)],nn,ms[k])}}}
const CASE=[[0,-.004],[0,.025],[.0025,.0275],[.022,.0275],[.0235,.040],[.027,.0445],[.080,.0445],[.0835,.041],[.085,0]];
function casing(ax,f,s,u0,u1,h,fr,k=1){if(fr===mt.flat){const w=.115;pbox(ax,f,s,u0-w,u0+.004,0,.016,0,h+w,fr);pbox(ax,f,s,u1-.004,u1+w,0,.016,0,h+w,fr);pbox(ax,f,s,u0,u1,0,.016,h-.004,h+w,fr);return}const[t,hi,lo]=fr===mt.frame?[mt.fTop,mt.fHi,mt.fLo]:fr===mt.greyL?[mt.lTop,mt.lHi,mt.lLo]:fr===mt.frW?[mt.wTop,mt.wHi,mt.wLo]:fr===mt.woodF?[mt.woodF,mt.wood,mt.fLo]:fr===mt.greyF?[mt.gFt,mt.gFh,mt.gFl]:fr===mt.bge?[mt.bge,mt.bgeH,mt.bgeD]:[mt.gTop,mt.gHi,mt.gLo];sweep(ax,f,s,[[u0,0,-1,0],[u0,h,-1,1],[u1,h,1,1],[u1,0,1,0]],CASE.map(q=>[q[0]*k,q[1]]),[lo,hi,t,lo,hi,t,hi,lo])}
// ظل ناعم خلف القطع المعلقة
const SHD=[];const shade=(ax,f,s,u,z,w,h,m=.02,a=.42)=>{const q=ax==='x'?mp(u,f):mp(f,u);SHD.push([ax,ax==='x'?q[1]:q[0],s,ax==='x'?q[0]:q[1],z,w,h,m,a])};
// لوحة أكريليك واقفة عن الجدار بأربع سم من البراغي
function nplate(id,ax,f,s,u,z,w=.46){const h=w*.19,P=WP(ax,f,s),b=(u0,u1,d0,d1,z0,z1,m)=>{const a=P(u0,d0,z0),c=P(u1,d1,z1);G.box(a[0],c[0],a[1],c[1],z0,z1,m)};
 b(u-w/2,u+w/2,.013,.0185,z-h/2,z+h/2,mt.acE);b(u-w/2+.001,u+w/2-.001,.0185,.0190,z-h/2+.001,z+h/2-.001,mt.ac);
 PH.push({id,ax,c:f+s*.0194,u,z,w:w-.002,h:h-.002,s});
 for(const e of[-1,1]){const q=u+e*w*.444;G.cyl(P(q,0,z),P(q,.013,z),.008,mt.chrome,10);G.cyl(P(q,.0194,z),P(q,.0245,z),.0098,mt.chrome,18);G.cyl(P(q,.0245,z),P(q,.0262,z),.0098,mt.chrome,18,.0078)}
 shade(ax,f,s,u,z-.013,w,h,.016,.5)}
// إطار الورقة: أبيض فضي مدوّر الزوايا وداخله ورقة
const RR=(u,z,w,h,r,n=7)=>{const P=[];for(const[cx,cz,a]of[[1,1,0],[-1,1,90],[-1,-1,180],[1,-1,270]])for(let k=0;k<=n;k++){const t=(a+90*k/n)*PI/180,c=Math.cos(t),e=Math.sin(t);P.push([u+cx*(w/2-r)+r*c,z+cz*(h/2-r)+r*e,c,e])}return P};
function pframe(id,ax,f,s,u,z,w=.305,h=.392){const P=WP(ax,f,s),pr=[[-.0285,.0085],[-.024,.0085],[-.0225,.0135],[-.019,.0165],[-.006,.0165],[-.002,.0145],[0,.011],[0,0]],ms=[mt.gsk,mt.pfE,mt.pfI,mt.pf,mt.pf,mt.pfE,mt.pfE],i0=G.p.length/3;
 sweep(ax,f,s,RR(u,z,w,h,.03),pr,ms,true);G.smooth2(i0);
 const iw=w-.052,ih=h-.052;PH.push({id,ax,c:f+s*.0078,u,z,w:iw,h:ih,s});shade(ax,f,s,u,z-.012,w,h,.018,.45)}
// حلقات فوق بعض: كل حلقة نقاط ثلاثية الأبعاد عكس عقارب الساعة من فوق
const ringsG=(L,m)=>{const i0=G.p.length/3,n=L[0].length;for(let k=0;k<L.length-1;k++)for(let i=0;i<n;i++){const j=(i+1)%n,a=L[k][i],b=L[k][j],c=L[k+1][j],d=L[k+1][i],e=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])<1e-6,M_=Array.isArray(m)?m[k]:m;if(e(a,b)&&e(c,d))continue;if(e(a,b))G.tri(a,c,d,M_);else if(e(c,d))G.tri(a,b,c,M_);else G.quad(a,b,c,d,M_)}G.smooth2(i0)},
 fanG=(P,m,up)=>{const c=[0,1,2].map(j=>P.reduce((t,p)=>t+p[j],0)/P.length);for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length];up?G.tri(c,a,b,m):G.tri(c,b,a,m)}};
// منقي الجو: جسم أسود لامع، فوهة بخاخ، لمبة حمراء، وفتحات تهوية
function airDev(x,f,z){const P=WP('x',f,-1),K=mt.aroK,D=mt.aroD,on=(u,h)=>{const r=Math.hypot(u,h),t=Math.min(1,r/.098);return .1115-.0245*Math.pow(t,3.2)};
 latW('x',f,-1,x,z,[[.090,0],[.090,.006],[.0865,.0085],[.0865,.0125]],[D,D,D],56);
 latW('x',f,-1,x,z,[[.0915,.0125],[.0960,.0150],[.0980,.0260],[.0987,.0420],[.0982,.0580],[.0966,.0700]],K,56);
 latW('x',f,-1,x,z,[[.0966,.0700],[.0952,.0704],[.0952,.0722],[.0964,.0726]],mt.chrome,56);
 latW('x',f,-1,x,z,[[.0964,.0726],[.0945,.0815],[.0895,.0905],[.0810,.0985],[.0690,.1045],[.0540,.1085],[.0360,.1107],[.0180,.1114],[0,.1115]],K,56);
 // الفوهة والضغط
 const nz=.050,dn=on(0,nz);latW('x',f,-1,x,z+nz,[[.0150,dn-.004],[.0150,dn+.0010],[.0138,dn+.0022],[.0112,dn+.0022],[.0100,dn+.0004]],mt.chrome,30);latW('x',f,-1,x,z+nz,[[.0100,dn+.0004],[.0040,dn-.0002]],D,30);latW('x',f,-1,x,z+nz,[[.0040,dn-.0002],[.0040,dn+.0030],[.0028,dn+.0040],[.0012,dn+.0040],[0,dn+.0030]],mt.lidW12,18);
 // لمبة التشغيل
 latW('x',f,-1,x+.034,z+.040,[[.0036,on(.034,.040)-.002],[.0036,on(.034,.040)+.0009],[.0024,on(.034,.040)+.0018],[0,on(.034,.040)+.0021]],mt.ledR,14);
 // فتحات التهوية تحت
 for(let k=0;k<5;k++){const h=-.030-.0095*k,w=.036-.0045*k;for(let i=0;i<10;i++){const a=-w+2*w*i/10,b=-w+2*w*(i+1)/10,d=(u,e)=>on(u,h+e)+.0004,q=[P(x+a,d(a,-.0019),z+h-.0019),P(x+b,d(b,-.0019),z+h-.0019),P(x+b,d(b,.0019),z+h+.0019),P(x+a,d(a,.0019),z+h+.0019)];facing(q,[0,-1,0],D)}}
 shade('x',f,-1,x,z-.012,.21,.21,.035,.55)}
// زبالة بدعسة: جسم مخروطي، غطا عريض، كيس أسود، ملصقات
function pedBin(x,y,dS){const W=dS?(u,v,z)=>[x-u,y-v,z]:(u,v,z)=>[x-v,y+u,z],hw=z=>.170+.032*z/.56,fv=z=>.152+.028*z/.56,bv=z=>-.168-.012*z/.56,H=.565,RC=(w,v0,v1,r,n=6)=>{const P=[];for(const[cx,cz,a]of[[w-r,v1-r,0],[-w+r,v1-r,90],[-w+r,v0+r,180],[w-r,v0+r,270]]){for(let k=0;k<=n;k++){const t=(a+90*k/n)*PI/180;P.push([cx+r*Math.cos(t),cz+r*Math.sin(t)])}}return P};
 const nt=.082,out=(z,e=0,dp=0)=>{const w=hw(z)+e,v1=fv(z)+e,v0=bv(z)-e,P=RC(w,v0,v1,.045+e),n=7,A=P.slice(0,n),B=P.slice(n);return[...A,[nt+.006,v1],[nt,v1-dp],[-nt,v1-dp],[-nt-.006,v1],...B].map(q=>W(q[0],q[1],z))};
 const m=mt.binK,d=.085;
 ringsG([out(.004,-.006,d),out(.010,0,d),out(.135,0,d)],m);ringsG([out(.135,0,d),out(.135,0,0)],mt.binD);
 ringsG([out(.135),out(.30),out(.500),out(.503,.0035),out(.518,.0045),out(.521,.0015),out(H-.02)],m);
 // الكيس مثني على الحافة
 const wv=(i,a,p)=>a*(Math.sin(i*1.9+p)+.7*Math.sin(i*4.3+2*p)),bag=(z,e,a,p)=>{const w=hw(.56)+e,P=RC(w,bv(.56)-e,fv(.56)+e,.05,10),Q=[];P.forEach((q,i)=>{const r=P[(i+1)%P.length],n=Math.max(1,Math.round(Math.hypot(r[0]-q[0],r[1]-q[1])/.012));for(let k=0;k<n;k++)Q.push([q[0]+(r[0]-q[0])*k/n,q[1]+(r[1]-q[1])*k/n])});return Q.map((q,i)=>{const l=Math.hypot(...q),t=Math.atan2(q[1],q[0])*3.1,k=1+wv(t,a,p)/l;return W(q[0]*k,q[1]*k,z+wv(t,a*1.5,p+1.3))})};
 ringsG([bag(.462,.0045,.0030,.4),bag(.4635,.0075,.0036,.4),bag(.500,.0085,.0030,.8),bag(.530,.0100,.0026,1.1),bag(.548,.0085,.0020,2),bag(.572,.004,.0012,2)],mt.bag);
 // الغطا: حافة نازلة، سطح مايل وخفيف التقوس
 const lid=(z,e,tl)=>RC(.222+e,-.186-e*.4,.232+e,.040+e*.6,8).map(q=>W(q[0],q[1],z-(tl||0)*(q[1]+.186)));
 const T_=.045;ringsG([lid(.560,-.010,T_),lid(.558,-.002,T_),lid(.562,0,T_),lid(.592,-.002,T_),lid(.606,-.006,T_),lid(.613,-.014,T_),lid(.615,-.024,T_)],m);ringsG([lid(.560,-.010,T_),lid(.566,-.012,T_)].reverse(),mt.binD);
 {const a=lid(.615,-.024,T_),b=lid(.6115,-.034,T_),c=lid(.6125,-.044,T_);ringsG([a,b,c],m);fanG(c,m,true);fanG(lid(.566,-.012,T_),mt.binD,false)}
 // مفصلة الغطا ورا
 for(const u of[-.12,.12])G.cyl(W(u-.03,-.186,.590),W(u+.03,-.186,.590),.010,m,14);
 // الدعسة
 {const z0=.030,i0=G.p.length/3;const Q=(z,e)=>RC(.062+e,.020,.196+e,.020,6).map(q=>W(q[0],q[1],z-.05*(q[1]-.05)));ringsG([Q(z0,-.003),Q(z0+.002,0),Q(z0+.012,0),Q(z0+.0145,-.003)],mt.binD);fanG(Q(z0+.0145,-.003),mt.binD,true);fanG(Q(z0,-.003),mt.binD,false);for(let k=0;k<5;k++){const v=.150+.009*k;G.box(...(dS?[x-.046,x+.046,y-v-.0022,y-v+.0022]:[W(0,v+.0022,0)[0],W(0,v-.0022,0)[0],y-.046,y+.046]),z0+.0115-.05*(v-.05),z0+.0165-.05*(v-.05),mt.binK)}}
 // الملصقات على الوجه: a لليمين، b لفوق
 const sl=.028/.56,F_=(a,b,z,o)=>W(-a,fv(z+b)+o,z+b),pl=(V,z,o,c)=>{const f=T.ShapeUtils.triangulateShape(V.map(e=>new T.Vector2(e[0],e[1])),[]);f.forEach(t=>{const q=t.map(i=>F_(V[i][0],V[i][1],z,o)),u=[0,1,2].map(j=>q[1][j]-q[0][j]),v=[0,1,2].map(j=>q[2][j]-q[0][j]);(dS?u[2]*v[0]-u[0]*v[2]:u[1]*v[2]-u[2]*v[1])<0?G.tri(q[0],q[1],q[2],c):G.tri(q[0],q[2],q[1],c)})};
 const cir=(cx,cy,r,n=40)=>Array.from({length:n},(_,i)=>[cx+r*Math.cos(2*PI*i/n),cy+r*Math.sin(2*PI*i/n)]),bar=(x0,y0,x1,y1,w)=>{const l=Math.hypot(x1-x0,y1-y0),a=-(y1-y0)/l*w/2,b=(x1-x0)/l*w/2;return[[x0+a,y0+b],[x1+a,y1+b],[x1-a,y1-b],[x0-a,y0-b]]},wh=mt.stk,bk=mt.stkK;
 {const z=.352,s=.0011,sc=.056;pl(cir(0,0,sc),z,.0008,wh);{const n=48;for(let i=0;i<n;i++){const a=2*PI*i/n,b=2*PI*(i+1)/n,r=.0515,q=.0490;pl([[r*Math.cos(a),r*Math.sin(a)],[r*Math.cos(b),r*Math.sin(b)],[q*Math.cos(b),q*Math.sin(b)],[q*Math.cos(a),q*Math.sin(a)]],z,s,bk)}}
  const g=v=>v.map(q=>[(q[0]-.5)*.078,(q[1]-.5)*.078]),b=(...q)=>pl(g(bar(...q)),z,s,bk);pl(g(cir(.40,.86,.075,20)),z,s,bk);pl(g([[.30,.74],[.46,.76],[.48,.44],[.32,.42]]),z,s,bk);b(.44,.72,.60,.58,.055);b(.59,.60,.70,.66,.05);b(.33,.72,.24,.52,.055);b(.36,.46,.30,.10,.07);b(.43,.46,.50,.27,.07);b(.50,.29,.46,.09,.06);b(.27,.10,.37,.10,.045);b(.43,.09,.54,.09,.045);
  pl(g([[.62,.44],[.88,.44],[.84,.08],[.66,.08]]),z,s,bk);pl(g([[.60,.50],[.90,.50],[.90,.46],[.60,.46]]),z,s,bk);for(const q of[[.70,.56],[.77,.62],[.80,.54]])pl(g(bar(q[0]-.025,q[1]-.02,q[0]+.03,q[1]+.02,.035)),z,s,bk)}
 {const z=.405,c=-.112;const R4=(x0,x1,y0,y1)=>[[c+x0,y0],[c+x1,y0],[c+x1,y1],[c+x0,y1]];pl(R4(-.027,.027,-.036,.036),z,.0008,wh);pl(R4(-.022,.022,-.030,-.012),z,.0011,bk);pl(Array.from({length:10},(_,i)=>{const r=i%2?.0075:.0165,a=PI/2+i*PI/5;return[c+r*Math.cos(a),.010+r*Math.sin(a)]}),z,.0011,bk)}
 for(let k=0;k<2;k++)pl([[-.034+.006*k,-.075-.010*k],[.034-.006*k,-.075-.010*k],[.034-.006*k,-.0705-.010*k],[-.034+.006*k,-.0705-.010*k]],.352,.0009,mt.stkG);
 dS?solid(x-.225,x+.225,y-.235,y+.19,0,.7):solid(x-.235,x+.19,y-.225,y+.225,0,.7);dS?occ(x-.23,x+.23,y-.24,y+.19,.8):occ(x-.24,x+.19,y-.23,y+.23,.8)}
// إطار ألمنيوم للملصقات (يفتح ويقفل)
function sframe(ax,f,s,u,z,w,h){const c=(a,b)=>[[u-w/2,z-h/2,-1,-1],[u-w/2,z+h/2,-1,1],[u+w/2,z+h/2,1,1],[u+w/2,z-h/2,1,-1]];sweep(ax,f,s,c(),[[-.001,.006],[0,.012],[.004,.017],[.020,.0185],[.026,.015],[.027,0]],[mt.snL,mt.snH,mt.sn,mt.snH,mt.snL],true)}
// جسم دوراني حول محور عمودي على الجدار: prof = [نصف القطر، البعد عن الجدار]
function latW(ax,f,s,u,z,prof,ms,n=36){const P=WP(ax,f,s),i0=G.p.length/3;for(let k=0;k<prof.length-1;k++)for(let i=0;i<n;i++){const p=(q,t)=>P(u+q[0]*Math.cos(t),q[1],z+q[0]*Math.sin(t)),a=2*PI*i/n,b=2*PI*(i+1)/n,A=prof[k],B=prof[k+1],dr=B[0]-A[0],dd=B[1]-A[1],c=Math.cos((a+b)/2),e=Math.sin((a+b)/2),nr=dd,nd=-dr,nn=ax==='x'?[nr*c,nd*s,nr*e]:[nd*s,nr*c,nr*e];facing([p(A,a),p(A,b),p(B,b),p(B,a)],nn,Array.isArray(ms)?ms[k]:ms)}G.smooth2(i0)}
// لوحة مخرج: صندوق مضيء بإطار ألمنيوم ووجه أخضر
function exitSign(f,s,u,z,w=.71,h=.27){const p=[[u-w/2,z-h/2,-1,-1],[u-w/2,z+h/2,-1,1],[u+w/2,z+h/2,1,1],[u+w/2,z-h/2,1,-1]];sweep('x',f,s,p,[[-.0155,.0665],[-.0135,.0705],[-.0025,.0705],[0,.068],[0,0]],[mt.lLo,mt.snH,mt.lHi,mt.lHi],true);
 PH.push({id:'exit',ax:'x',c:f+s*.0665,u,z,w:w-.031,h:h-.031,s});G.cyl([u+w*.36,f+s*.035,z-h/2-.005],[u+w*.36,f+s*.035,z-h/2],.0045,mt.ledG,10);G.cyl([u-w*.36,f+s*.035,z-h/2-.003],[u-w*.36,f+s*.035,z-h/2],.003,mt.blk,8);
 for(const e of[-1,1])G.box(u+e*w/2,u+e*(w/2+.0012),f+s*.030,f+s*.040,z-.005,z+.005,mt.snL);shade('x',f,s,u,z-.02,w,h,.035,.45)}
// خزانة خرطوم الحريق: صاج ستيل، بابين، مفصلات بيانو، قفلين غاطسين، وطباعة حمراء
const FCP=[],FCN=[],DEC=[];onPush(DEC,uc);
function hoseCab(AX,f,S_,u0){const u1=u0+1.20,z0=1.02,z1=1.90,fl_=AX==='x'&&S_>0,X_=u=>fl_?u0+u1-u:u,P0=WP(AX,f,S_),P=(u,d,z)=>P0(X_(u),d,z),stl=(q,n)=>{const l=Math.hypot(...n),w=AX==='y'?[S_*n[1]/l,n[2]/l,-n[0]/l]:[(fl_?-1:1)*n[0]/l,n[2]/l,-S_*n[1]/l];for(const k of[0,1,2,0,2,3]){const v=P(...q[k]);FCP.push(v[0],v[2],-v[1]);FCN.push(...w)}};
 // n: [على طول الجدار، للخارج، فوق] تتحول لمحاور ثري
 const D=.078,b=.0025,F=(a,c,e,g,d)=>stl([[a,d,e],[c,d,e],[c,d,g],[a,d,g]],[0,1,0]);
 const A0=u0+.036,A1=u0+.303,B0=u0+.352,B1=u1-.036,Z0=z0+.024,Z1=z1-.030;
 F(u0+b,u1-b,Z1,z1-b,D);F(u0+b,u1-b,z0+b,Z0,D);F(u0+b,A0,Z0,Z1,D);F(A1,B0,Z0,Z1,D);F(B1,u1-b,Z0,Z1,D);
 for(const[a,c,sx]of[[u0,u0+b,-1],[u1,u1-b,1]]){stl([[a,0,z0],[a,D-b,z0],[a,D-b,z1],[a,0,z1]],[sx,0,0]);stl([[a,D-b,z0],[c,D,z0],[c,D,z1],[a,D-b,z1]],[sx,1,0])}
 for(const[a,c,sz]of[[z0,z0+b,-1],[z1,z1-b,1]]){stl([[u0,0,a],[u1,0,a],[u1,D-b,a],[u0,D-b,a]],[0,0,sz]);stl([[u0,D-b,a],[u1,D-b,a],[u1,D,c],[u0,D,c]],[0,1,sz])}
 for(const[a,c]of[[A0,A1],[B0,B1]]){const q=P(a,.068,Z0),r=P(c,.069,Z1);G.box(q[0],r[0],q[1],r[1],Z0,Z1,mt.gapK);const g=.0032,e=.005,a0=a+g,c0=c-g,y0=Z0+g,y1=Z1-g,d0=.0795,d1=.0835;F(a0+e,c0-e,y0+e,y1-e,d1);
  stl([[a0,d0,y0],[a0+e,d1,y0+e],[a0+e,d1,y1-e],[a0,d0,y1]],[-1,1.1,0]);stl([[c0,d0,y0],[c0-e,d1,y0+e],[c0-e,d1,y1-e],[c0,d0,y1]],[1,1.1,0]);stl([[a0,d0,y0],[c0,d0,y0],[c0-e,d1,y0+e],[a0+e,d1,y0+e]],[0,1.1,-1]);stl([[a0,d0,y1],[c0,d0,y1],[c0-e,d1,y1-e],[a0+e,d1,y1-e]],[0,1.1,1]);
  for(const[x,sx]of[[a0,-1],[c0,1]])stl([[x,.069,y0],[x,d0,y0],[x,d0,y1],[x,.069,y1]],[sx,0,0]);for(const[z,sz]of[[y0,-1],[y1,1]])stl([[a0,.069,z],[c0,.069,z],[c0,d0,z],[a0,d0,z]],[0,0,sz])}
 for(const u of[A0+.0006,B1-.0006])for(let k=0;k<11;k++){const h=(Z1-Z0-.02)/11,z=Z0+.01+h*k;G.cyl(P(u,.0785,z+.0012),P(u,.0785,z+h-.0012),.0042,mt.sn,10)}
 for(const[u,z]of[[A1-.070,1.432],[B0+.068,1.418]]){latW(AX,f,S_,X_(u),z,[[.045,.0835],[.0446,.0862],[.042,.0876],[.0385,.0872],[.0365,.0850],[.0355,.0842]],[mt.sn,mt.snH,mt.snH,mt.sn,mt.snL],44);latW(AX,f,S_,X_(u),z,[[.0356,.08425],[.030,.0839],[.018,.0837],[0,.0836]],[mt.dish,mt.dish,mt.snL],36);
  const t=-.12,c=Math.cos(t),e=Math.sin(t),q=(a,v,d)=>P(u+a*c-v*e,d,z+a*e+v*c),L=[[-.0335,0],[-.022,.0066],[-.006,.0098],[.010,.0098],[.024,.0062],[.0335,0],[.024,-.0062],[.010,-.0098],[-.006,-.0098],[-.022,-.0066]],i0=G.p.length/3;
  for(let i=0;i<10;i++){const A=L[i],B=L[(i+1)%10],m=[(A[0]+B[0])/2,(A[1]+B[1])/2],nn=AX==='y'?[0,m[0]*c-m[1]*e,m[0]*e+m[1]*c]:[m[0]*c-m[1]*e,0,m[0]*e+m[1]*c];facing([q(A[0],A[1],.084),q(B[0],B[1],.084),q(B[0]*.93,B[1]*.86,.0925),q(A[0]*.93,A[1]*.86,.0925)],nn,mt.sn);const T3=[q(A[0]*.93,A[1]*.86,.0925),q(B[0]*.93,B[1]*.86,.0925),q(0,0,.0945)];facing([T3[0],T3[1],T3[2],T3[2]],AX==='y'?[S_,0,0]:[0,S_,0],mt.snH)}}
 const dc=(id,a,c,e,g)=>DEC.push({id,ax:AX,c:f+S_*.0847,u:X_((a+c)/2),z:(e+g)/2,w:c-a,h:g-e,s:S_});dc('f_ext',A0+.012,A1-.006,Z0+.03,Z0+.545);dc('f_hose',B0+.012,B1-.03,Z0+.04,Z1-.17);
 shade(AX,f,S_,(u0+u1)/2,(z0+z1)/2-.02,u1-u0,z1-z0,.045,.5);
 const bb=(a,c,d,e,g,m)=>{const p=P(a,0,0),q=P(c,d,0);G.box(p[0],q[0],p[1],q[1],e,g,m)};bb(u0-.155,u1+.155,.026,.865,z0,mt.black);bb(u0-.155,u0,.026,z0,1.03,mt.black);bb(u1,u1+.155,.026,z0,1.03,mt.black)}
const dop=(a,b,h=DH,m=mt.frame,fix)=>[a,b,0,h,m,0,fix];

// ---------- أرض وسقف وإضاءة
const quadF=(g,x0,x1,y0,y1,z,m)=>g.quad([x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z],m);
function ceilQ(x0,x1,y0,y1,z,m){G.quad([x0,y1,z],[x1,y1,z],[x1,y0,z],[x0,y0,z],m)}
function room(id,name,x0,x1,y0,y1,o){o=Object.assign({h:HR,floor:mt.tile,ceil:mt.ceil,lights:[],e:1},o);ROOMS.push({id,name,x0,x1,y0,y1,h:o.h,L:o.lights,e:o.e,main:o.main!==false});
 if(o.floor)quadF(FL,x0,x1,y0,y1,0,o.floor);if(o.ceil)ceilQ(x0,x1,y0,y1,o.h,o.ceil);
 if(!o.dark)o.lights.forEach(l=>rigid(l[0],l[1],()=>{const s=l[2]||.29;if(s>.15){ceilQ(l[0]-s,l[0]+s,l[1]-s,l[1]+s,o.h-.004,mt.led)}else{G.cyl([l[0],l[1],(l[3]||o.h)-.012],[l[0],l[1],(l[3]||o.h)-.002],.085,mt.chrome,14);G.cyl([l[0],l[1],(l[3]||o.h)-.016],[l[0],l[1],(l[3]||o.h)-.011],.06,mt.led,14)}}))}
const vent=(x,y,h)=>rigid(x,y,()=>G.box(x-.29,x+.29,y-.29,y+.29,h-.03,h,mt.grille));
const line=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*(i+.5)/n);
function rail(a,b,n){const h=.92;G.cyl([a[0],a[1],a[2]+h],[b[0],b[1],b[2]+h],.028,mt.chrome,8);n=n||Math.max(2,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/.85));for(let i=0;i<=n;i++){const t=i/n,p=[0,1,2].map(k=>a[k]+(b[k]-a[k])*t);G.cyl(p,[p[0],p[1],p[2]+h],.02,mt.chrome,7)}for(const q of[.18,.36,.54,.72])G.cyl([a[0],a[1],a[2]+q],[b[0],b[1],b[2]+q],.009,mt.chrome,5)}
// طفاية
function xkit(x,y,ax,s,Z0){const o=mp(x,y),U=ax==='x'?[-s,0]:[0,s],Nn=ax==='x'?[0,s]:[s,0],W=(u,m,z)=>[o[0]+U[0]*u-Nn[0]*m,Z0+z,-(o[1]+U[1]*u-Nn[1]*m)],WN=(u,m,z)=>[U[0]*u-Nn[0]*m,z,-(U[1]*u-Nn[1]*m)];
 const C=(h,r,m)=>({c:lin(h),r,m}),E_=null;
 const T3=[[0,1,2],[0,2,3]];
 const surf=(nu,nv,F,m,uv)=>{const P=[],N=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++)P.push(F(i/nu,j/nv));const e=1e-4;for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const u=i/nu,v=j/nv,a=F(u+e,v),b=F(u-e,v),c=F(u,Math.min(1,v+e)),d=F(u,Math.max(0,v-e)),A=[0,1,2].map(k=>a[k]-b[k]),B=[0,1,2].map(k=>c[k]-d[k]),n=[A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]],l=Math.hypot(...n)||1;N.push(n.map(q=>q/l))}
  for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const q=[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i];for(const t of T3)for(const k of t){const id=q[k];XG.p.push(...W(...P[id]));XG.n.push(...WN(...N[id]));XG.c.push(...m.c);XG.k.push(m.r,m.m);const ii=id%(nu+1)/nu,jj=Math.floor(id/(nu+1))/nv;XG.u.push(...(uv?(typeof uv==='function'?uv(ii,jj):[uv[0]+uv[2]*ii,uv[1]+uv[3]*jj]):[-1,-1]))}}};
 // لف حول محور: كل قطعة من المقطع لحالها عشان تبقى الحواف حادة، والمنحنيات ناعمة
 const lathe=(pr,m,n=40,cx=0,cm=0)=>{for(let i=0;i<pr.length-1;i++)seg(pr,i,m,n,cx,cm)};
 const seg=(pr,i,m,n,cx,cm)=>{const a=pr[i],b=pr[i+1];surf(n,1,(u,v)=>{const t=u*2*PI,r=a[0]+(b[0]-a[0])*v;return[cx+r*Math.cos(t),cm+r*Math.sin(t),a[1]+(b[1]-a[1])*v]},m)};
 const dome=(z0,r0,z1,r1,m,n=44)=>surf(n,9,(u,v)=>{const t=u*2*PI,f=v*PI/2,r=r1+(r0-r1)*Math.cos(f),z=z0+(z1-z0)*Math.sin(f);return[r*Math.cos(t),r*Math.sin(t),z]},m);
 const tube=(pts,R,m,n=12,per=6)=>{const Q=[pts[0],...pts,pts[pts.length-1]],K=pts.length-1,cr=t=>{t=Math.min(Math.max(t,0),1)*K;let i=Math.min(Math.floor(t),K-1);const f=t-i,[a,b,c,d]=[Q[i],Q[i+1],Q[i+2],Q[i+3]];return[0,1,2].map(k=>.5*(2*b[k]+(c[k]-a[k])*f+(2*a[k]-5*b[k]+4*c[k]-d[k])*f*f+(3*b[k]-a[k]-3*c[k]+d[k])*f*f*f))},rad=typeof R==='function'?R:()=>R,sp=[0,1,2].map(k=>{let s=0;for(let i=1;i<pts.length;i++)s=Math.max(s,Math.abs(pts[i][k]-pts[i-1][k])/Math.hypot(...pts[i].map((q,j)=>q-pts[i-1][j])));return s}),rf=[0,0,0];rf[sp.indexOf(Math.min(...sp))]=1;
  surf(n,K*per,(u,v)=>{const p=cr(v),a=cr(v+.004),b=cr(v-.004);let d=[0,1,2].map(k=>a[k]-b[k]),l=Math.hypot(...d)||1;d=d.map(q=>q/l);const h=rf;let e=[d[1]*h[2]-d[2]*h[1],d[2]*h[0]-d[0]*h[2],d[0]*h[1]-d[1]*h[0]];l=Math.hypot(...e);e=e.map(q=>q/l);const g=[d[1]*e[2]-d[2]*e[1],d[2]*e[0]-d[0]*e[2],d[0]*e[1]-d[1]*e[0]],t=u*2*PI,r=rad(v);return[0,1,2].map(k=>p[k]+(e[k]*Math.cos(t)+g[k]*Math.sin(t))*r)},m)};
 const disc=(c,d,r,m,uv)=>{const D=d,h=Math.abs(D[2])<.95?[0,0,1]:[1,0,0];let e=[h[1]*D[2]-h[2]*D[1],h[2]*D[0]-h[0]*D[2],h[0]*D[1]-h[1]*D[0]],l=Math.hypot(...e);e=e.map(q=>q/l);const g=[D[1]*e[2]-D[2]*e[1],D[2]*e[0]-D[0]*e[2],D[0]*e[1]-D[1]*e[0]];surf(28,1,(u,v)=>{const t=u*2*PI,q=r*(1-v)+1e-5;return[0,1,2].map(k=>c[k]+(e[k]*Math.cos(t)+g[k]*Math.sin(t))*q)},m)};
 const strip=(P,w,th,m)=>{const n=P.length,D=P.map((_,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(n-1,i+1)],d=[b[0]-a[0],b[2]-a[2]],l=Math.hypot(...d);return[d[0]/l,d[1]/l]}),at=(i,[e,g])=>[P[i][0]-D[i][1]*g*th/2,P[i][1]+e*w/2,P[i][2]+D[i][0]*g*th/2],K=[[1,1],[1,-1],[-1,-1],[-1,1]],L=(a,b,t)=>a.map((q,k)=>q+(b[k]-q)*t);
  for(let i=0;i<n-1;i++)for(let k=0;k<4;k++)surf(1,1,(u,v)=>L(L(at(i,K[k]),at(i,K[(k+1)%4]),u),L(at(i+1,K[k]),at(i+1,K[(k+1)%4]),u),v),m);
  for(const[i,q]of[[0,[0,3,2,1]],[n-1,[0,1,2,3]]])surf(1,1,(u,v)=>L(L(at(i,K[q[0]]),at(i,K[q[1]]),u),L(at(i,K[q[3]]),at(i,K[q[2]]),u),v),m)};
 const patch=(r,a0,a1,z0,z1,m,uv)=>surf(18,1,(u,v)=>{const t=a0+(a1-a0)*u;return[r*Math.sin(t),-r*Math.cos(t),z0+(z1-z0)*v]},m,uv);
 // صندوق بحواف مدورة، ومعدلات ناعمة على الحواف فقط
 const rb=(a0,a1,b0,b1,c0,c1,r,m,k=2)=>{const lo=[a0,b0,c0],hi=[a1,b1,c1],R_=Array.isArray(r)?r:[r,r,r],G_=[0,1,2].map(i=>{const q=R_[i],L=[];for(let j=0;j<=k;j++)L.push(lo[i]+q*(1-Math.cos(j/k*PI/2)));for(let j=0;j<=k;j++)L.push(hi[i]-q*(1-Math.sin(j/k*PI/2)));return L});
  for(let ax_=0;ax_<3;ax_++)for(const sg of[-1,1]){let i=(ax_+1)%3,j=(ax_+2)%3;if(sg<0)[i,j]=[j,i];const A=G_[i],B=G_[j],V=(p,q)=>{const v=[0,0,0];v[ax_]=sg>0?hi[ax_]:lo[ax_];v[i]=A[p];v[j]=B[q];const c=v.map((e,n)=>Math.min(Math.max(e,lo[n]+R_[n]),hi[n]-R_[n])),d=v.map((e,n)=>(e-c[n])/(R_[n]||1)),l=Math.hypot(...d)||1,n_=d.map(e=>e/l);return[c.map((e,n)=>e+n_[n]*R_[n]),n_]};
   for(let p=0;p<A.length-1;p++)for(let q=0;q<B.length-1;q++){const Q=[V(p,q),V(p+1,q),V(p+1,q+1),V(p,q+1)];for(const t of T3)for(const e of t){XG.p.push(...W(...Q[e][0]));XG.n.push(...WN(...Q[e][1]));XG.c.push(...m.c);XG.k.push(m.r,m.m);XG.u.push(-1,-1)}}}};
 const quadT=(u0,u1,z0,z1,mm,m,uv)=>surf(1,1,(u,v)=>[u0+(u1-u0)*u,mm,z0+(z1-z0)*v],m,uv);
 return{C,surf,lathe,seg,dome,tube,disc,strip,patch,rb,quadT}}
// طفاية الحريق: نسخة من صور الطفاية القريبة (مقبض أحمر كبير، ساعة، خرطوم بحزام، ختم أصفر، ملصق الفحص، والكتابة على الجسم)
function ext(x,y,ax,s,zz){if(MP&&!RG)return rigid(x,y,()=>ext(x,y,ax,s,zz));const Z0=zz||1.198,o=mp(x,y),Nn=ax==='x'?[0,s]:[s,0],q=ax==='x'?-s:s;XS.push([o[0]+Nn[0]*-.0865,Z0+.27,-(o[1]+Nn[1]*-.0865),ax,q]);
 const{C,surf,lathe,seg,dome,tube,disc,strip,patch,rb,quadT}=xkit(x,y,ax,s,Z0),red=C('#cf1018',.16,0),dk=C('#7c1420',.30,0),blk=C('#141416',.42,0),hs=C('#1a1a1d',.26,0),st=C('#c3c4c4',.18,1),br=C('#b59d55',.26,1),rim=C('#35332f',.16,0),yel=C('#ffe21a',.4,0),wh=C('#eceae4',.4,0),pap=C('#ffffff',.36,0);
 // القاعدة والجسم
 lathe([[.001,0],[.058,0],[.0615,.003],[.0615,.030]],blk,40);surf(48,8,(u,v)=>{const t=u*2*PI,f=v*PI/2,r=.056+.024*Math.sin(f);return[r*Math.cos(t),r*Math.sin(t),.044-.034*Math.cos(f)]},red);
 lathe([[.0800,.044],[.0800,.0525],[.0806,.0532],[.0806,.0552],[.0800,.0560],[.0800,.386],[.0804,.3868],[.0804,.3884],[.0800,.3892],[.0800,.402]],red,52);dome(.402,.0800,.440,.021,red,52);
 // الحزام الأسود وماسك الخرطوم والفوهة
 lathe([[.0798,.0645],[.0820,.0648],[.0820,.0772],[.0798,.0775]],blk,52);rb(-.0905,-.0770,-.0105,.0105,.0605,.0815,.003,blk);
 lathe([[.0100,.0610],[.0130,.0614],[.0130,.0800],[.0100,.0804]],blk,24,-.0955,0);lathe([[.0096,.0790],[.0116,.0794],[.0116,.0880],[.0098,.0884]],st,24,-.0955,0);
 rb(-.1135,-.1085,-.006,.006,.066,.081,.002,blk);rb(-.1110,-.1080,-.004,.004,.088,.103,.0014,blk);
 lathe([[.0092,.063],[.0098,.052],[.0112,.024],[.0116,.0195],[.0131,.0185],[.0133,.0160],[.0126,.0145],[.0086,.0145],[.0080,.022],[.001,.023]],blk,24,-.0955,0);
 tube([[-.045,-.004,.4635],[-.072,-.005,.4570],[-.101,-.006,.4200],[-.119,-.006,.3640],[-.1245,-.005,.3000],[-.1215,-.003,.2280],[-.1110,-.001,.1520],[-.0985,0,.1020],[-.0955,0,.0780]],.0101,hs,14,5);
 // الصمام: رقبة نحاس، وصلة الخرطوم، ساعة الضغط
 lathe([[.0210,.437],[.0218,.4395],[.0218,.4460],[.0190,.4485],[.0165,.4490],[.0165,.4860],[.001,.4860]],br,28);
 tube([[-.014,-.002,.4635],[-.0235,-.003,.4635]],.0092,st,6,1);tube([[-.0225,-.003,.4635],[-.0490,-.0045,.4635]],v=>.0117-.0009*Math.min(1,Math.max(0,1.4-Math.abs(((v*3)%1)-.12)*18)),st,22,18);disc([-.0490,-.0045,.4635],[-1,0,0],.0116,st);disc([-.0225,-.003,.4635],[1,0,0],.0116,st);
 {const gz=.4690,ring=(pr,m,n=44)=>{for(let i=0;i<pr.length-1;i++){const a=pr[i],b=pr[i+1];surf(n,1,(u,v)=>{const t=u*2*PI,r=a[0]+(b[0]-a[0])*v;return[r*Math.cos(t),a[1]+(b[1]-a[1])*v,gz+r*Math.sin(t)]},m)}};
  ring([[.0125,-.012],[.0125,-.0165],[.0192,-.0175],[.0202,-.0190],[.0202,-.0285],[.0196,-.0305],[.0182,-.0313],[.0168,-.0308],[.0162,-.0296]],rim);
  surf(44,1,(u,v)=>{const t=u*2*PI,r=.0166*(1-v)+1e-5;return[r*Math.cos(t),-.0296,gz+r*Math.sin(t)]},pap,(u,v)=>{const t=u*2*PI,r=128*(1-v);return[(1185+r*Math.cos(t))/2048,1-(1910-r*Math.sin(t))/2048]});
  ring([[.0052,-.0290],[.0052,-.0312],[.0046,-.0322],[.0012,-.0324],[.0004,-.0318]],C('#8f8f8a',.18,1),24)}
 // المقبضين: صاج أحمر غامق بجوانب
 const P2=(P,t)=>{t=Math.min(Math.max(t,0),1)*(P.length-1);const i=Math.min(Math.floor(t),P.length-2),f=t-i;return P[i].map((e,k)=>e+(P[i+1][k]-e)*f)},lev=(P,w,H_,m)=>{strip(P.map(q=>[q[0],0,q[1]]),w,.0022,m);for(const e of[-1,1])for(const d of[0,.0016]){const mm=e*(w/2-d);const f=(u,v)=>{const q=P2(P,u),h=P2(H_,u)[0];return[q[0],mm,q[1]-h*v]};(e>0)===(d>0)?surf(P.length*2-2,1,(u,v)=>f(u,1-v),m):surf(P.length*2-2,1,f,m)}};
 lev([[-.0205,.4875],[-.004,.4950],[.012,.5010],[.034,.5110],[.058,.5215],[.078,.5270],[.090,.5275],[.0955,.5245]],.0270,[[.0300],[.0250],[.0165],[.0120],[.0115],[.0105],[.0080],[.0030]],dk);
 surf(1,1,(u,v)=>[-.0205,.0135-.027*u,.4575+.030*v],dk);
 lev([[.010,.4790],[.026,.4760],[.050,.4690],[.072,.4590],[.090,.4460],[.102,.4310]],.0240,[[.0150],[.0150],[.0130],[.0110],[.0090],[.0040]],dk);
 rb(-.004,.006,-.0155,-.0135,.4900,.4975,.0008,C('#c32a1c',.3,0));
 // المسمار والختم الأصفر
 tube([[.0135,-.0205,.4895],[.0135,.0175,.4895]],.0019,st,8,1);tube([[.0110,-.0165,.4925],[.0110,-.0150,.4925]],.0020,wh,10,1);disc([.0110,-.0165,.4925],[0,-1,0],.0020,wh);
 tube(Array.from({length:17},(_,k)=>[.0135+.0110*Math.sin(k*PI/8),.0190+.001*Math.cos(k*PI/8),.4790+.0110*Math.cos(k*PI/8)]),.0011,st,7,2);tube([[.0165,-.0200,.4885],[.0235,-.0205,.4880],[.0310,-.0200,.4878]],.0010,dk,6,2);
 tube([[.0145,-.0215,.4860],[.0143,-.0222,.4930],[.0130,-.0225,.4995]],v=>.0011+.0006*Math.max(0,Math.sin(v*7*2*PI)),yel,6,12);rb(.0100,.0162,-.0252,-.0198,.4990,.5070,.0010,yel);
 {const c=[[.0040,.5080],[.0215,.5085],[.0285,.5165],[.0085,.5150]];for(const[m0,fl]of[[-.0262,0],[-.0190,1]])surf(1,1,(u,v)=>{const q=fl?1-u:u,a=c[0].map((e,k)=>e+(c[1][k]-e)*q),b=c[3].map((e,k)=>e+(c[2][k]-e)*q);return[a[0]+(b[0]-a[0])*v,m0,a[1]+(b[1]-a[1])*v]},yel);for(let i=0;i<4;i++){const a=c[i],b=c[(i+1)%4];surf(1,1,(u,v)=>[a[0]+(b[0]-a[0])*(1-u),-.0262+.0072*(1-v),a[1]+(b[1]-a[1])*(1-u)],yel)}}
 tube([[.0070,-.0225,.5130],[-.0020,-.0225,.5190],[-.0140,-.0215,.5225],[-.0270,-.0200,.5215]],v=>.0010*(1-.5*v)+(v<.45?.0006*Math.max(0,Math.sin(v*22*2*PI)):0),yel,6,10);
 // مقبض الحمل الأحمر الكبير
 tube([[.020,.034,.4180],[.046,.037,.4400],[.080,.040,.4520],[.112,.0425,.4400],[.1300,.0440,.4060],[.1355,.0445,.3500],[.1360,.0445,.2700],[.1345,.0440,.2050],[.1240,.0425,.1660],[.1000,.0390,.1480],[.0700,.0330,.1460],[.0500,.0260,.1470]],.0136,red,16,5);
 // حمالة الجدار
 rb(-.017,.017,.0835,.0880,.420,.500,.0015,st);tube([[0,.0140,.4530],[0,.0850,.4530]],.0050,st,8,1);for(const q of[-1,1])tube([[q*.0215,-.004,.4515],[q*.0215,.0500,.4515],[q*.0130,.0850,.4515]],.0030,st,7,3);
 // الكتابة البيضاء على الجسم ثم الملصق الأبيض فوقها
 patch(.08018,-.601,.996,.3137,.3420,red,[0.000000,0.167480,0.452148,0.100098]);patch(.08018,-.601,.996,.0846,.1184,red,[0.000000,0.028320,0.452148,0.119629]);patch(.08018,1.105,2.583,.0846,.3420,red,[0.512695,0.137695,0.390625,0.862305]);patch(.08048,-.782,1.012,.114,.320,pap,[0.000488,0.271973,0.505859,0.727539])}
// زر إنذار الحريق: علبة حمراء مدورة، نافذة بيضاء بنقطة وسهمين، وفتحة المفتاح تحت
function callPt(x,f,z,s=-1){if(MP&&!RG)return rigid(x,f,()=>callPt(x,f,z,s));const{C,rb,quadT,tube,disc}=xkit(x,f,'x',s,z),red=C('#dc171f',.17,0),d=C('#7e0d12',.3,0),blk=C('#111113',.4,0),w=.0465;
 rb(-w+.003,w-.003,-.012,0,-w+.003,w-.003,.002,d);rb(-w,w,-.050,-.009,-w,w,[.006,.010,.006],red,4);rb(-w+.004,w-.004,-.0522,-.040,.0265,w-.004,.0026,red);
 rb(-.0330,.0330,-.0512,-.045,-.0190,.0190,.0012,d);quadT(-.0312,.0312,-.0172,.0172,-.05135,C('#ffffff',.30,0),[0.651855,0.040527,0.175781,0.092773]);
 rb(-.0105,.0105,-.0514,-.045,-.0375,-.0290,.0018,d);tube([[0,-.0505,-.0332],[0,-.0522,-.0332]],.0030,blk,16,1);disc([0,-.0522,-.0332],[0,-1,0],.0030,blk);
 shade('x',f,s,x,z-.010,.098,.100,.022,.55)}
// جرس الإنذار بفلاش: علبة حمراء طويلة، شبك سماعة، وعدسة
function sounder(x,f,z,s=-1){if(MP&&!RG)return rigid(x,f,()=>sounder(x,f,z,s));const{C,rb,quadT,tube,disc,surf}=xkit(x,f,'x',s,z),red=C('#d0161e',.17,0),d=C('#6d0b10',.3,0),blk=C('#160809',.5,0),w=.052,h=.068;
 rb(-w+.004,w-.004,-.014,0,-h+.004,h-.004,.002,d);rb(-w,w,-.066,-.011,-h,h,[.007,.014,.009],red,4);
 for(let k=0;k<6;k++)rb(-.031,.031,-.0668,-.060,-.052+k*.0085,-.0480+k*.0085,.0009,blk,2);
 rb(-.0150,.0150,-.0680,-.060,.0095,.0395,.0040,d);surf(28,8,(u,v)=>{const t=u*2*PI,q=v*PI/2,r=.0105*Math.cos(q)+1e-5;return[r*Math.cos(t),-.0675-.0075*Math.sin(q),.0245+r*Math.sin(t)]},C('#f3efe9',.14,0));
 for(const e of[-1,1]){tube([[e*(w-.012),-.0650,h-.012],[e*(w-.012),-.0668,h-.012]],.0028,d,12,1);disc([e*(w-.012),-.0668,h-.012],[0,-1,0],.0028,d)}
 shade('x',f,s,x,z-.016,.110,.146,.034,.6)}
// مفتاح نور: إطار أبيض مدور، كبسة مايلة شوي، وخط ظل حولها. k=1 مخرج كهرب بفتحات
function plateSw(x,f,z,s=-1,k=0){if(MP&&!RG)return rigid(x,f,()=>plateSw(x,f,z,s,k));const{C,rb,surf,tube,disc}=xkit(x,f,'x',s,z),wh=C('#ffffff',.34,0),g=C('#9d9d98',.5,0),w=.0430;
 rb(-w,w,-.0095,0,-w,w,[.004,.0045,.004],wh,3);rb(-.0325,.0325,-.0100,-.006,-.0325,.0325,.0004,g,1);
 if(!k){const a=.0314,P=[[-a,-.0118],[-a*.2,-.0132],[a*.86,-.0158],[a,-.0146]];for(let i=0;i<3;i++)surf(1,1,(u,v)=>{const z_=P[i][0]+(P[i+1][0]-P[i][0])*v;return[-a+2*a*u,P[i][1]+(P[i+1][1]-P[i][1])*v,z_]},wh);for(const e of[-1,1])for(let i=0;i<3;i++)surf(1,1,(u,v)=>{const q=e>0?u:1-u,z_=P[i][0]+(P[i+1][0]-P[i][0])*v,m=P[i][1]+(P[i+1][1]-P[i][1])*v;return[e*a,m+(-.006-m)*q,z_]},wh);surf(1,1,(u,v)=>[-a+2*a*u,-.006+(-.0118+.006)*v,-a],wh);surf(1,1,(u,v)=>[-a+2*a*u,-.0146+(.0086)*v,a],wh);rb(-.0055,.0055,-.0152,-.012,.0170,.0186,.0003,C('#c9534a',.4,0),1)}
 else{rb(-.0312,.0312,-.0112,-.006,-.0312,.0312,.0012,wh,2);const d=C('#3a3a3c',.6,0);rb(-.0022,.0022,-.01135,-.010,.0070,.0170,.0002,d,1);for(const e of[-1,1])rb(e*.0112-.0036,e*.0112+.0036,-.01135,-.010,-.0110,-.0066,.0002,d,1)}
 shade('x',f,s,x,z-.004,.088,.088,.010,.42)}

const dirs={n:[0,1],s:[0,-1],e:[1,0],w:[-1,0]};
function L(x,y,a){const c=Math.cos(a),s=Math.sin(a);return{b:(u0,u1,v0,v1,z0,z1,m,t)=>{const g=new Geo();g.box(u0,u1,v0,v1,z0,z1,m,t);for(let i=0;i<g.p.length;i+=3){const u=g.p[i],v=-g.p[i+2],nu=g.n[i],nv=-g.n[i+2],w=mp(x+u*c-v*s,y+u*s+v*c);g.p[i]=w[0];g.p[i+2]=-w[1];g.n[i]=nu*c-nv*s;g.n[i+2]=-(nu*s+nv*c)}for(const k of['p','n','c','k'])for(const q of g[k])G[k].push(q)},p:(u,v,z)=>[x+u*c-v*s,y+u*s+v*c,z]}}
const boardS=[mt.board];
const CUT=[];
// ================= مخطط الدور الأول =================
const FG=[],PA=[];
mt.greyN.c=M('#c3c3c5',0,.3).c;mt.gFt=M('#cbcbcc',0,.3);mt.gFh=M('#dcdcdd',0,.35);mt.gFl=M('#a2a2a3',0,.2);mt.greyF.c=M('#c9c9ca',0,.3).c;Object.assign(mt,{gLt:M('#c3c3c5',0,.3),gCup:M('#8d918f',0,.6),frB:M('#1f2022',0,.2),stp:M('#dfe1e6',0,.25),flat:M('#e4e5e7',0,.2),jw:M('#96999d',0,.2),legB:M('#a9b1bd',10,.7),redB:M('#9c1f2c',0,.2),sill:M('#b9a566',0,.2),gfr:M('#6f7274',0,.25),pch:M('#8b8a84',10,.6),lkK:M('#26282b',0,.7),pw:M('#eceef0',0,.2),floorD:M('#8e9092',2,.35),tbl:M('#4b66d6',0,.35)});
mt.mar=M('#5c2f44',15,.6);mt.crt=M('#e9eaec',0,.25);mt.crt2=M('#d3d5d6',0,.3);mt.dfr=M('#dcdddd',0,.2);mt.dfA=M('#c6c8c8',0,.15);mt.dfB=M('#b0b2b3',0,.1);mt.dfK=M('#4a4d50',0,.05);mt.blkG=M('#0d0d0f',0,1.1);mt.flat.c=mt.flat.c.map(v=>v*1.15);mt.wood=M('#6f6d78',5,.3);mt.woodF=M('#625f69',5,.3);mt.fLo.g=.2;mt.gEdL=M('#b9c4b8',0,.5);mt.bgeL=M('#e6e0d0',0,.28);mt.bge=M('#d2cbb9',0,.3);mt.tileW.c=mt.tileW.c.map(v=>v*1.22);mt.tri1=M('#1b1c1f',0,.62);mt.tri2=M('#cbbd98',2,.4);mt.tri3=M('#77756b',2,.4);mt.white.c=mt.white.c.map(v=>v);mt.ceil.c=mt.ceil.c.map(v=>v*.53);mt.ceilP.c=mt.ceilP.c.map(v=>v*.48);mt.gran.c=mt.gran.c.map(v=>v*.58);mt.floorG.c=mt.floorG.c.map(v=>v*.46);mt.floorD.c=mt.floorD.c.map(v=>v*.5);mt.tri2.c=mt.tri2.c.map(v=>v*.62);mt.tri3.c=mt.tri3.c.map(v=>v*.5);
const D0=26.4,S2=1.335,X2=y=>D0+(y+7.33)*S2,Y2=x=>(3.78-x)*S2-.39,HS=2.495,HW=2.52;
// جدار بوجه معروف: f مكان الوجه، s اتجاهه، op فتحات، sb نمط الوجه الخلفي
function face(ax,f,s,a,b,st,op=[],sb='none',h=HW){wall(ax,f-s*TH/2,a,b,s<0?st:sb,s<0?sb:st,op,h)}
const dr=(ax,f,s,a,b,o)=>{const op_=o&&(o.site&&window.F1SITE||o.open||(o.L&&o.L.open)||(o.R&&o.R.open));if(!op_)pbox(ax,f,s,a-.05,b+.05,-TH-.012,-TH-.004,0,(o&&o.h)||DH,mt.blk);if(!op_)pbox(ax,f,s,a,b,-TH,-.02,0,.0045,mt.gapK);door(ax,f-s*TH/2,a,b,Object.assign({side:-s,auto:false,h:DH},o))};
// ركن خارجي: يقفل الزاوية بين جدارين
const crn=(x,y,sx,sy)=>{for(const[z0,z1,d,m]of[[0,.13,.022,mt.black],[.13,1.03,.008,mt.gran],[1.03,1.19,.026,mt.black]])G.box(x,x+sx*d,y,y+sy*d,z0,z1,m)};
const O=(a,b,m=mt.frame,h=DH,fix)=>[a,b,0,h,m,0,fix];
const pbox=(ax,f,s,u0,u1,d0,d1,z0,z1,m)=>{const P=WP(ax,f,s),a=P(u0,d0,z0),b=P(u1,d1,z1);G.box(a[0],b[0],a[1],b[1],z0,z1,m)};
const right=(ax,s)=>ax==='x'?-s:s;   // يمين المشاهد على الجدار
// لوحة الإعلانات: ظهر رمادي، ملصقين كبار، لوحة وسط، ولافتة إعلانات الفرسان
function board(ax,f,s,u,ids,ads='ads',k=1){const W=2.44,z0=1.215,z1=2.305,r=right(ax,s),P=WP(ax,f,s);
 pbox(ax,f,s,u-W/2,u+W/2,0,.022,z0,z1,mt.board);sweep(ax,f,s,[[u-W/2,z0,-1,-1],[u-W/2,z1,-1,1],[u+W/2,z1,1,1],[u+W/2,z0,1,-1]],[[-.003,.0222],[0,.018],[0,0]],[mt.snH,mt.snL],true);shade(ax,f,s,u,(z0+z1)/2,W,z1-z0,.035,.42);
 const one=(id,q,z,w,h)=>{const c=f+s*.022;pbox(ax,c,s,q-w/2,q+w/2,0,.005,z-h/2,z+h/2,mt.paper);PH.push({id,ax,c:c+s*.0062,u:q,z,w,h,s});
  // قوائم بيضاء على الجنبين، وقضيب ستيل فوق وتحت، ورف أبيض
  for(const e of[-1,1]){pbox(ax,c,s,q+e*(w/2+.016)-.016,q+e*(w/2+.016)+.016,0,.026,z-h/2-.03,z+h/2+.03,mt.wTop);const a=P(q-w/2,.036,z+e*(h/2+.006)),b=P(q+w/2,.036,z+e*(h/2+.006));G.cyl(a,b,.0085,mt.chrome,12)}
  pbox(ax,c,s,q-w/2+.02,q+w/2-.02,.004,.034,z-h/2-.044,z-h/2-.018,mt.wTop);shade(ax,c,s,q,z-.01,w+.05,h+.05,.02,.42)};
 one(ids[0],u-r*.755,1.765,.70,.965);one(ids[1],u,1.625,.50,.665);one(ids[2],u+r*.755,1.765,.70,.965);
 const c=f+s*.022,w=.52,h=.20,z=2.165;pbox(ax,c,s,u-w/2,u+w/2,.014,.020,z-h/2,z+h/2,mt.acE);PH.push({id:ads,ax,c:c+s*.0212,u,z,w,h,s});for(const e of[-1,1])for(const g of[-1,1])latW(ax,c,s,u+e*(w/2-.022),z+g*(h/2-.022),[[.0085,.020],[.0085,.024],[.006,.0255],[0,.0258]],mt.chrome,14);shade(ax,c,s,u,z-.012,w,h,.018,.45)}
const plate=(id,ax,f,s,u,z=1.86)=>nplate(id,ax,f,s,u,z,.47);
const pfW=(id,ax,f,s,u,z)=>{const k=['gsk','pfE','pfI','pf'],o=k.map(n=>mt[n]);mt.gsk=mt.pfE=mt.frB;mt.pfI=mt.pf=mt.wTop;pframe(id,ax,f,s,u,z,.30,.38);k.forEach((n,i)=>mt[n]=o[i])};
const paper=(ax,f,s,u,z=1.58,id='blank')=>pframe(id,ax,f,s,u,z,.30,.38);
// أدوات صغيرة على أي جدار
const onW=(ax,f,s,u,fn)=>{if(ax==='x')fn(u,f,s)};
const sw=(ax,f,s,u,z=1.30,k=0)=>{const w=.043;pbox(ax,f,s,u-w,u+w,0,.0095,z-w,z+w,mt.wTop);pbox(ax,f,s,u-.031,u+.031,.0095,.0125,z-.031,z+.031,k?mt.snH:mt.white);if(k)for(const e of[-1,1])pbox(ax,f,s,u+e*.011-.003,u+e*.011+.003,.0125,.0127,z-.004,z+.004,mt.blk);shade(ax,f,s,u,z-.004,.088,.088,.010,.42)};
const stripF=(x0,y0,x1,y1,w=.095)=>{const l=Math.hypot(x1-x0,y1-y0),a=-(y1-y0)/l*w/2,b=(x1-x0)/l*w/2;const Q=[[x0+a,y0+b,.0012],[x0-a,y0-b,.0012],[x1-a,y1-b,.0012],[x1+a,y1+b,.0012]];FL.quad(...Q,mt.stp);FL.quad(...Q.reverse(),mt.stp)};
const jointW=(ax,f,s,u,z1=2.495)=>{pbox(ax,f,s,u-.055,u+.055,0,.012,0,z1,mt.jw)};
// مثلثات الأرض: k=1 الزاوية القائمة شمال غرب، k=-1 جنوب شرق
const tri=(x,y,k,m)=>{const g=.61;if(k===2)return FL.tri([x,y,.001],[x-g,y,.001],[x,y-g,.001],m);const A=[x,y,.001],B=[x+k*g,y,.001],C=[x,y-k*g,.001];FL.tri(A,C,B,m)};
const [TT,TK,TG]=[mt.tri2,mt.tri1,mt.tri3];
// سقف: بلاط 60 في الوسط، وحافة جبس نازلة على الجوانب m=[غرب،شرق،جنوب،شمال]
function ceilM(x0,x1,y0,y1,m=[0,0,0,0],h=HC,q=HS){const[a,b,c,d]=[x0+m[0],x1-m[1],y0+m[2],y1-m[3]],W=mt.ceilP;ceilQ(a,b,c,d,h,mt.ceil);
 if(m[0])ceilQ(x0,a,y0,y1,q,W);if(m[1])ceilQ(b,x1,y0,y1,q,W);if(m[2])ceilQ(a,b,y0,c,q,W);if(m[3])ceilQ(a,b,d,y1,q,W);
 if(m[0])G.quad([a,c,q],[a,d,q],[a,d,h],[a,c,h],W);if(m[1])G.quad([b,d,q],[b,c,q],[b,c,h],[b,d,h],W);if(m[2])G.quad([b,c,q],[a,c,q],[a,c,h],[b,c,h],W);if(m[3])G.quad([a,d,q],[b,d,q],[b,d,h],[a,d,h],W)}
// مخرج هواء مربع بطبقات
const diff=(x,y,h=HC)=>{const Q=(a,za,b,zb,m)=>{for(const[p,q,r,t]of[[-1,-1,1,-1],[1,-1,1,1],[1,1,-1,1],[-1,1,-1,-1]])G.quad([x+p*a,y+q*a,za],[x+p*b,y+q*b,zb],[x+r*b,y+t*b,zb],[x+r*a,y+t*a,za],m)};Q(.299,h-.003,.272,h-.007,mt.dfr);Q(.272,h-.007,.268,h+.0,mt.dfK);for(let i=0;i<6;i++){const a=.262-i*.042;Q(a,h-.012,a-.026,h-.003,i%2?mt.dfB:mt.dfA);Q(a+.002,h-.004,a,h-.012,mt.dfK)}ceilQ(x-.268,x+.268,y-.268,y+.268,h-.0028,mt.dfK)};
// السقف كامل: بلاط غاطس 60×60 وحواليه جبس بحافة نازلة 2 سم
function ceilAll(foot,tiles,lip=.07){const cut=(k,a)=>[...new Set([...foot,...tiles].flatMap(q=>[q[a],q[a+1]]).map(v=>+v.toFixed(3)))].sort((p,q)=>p-q),X=cut(0,0),Y=cut(0,2),W=mt.ceilP,inR=(L,x,y)=>L.some(q=>x>q[0]&&x<q[1]&&y>q[2]&&y<q[3]),n=X.length-1,m=Y.length-1,T_=[];
 const at=(i,j)=>i<0||j<0||i>=n||j>=m?0:T_[i][j];for(let i=0;i<n;i++){T_[i]=[];for(let j=0;j<m;j++){const x=(X[i]+X[i+1])/2,y=(Y[j]+Y[j+1])/2;T_[i][j]=!inR(foot,x,y)?0:inR(tiles,x,y)?2:1}}
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){const t=T_[i][j];if(!t)continue;const[a,b,c,d]=[X[i],X[i+1],Y[j],Y[j+1]];ceilQ(a,b,c,d,t===2?HC:HS,t===2?mt.ceil:W);if(t!==2)continue;
  if(at(i-1,j)===1)G.box(a-lip,a,c-lip*(at(i,j-1)===1),d+lip*(at(i,j+1)===1),HS-.007,HC,W);if(at(i+1,j)===1)G.box(b,b+lip,c-lip*(at(i,j-1)===1),d+lip*(at(i,j+1)===1),HS-.007,HC,W);if(at(i,j-1)===1)G.box(a,b,c-lip,c,HS-.007,HC,W);if(at(i,j+1)===1)G.box(a,b,d,d+lip,HS-.007,HC,W)}}
const spk=(x,y,h=HC)=>{G.cyl([x,y,h-.014],[x,y,h],.088,mt.grB2,28,.095);G.cyl([x,y,h-.016],[x,y,h-.014],.074,mt.grB4,28)};
const spr=(x,y,h=HC)=>{G.cyl([x,y,h-.010],[x,y,h],.036,mt.wTop,20);G.cyl([x,y,h-.045],[x,y,h-.010],.009,mt.chrome,10);G.cyl([x,y,h-.048],[x,y,h-.045],.016,mt.chrome,14)};
const hexit=(x,y,ax="y")=>{const X_=ax==="y";const P=[];for(let i=0;i<28;i++){const t=2*PI*i/28,c=Math.cos(t);P.push([Math.sin(t)*.030,Math.sign(c)*Math.max(0,.17-.03)+c*.03])}const R=(k,z)=>P.map(p=>{const u=p[0]*k,v=p[1]*(1+(k-1)*.2);return X_?[x+u,y+v,z]:[x+v,y-u,z]});ringsG([R(1.25,HC),R(1.25,HC-.018),R(1,HC-.028),R(.8,HC-.030)].reverse(),mt.grB1);X_?G.box(x-.004,x+.004,y-.15,y+.15,HC-.225,HC-.028,mt.green):G.box(x-.15,x+.15,y-.004,y+.004,HC-.225,HC-.028,mt.green);for(const s of[-1,1])PH.push({id:s<0?'exarr':'exarr2',ax,c:(X_?x:y)+s*.0052,u:X_?y:x,z:HC-.126,w:.30,h:.19,s})};
const SX=x=>5.2+.605*Math.round((x-5.2)/.605);
// بنر واقف
function roll(id,x,y,r,w=.80,h=1.98){PH.push({id,ax:'x',c:y,u:x,z:.075+h/2,w,h,s:1,rot:r});const q=L(x,y,r);q.b(-w/2-.02,w/2+.02,-.075,.015,.012,.075,mt.snH);q.b(-w/2-.01,w/2+.01,-.018,-.001,.075+h,.075+h+.024,mt.snH);q.b(-w/2,w/2,-.008,-.0025,.07,.08+h,mt.wTop);for(const e of[-1,1])q.b(e*(w/2-.13)-.022,e*(w/2-.13)+.022,-.20,.16,0,.012,mt.snH);G.cyl(q.p(0,-.045,.07),q.p(0,-.012,.08+h),.007,mt.steel,8);const c=Math.abs(Math.cos(r)),n=Math.abs(Math.sin(r)),a=c*w/2+n*.1,b=n*w/2+c*.1;solid(x-a,x+a,y-b,y+b,0,2);occ(x-a,x+a,y-b,y+b,.55)}
// مقعد جلد عنابي مقوس. a اتجاه التقوس للخارج
function pouf(x,y,a,len=1.30,dp=.52,h=.43){const R=1.15,al=len/2/R,n=30,rc=.042,cx=x-Math.cos(a)*(R-dp/2),cy=y-Math.sin(a)*(R-dp/2),ro=R-rc,ri=R-dp+rc,b=al-rc/R,m=mt.mar;
 // محيط بزوايا مدورة: d المسافة من الحافة للداخل
 const ring=(d,z)=>{const P=[],o=rc-d,ad=(r0,t,ang)=>P.push([cx+r0*Math.cos(t)+o*Math.cos(ang),cy+r0*Math.sin(t)+o*Math.sin(ang),z]);
  for(let i=0;i<=n;i++){const t=a-b+2*b*i/n;ad(ro,t,t)}for(let i=1;i<=6;i++)ad(ro,a+b,a+b+PI/2*i/6);for(let i=0;i<=6;i++)ad(ri,a+b,a+b+PI/2+PI/2*i/6);for(let i=1;i<n;i++){const t=a+b-2*b*i/n;ad(ri,t,t+PI)}for(let i=0;i<=6;i++)ad(ri,a-b,a-b+PI+PI/2*i/6);for(let i=0;i<6;i++)ad(ro,a-b,a-b-PI/2+PI/2*i/6);return P};
 const L_=[ring(.012,.010),ring(.003,.018),ring(0,.03),ring(0,h*.5),ring(.0008,h-rc)];for(let i=1;i<=7;i++){const t=PI/2*i/7;L_.push(ring(rc*(1-Math.cos(t)),h-rc+rc*Math.sin(t)))}ringsG(L_,m);
 const p_=(r0,t)=>[cx+r0*Math.cos(t),cy+r0*Math.sin(t),h];for(let i=0;i<n;i++){const t=a-b+2*b*i/n,u=a-b+2*b*(i+1)/n;G.quad(p_(ri,t),p_(ro,t),p_(ro,u),p_(ri,u),m)}
 ringsG([ring(.02,0),ring(.02,.012)],mt.blk);
 const ps=ring(0,0),xs=ps.map(p=>p[0]),ys=ps.map(p=>p[1]);const bb=[Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys)];solid(...bb,0,.5);occ(...bb,.85);return bb}
// كرسي انتظار ستيل ثلاثي
function bench(x0,y,w=1.75){const m=mt.seat,n=3,sw_=w/n;for(let i=0;i<n;i++){const a=x0+i*sw_+.02,b=a+sw_-.04;const pr=[[.08,.80],[.10,.62],[.13,.47],[.18,.425],[.28,.41],[.42,.415],[.52,.435],[.55,.425]],i0=G.p.length/3;for(let k=0;k<pr.length-1;k++){const p=pr[k],q=pr[k+1];for(const o of[0,.012]){const A=[a,y-p[0]-o*.5,p[1]-o],B=[b,y-p[0]-o*.5,p[1]-o],C=[b,y-q[0]-o*.5,q[1]-o],D=[a,y-q[0]-o*.5,q[1]-o];o?G.quad(D,C,B,A,m):G.quad(A,D,C,B,m);if(o)0}}G.smooth2(i0);
  for(const u of[a,b])for(let k=0;k<pr.length-1;k++){const p=pr[k],q=pr[k+1];G.cyl([u,y-p[0],p[1]-.004],[u,y-q[0],q[1]-.004],.009,mt.chrome,8)}
  // ثقوب الظهر والمقعد
  for(let r=0;r<4;r++)for(let c=0;c<7;c++){const u=a+.07+(b-a-.14)*c/6,z=.55+r*.055,d=.0958+(.62-z)*.12+(z>.62?-(z-.62)*.23:0)+.004;G.cyl([u,y-d-.004,z],[u,y-d-.0055,z],.008,mt.blkS,8)}
  }
 G.box(x0+.05,x0+w-.05,y-.36,y-.30,.34,.39,mt.steel);for(const u of[x0+.22,x0+w-.22]){G.box(u-.022,u+.022,y-.35,y-.31,.05,.35,mt.steel);G.box(u-.025,u+.025,y-.58,y-.08,.03,.06,mt.steel);for(const e of[-.56,-.10])G.cyl([u,y+e,0],[u,y+e,.03],.02,mt.blk,10)}
 for(let i=0;i<=n;i++){const u=x0+i*sw_;G.box(u-.018,u+.018,y-.50,y-.20,.60,.622,mt.chrome);G.cyl([u,y-.46,.40],[u,y-.48,.60],.011,mt.chrome,8);G.cyl([u,y-.22,.40],[u,y-.22,.60],.011,mt.chrome,8)}
 solid(x0,x0+w,y-.6,y,0,.8);occ(x0,x0+w,y-.55,y-.05,.7)}
// زبالة سوداء بغطا وعجلات
function bigBin(x,y,a=0){const q=L(x,y,a),R=(w,d,z,o=0)=>{const P=[];const r=.05;for(const[cx,cy,t0]of[[w-r,d-r,0],[-w+r,d-r,90],[-w+r,-d+r,180],[w-r,-d+r,270]])for(let k=0;k<=5;k++){const t=(t0+18*k)*PI/180;P.push(q.p(cx+r*Math.cos(t),cy+r*Math.sin(t)+o,z))}return P};
 ringsG([R(.16,.15,.02),R(.20,.20,.55),R(.205,.205,.57),R(.215,.215,.575),R(.215,.215,.60)],mt.binG);ringsG([R(.225,.225,.595),R(.23,.23,.605),R(.225,.225,.64),R(.19,.19,.665)],mt.blkS);fanG(R(.19,.19,.665),mt.blkS,true);
 G.cyl(q.p(-.14,-.235,.61),q.p(.14,-.235,.61),.013,mt.binG,10);for(const e of[-1,1])G.cyl(q.p(e*.17,-.15,.05),q.p(e*.20,-.15,.05),.05,mt.blk,16);solid(x-.23,x+.23,y-.23,y+.23,0,.7);occ(x-.24,x+.24,y-.24,y+.24,.8)}
// طاولة زرقاء على شكل حدوة
function horse(x,y){const h=.60,R1=.605,R0=.262,L1=.20,n=30,top=(z,e)=>{const A=[],a=R1+e,b=R0-e,yi=.022;const ar=(cx,q,t0)=>{for(let i=0;i<=8;i++){const t=(t0-i*11.25)*PI/180;A.push([cx+q*Math.cos(t),y+L1+e-q+q*Math.sin(t),z])}};ar(x+a-.15,.15,90);for(let i=0;i<=n;i++){const t=-PI*i/n;A.push([x+a*Math.cos(t),y+a*Math.sin(t),z])}ar(x-a+.15,.15,180);ar(x-b-.10,.10,90);for(let i=0;i<=n;i++){const t=-PI+PI*i/n;A.push([x+b*Math.cos(t),y+yi+b*Math.sin(t),z])}ar(x+b+.10,.10,180);return A},T_=top(h,0),B=top(h-.028,0),N=T_.length,f=T.ShapeUtils.triangulateShape(T_.map(p=>new T.Vector2(p[0],p[1])),[]);
 const tr=(A,q,m,up)=>{const[a,b,c]=q.map(i=>A[i]),k=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);(k>0)===up?G.tri(a,b,c,m):G.tri(a,c,b,m)};f.forEach(q=>{tr(T_,q,mt.tbl,true);tr(B,q,mt.tblE,false)});
 const M_=top(h-.014,.005);for(const[P,Q]of[[B,M_],[M_,T_]])for(let i=0;i<N;i++){const j=(i+1)%N;G.quad(P[i],P[j],Q[j],Q[i],mt.tblE);G.quad(Q[i],Q[j],P[j],P[i],mt.tblE)}
 for(const[u,v]of[[-.40,-.36],[.40,-.33],[-.45,.10],[.43,.12]]){G.cyl([x+u,y+v,.05],[x+u,y+v,h-.028],.027,mt.chrome,20);G.cyl([x+u,y+v,0],[x+u,y+v,.05],.030,mt.blk,18)}solid(x-.62,x+.62,y-.62,y+.32,0,.6);occ(x-.6,x+.6,y-.58,y+.3,.5)}
// كرسي مدرسي قشرة بلاستيك
function shellC(x,y,a,m,h=.42){const q=L(x,y,a),K=[[.20,h-.01,.17],[.17,h+.01,.19],[.05,h-.005,.20],[-.10,h,.20],[-.17,h+.05,.19],[-.20,h+.16,.17],[-.225,h+.30,.18],[-.235,h+.38,.15]],i0=G.p.length/3,N=8;for(let k=0;k<K.length-1;k++)for(let j=0;j<N;j++){const V=(A,j,o)=>{const e=-1+2*j/N;return q.p(e*A[2],A[0]+(k>3?.03*e*e:0),A[1]+.02*e*e*(k<4?1:0)-o)};const A=K[k],B=K[k+1],u=[V(A,j,0),V(A,j+1,0),V(B,j+1,0),V(B,j,0)];G.quad(...u,m);const w=u.map(p=>[p[0],p[1],p[2]-.006]).reverse();G.quad(...w,m)}G.smooth2(i0);for(const e of[-1,1])for(const f of[-1,1])G.cyl(q.p(e*.17,f*.17-.01,0),q.p(e*.13,f*.11,h-.01),.010,mt.chrome,8);solid(x-.2,x+.2,y-.2,y+.2,0,.8);occ(x-.2,x+.2,y-.2,y+.2,.45)}
function armch(x,y,a){const q=L(x,y,a),m=M('#8d6a4c',0,.12),d=M('#6d4f37',0,.1);q.b(-.42,.42,-.40,.38,.08,.24,d);q.b(-.29,.29,-.22,.40,.24,.44,m);q.b(-.42,-.29,-.38,.38,.24,.60,m);q.b(.29,.42,-.38,.38,.24,.60,m);q.b(-.42,.42,-.42,-.20,.24,.80,m);for(const e of[-1,1])for(const f of[-1,1])q.b(e*.36-.02,e*.36+.02,f*.32-.02,f*.32+.02,0,.08,mt.blk);solid(x-.42,x+.42,y-.42,y+.42,0,.8);occ(x-.42,x+.42,y-.42,y+.42,.8)}
// واجهة زجاج مصنفر بأبواب: ds = [بداية، نهاية، مقبض يمين؟]
function glassW(ax,f,s,a,b,k,z1,joints,ds,st){FG.push({ax,c:f-s*.03,a,b,z0:.02,z1,k});const P=WP(ax,f-s*.03,s),B=(u0,u1,d0,d1,z0,z1_,m)=>pbox(ax,f-s*.03,s,u0,u1,d0,d1,z0,z1_,m);
 B(a,b,-.02,.02,0,.022,mt.snL);B(a,b,-.028,.028,z1-.01,z1+.05,mt.satD);B(a,b,-.028,.028,z1+.05,HW,mt.white);
 for(const u of joints)B(u-.0022,u+.0022,-.0065,.0065,.02,z1,mt.gEdL);
 for(const[d0,d1,hr]of ds){for(const u of[d0,d1])B(u-.0028,u+.0028,-.0068,.0068,.02,2.13,mt.gEdL);B(d0,d1,-.0068,.0068,2.128,2.133,mt.gEdL);
  const hu=hr?d1-.10:d0+.10,hg=hr?d0:d1,e=hr?1:-1;
  for(const q of[-1,1]){const D=(u0,u1,o,z0,z1_,m)=>B(u0,u1,q*.006,q*(.006+o),z0,z1_,m);D(Math.min(hg,hg+e*.17),Math.max(hg,hg+e*.17),.011,2.075,2.185,mt.snH);D(Math.min(hg,hg+e*.17),Math.max(hg,hg+e*.17),.011,.02,.085,mt.sn);const lk=hr?d1:d0;D(lk-.05,lk+.05,.012,2.08,2.18,mt.gLo);D(Math.min(lk,lk-e*.075),Math.max(lk,lk-e*.075),.013,.93,1.03,mt.satD);G.cyl(P(lk-e*.037,q*.019,.98),P(lk-e*.037,q*.023,.98),.013,mt.chrome,16);
   G.cyl(P(hu,q*.055,.93),P(hu,q*.055,1.33),.0125,mt.chrome,18);for(const z of[.95,1.31])G.cyl(P(hu,q*.006,z),P(hu,q*.055,z),.0095,mt.chrome,12)}}
 ax==='x'?solid(a,b,f-s*.09,f):solid(Math.min(f-s*.09,f),Math.max(f-s*.09,f),a,b);WALLS.push([ax,f-s*.03,a,b])}

// ---------------- الجزء الأول: من الدرج والمصعد إلى الباب الرمادي ----------------
// المكتب الزجاجي غرب
glassW('y',0,1,0,4.41,'cool',2.40,[2.05,2.75,3.45],[[.33,1.33,true]]);
PA.push({id:'flag',ax:'y',c:.012,u:.93,z:1.575,w:.36,h:.735,s:1});for(const e of[[.44,2.055,.755,1.945],[1.33,2.045,1.11,1.945]])G.cyl([.008,e[0],e[1]],[.012,e[2],e[3]],.0012,mt.wTop,5);G.cyl([.014,.735,1.94],[.014,1.125,1.94],.004,mt.wTop,8);
roll('t_ru1',.46,3.93,-123*PI/180,.80,1.98);
// الجدار الجنوبي
face('x',0,1,-.1,10.24,'gran',[O(.64,2.53),O(6.53,7.48,mt.frame,DH).concat([1])]);
dr('x',0,1,.64,2.53,{double:true,glow:'k'});dr('x',0,1,6.53,7.48,{leaf:'darkR',hinge:0,glow:'k'});
plate('pl_phy','x',0,1,.255);paper('x',0,1,.27,1.56);board('x',0,1,4.50,['b3_l','b3_m','b3_r']);plate('pl_5b','x',0,1,6.12);paper('x',0,1,6.13,1.56);
hoseCab('x',0,1,7.72);
face('y',10.24,1,-.47,0,'gran');
face('x',-.39,1,10.08,D0,'gran',[O(10.64,11.62,mt.frame,DH).concat([1]),O(18.35,19.22,mt.frame,DH).concat([1])]);
dr('x',-.39,1,10.64,11.62,{hinge:0,glow:'k'});dr('x',-.39,1,18.35,19.22,{leaf:'darkR',hinge:1,glow:'k'});
const DF=-.39-TH+.04+.022;   // وجه الدرفة من جهة السيب
PA.push({id:'d_space',ax:'x',c:DF+.0016,u:11.13,z:.945,w:.97,h:1.80,s:1});PA.push({id:'d_star',ax:'x',c:DF+.0016,u:18.785-.075,z:1.10,w:.83,h:2.17,s:1});
G.box(10.64,11.62,-.425,-.39,0,.006,mt.sill);G.box(6.53,7.48,-.035,0,0,.006,mt.sill);G.box(.64,2.53,-.035,0,0,.006,mt.sill);
{const f=-.39;pbox('x',f,1,11.85,12.31,.013,.019,1.815,1.905,M('#e3e9e9',0,.7));for(const e of[-1,1]){G.cyl([12.08+e*.2,f,1.86],[12.08+e*.2,f+.026,1.86],.009,mt.chrome,16)}shade('x',f,1,12.08,1.85,.46,.09,.014,.35)}
paper('x',-.39,1,12.06,1.53);board('x',-.39,1,14.23,['b4_l','b4_m','b4_r2'],'ads2');{const x0=13.58,x1=14.38,yb=.03,yt=-.335,h=1.84,sk=.05;PH.push({id:'t_ru2',q:[[x1,yb+.006,.075],[x0,yb+.006,.075],[x0+sk,yt+.006,h],[x1+sk,yt+.006,h]]});for(const o of[0,-.004])G.quad([x0,yb+o,.07],[x1,yb+o,.07],[x1+sk,yt+o,h+.005],[x0+sk,yt+o,h+.005],mt.wTop);G.box(x0-.01,x1+.01,yb-.05,yb+.05,.015,.075,mt.snH);G.cyl([x0+sk,yt,h+.008],[x1+sk,yt,h+.008],.012,mt.snH,12);solid(x0,x1,-.39,.1,0,2);occ(x0,x1,-.39,.12,.55)}
pouf(16.85,-.09,PI/2);plate('pl_4','x',-.39,1,17.98);paper('x',-.39,1,17.98,1.55);
board('x',-.39,1,21.46,['b5_l','b5_m','b5_r']);
// الدرج الثانوي
face('x',4.41,-1,-.1,2.81,'gran',[O(1.085,2.285,mt.frW)]);
dr('x',4.41,-1,1.085,2.285,{site:1,leaf:'bar',fr:mt.frW,win:false,side:1,hinge:1});
callPt(.52,4.41,1.37);sounder(.52,4.41,2.20);plateSw(.74,4.41,1.32);plateSw(.86,4.41,1.32);
exitSign(4.41,-1,1.69,2.44,.40,.15);
// تجويف المصعد
face('y',2.81,1,4.41,6.28,'gran');
const LX=[3.13,4.44],LT=2.11,LD=.155;face('x',6.2,-1,2.73,6.15,'granF',[[LX[0],LX[1],0,LT,mt.black,1],O(5.24,5.95,mt.wTop,2.12)],'none');
FG.push({ax:'x',c:6.2+LD,a:LX[0],b:LX[1],z0:.004,z1:LT,k:'lift'});solid(LX[0]-.1,LX[1]+.1,6.19,6.45);
{const f=6.2,B=(u0,u1,d0,d1,z0,z1,m)=>pbox('x',f,-1,u0,u1,d0,d1,z0,z1,m),mid=(LX[0]+LX[1])/2,ST_=mt.satin,U=LX[0]-.16,V=LX[1]+.16;
 // برواز أسود لامع بحافة مشطوفة
 for(const[a,b]of[[U,LX[0]],[LX[1],V]]){B(a,b,0,.030,0,2.27,mt.blkG);B(a+.004,b-.004,.030,.034,0,2.266,mt.blkG)}B(LX[0],LX[1],0,.030,LT,2.27,mt.blkG);B(LX[0]-.004,LX[1]+.004,.030,.034,LT+.004,2.266,mt.blkG);
 {const P=WP('x',f,-1),F_=(d)=>[P(mid-.085,d,2.262),P(mid+.085,d,2.262),P(mid+.105,d,2.385),P(mid-.105,d,2.385)],A=F_(.075),C=F_(0);facing(A,[0,-1,0],mt.blkG);for(let i=0;i<4;i++){const k=(i+1)%4;facing([A[i],A[k],C[k],C[i]],[[0,0,-1],[1,0,0],[0,0,1],[-1,0,0]][i],mt.blkG)}}
 // بطانة ستيل للفتحة: خدين وسقف وحافة تلف على الوجه
 for(const[u,e]of[[LX[0],1],[LX[1],-1]]){const q=(o,w,d0,d1,m)=>B(Math.min(u+e*o,u+e*(o+w)),Math.max(u+e*o,u+e*(o+w)),d0,d1,0,LT,m);q(0,.012,-LD,.0,ST_);q(.012,.030,-LD,-LD+.05,mt.steel);q(.012,.004,-LD+.05,-LD+.053,mt.satD)}
 B(LX[0],LX[1],-LD,.0,LT-.012,LT,ST_);B(LX[0],LX[1],-LD,-LD+.05,LT-.040,LT-.012,mt.steel);
 // عتبة ألمنيوم بمجاري
 B(LX[0],LX[1],-.075,.034,0,.007,mt.blkG);B(LX[0],LX[1],-LD,-.075,.0,.006,mt.steel);for(let k=0;k<5;k++)B(LX[0]+.012,LX[1]-.012,-.090-k*.014,-.084-k*.014,.006,.0066,k%2?mt.satD:mt.blk);
 // فاصل الدرفتين
 B(mid-.0018,mid+.0018,-LD+.0005,-LD+.002,.006,LT-.04,mt.blk);for(const e of[-1,1])B(mid+e*.004-.0014,mid+e*.004+.0014,-LD+.0005,-LD+.0014,.006,LT-.04,mt.chrome);
 // لوحة الطلب
 const cu=4.745,cw=.080,z0=1.04,z1=1.363,zs=z1-.323*735/1130;B(cu-cw/2,cu+cw/2,0,.036,zs,z1,mt.wTop);B(cu-cw/2,cu+cw/2,0,.035,z0,zs,mt.satin);PH.push({id:'cop',q:[[cu-cw/2+.0008,f-.0368,z0],[cu+cw/2-.0008,f-.0368,z0],[cu+cw/2-.0008,f-.0368,z1],[cu-cw/2+.0008,f-.0368,z1]].map((e,i,a)=>a[i])});shade('x',f,-1,cu,(z0+z1)/2-.004,cw,.295,.014,.5);
 for(const y of[842,1002]){const z=z1-.323*y/1130;for(const[h,d]of[[.0180,.0395],[.0148,.0425]])for(const[u0,u1,v0,v1]of[[-h,h,h-.0028,h],[-h,h,-h,-h+.0028],[-h,-h+.0028,-h,h],[h-.0028,h,-h,h]])B(cu+u0,cu+u1,.0355,d,z+v0,z+v1,h>.016?mt.chrome:mt.steel)}latW('x',f,-1,cu,z1-.323*76/1130,[[.0080,.0365],[.0080,.0395],[.0066,.0408],[.0048,.0408],[.0042,.0390]],[mt.chrome,mt.steel,mt.chrome,mt.satD],28);
 // اللوحة الوردية
 B(4.64,4.93,0,.004,2.11,2.312,M('#e2a0b0',0,.2));PH.push({id:'lpink',ax:'x',c:f-.0046,u:4.785,z:2.211,w:.29,h:.202,s:-1});shade('x',f,-1,4.785,2.21,.29,.2,.01,.35)}
dr('x',6.2,-1,5.24,5.95,{leaf:'whD',fr:mt.frW,hinge:1,h:2.12,win:false});
{const B=(u0,u1,d0,d1,z0,z1,m)=>pbox('x',6.2,-1,u0,u1,d0,d1,z0,z1,m);B(5.60,5.86,-.097,-.045,2.035,2.095,mt.satin);B(5.605,5.855,-.045,-.042,2.04,2.09,mt.steel);B(5.46,5.74,-.075,-.066,2.098,2.106,mt.steel);B(5.42,5.48,-.09,-.05,2.095,2.12,mt.satin)}
// حساس صغير على الجدار اليمين
pbox('y',6.07,-1,5.58,5.65,0,.045,2.17,2.24,mt.wTop);pbox('y',6.07,-1,5.592,5.638,.045,.052,2.18,2.215,mt.blk);
face('y',6.07,-1,2.68,6.28,'gran');pouf(5.80,4.70,PI);pouf(5.80,3.34,PI);
// الجدار الشمالي الطويل
face('x',2.68,-1,6.07,11.35,'gran');ext(11.14,2.59,'x',-1);
face('y',11.35,1,2.68,2.98,'gran');face('x',2.98,1,9.9,11.27,'plain');
// غرفة الجلوس
face('y',10.0,1,2.98,6.08,'gran',[O(3.06,3.98,mt.greyL)],'plain');dr('y',10.0,1,3.06,3.98,{leaf:'greyW',fr:mt.greyL,hinge:0,glow:'k'});
sw('y',10.0,1,4.32,1.36);
// التجويف الشمالي
face('x',4.71,-1,9.92,18.54,'gran',[O(13.12,14.07),O(14.60,15.53,mt.woodF)],'none');
dr('x',4.71,-1,13.12,14.07,{hinge:0,glow:'k'});
dr('x',4.71,-1,14.60,15.53,{leaf:'wood',fr:mt.woodF,hinge:0,glow:'k'});
pbox('x',4.71,-1,12.757,12.943,0,.010,1.364,1.616,mt.acE);PH.push({id:'s1',ax:'x',c:4.71-.0106,u:12.85,z:1.49,w:.184,h:.25,s:-1});shade('x',4.71,-1,12.85,1.484,.186,.25,.014,.42);for(const e of[-1,1])for(const g of[-1,1])latW('x',4.71,-1,12.85+e*.083,1.49+g*.116,[[.004,.010],[.004,.0125],[0,.0135]],mt.chrome,12);plate('pl_se','x',4.71,-1,15.95,1.80);
PA.push({id:'bus',ax:'x',c:4.71-.045,u:17.15,z:.375,w:1.22,h:.672,s:-1});occ(16.6,17.7,4.55,4.71,.5);
// السيب الجانبي
face('y',18.54,1,4.71,8.38,'gran');face('x',8.3,-1,18.46,22.08,'gran',[O(19.32,21.19,mt.frW,2.13)]);dr('x',8.3,-1,19.32,21.19,{site:1,L:{ast:1},leaf:'court',fr:mt.frW,double:true,h:2.13,win:false,R:{nh:true}});
face('y',22.0,-1,2.68,8.38,'gran');face('x',2.68,-1,22.0,D0,'gran');
roll('t_ru3',21.58,7.88,135*PI/180,.80,1.90);pedBin(22.42,2.45,1);
// الباب الرمادي بين الجزئين
const GD=[.27,2.07];wall('y',D0,-.47,2.86,'gran','gran',[O(GD[0],GD[1],mt.frW,DH)],HW);door('y',D0,GD[0],GD[1],{leaf:'greyW',fr:mt.frW,double:true,side:-1,auto:true,ang:2.3,L:{col:mt.crt2,zn:[D0-2.7,D0+2.3,-.4,2.8]},R:{col:mt.crt2,zn:[D0-2.7,D0+2.3,-.4,2.8]}});
G.box(29.60,29.74,3.42,4.35,0,.005,mt.sill);G.box(D0-.09,D0+.09,GD[0],GD[1],.0,.004,mt.black);G.box(D0-.17,D0-.08,1.10,1.24,2.36,2.42,mt.wTop);
{const f=D0-TH/2;pbox('y',f,-1,2.30,2.36,0,.012,.7,.8,mt.wTop)}

// ---------------- الجزء الثاني: من الباب الرمادي شرقاً ----------------
const XE=52.94,YN=4.79,YS=4.155,XK=46.26,SF=-.39;
face('x',SF,1,D0,34.42,'gran',[O(26.86,27.69,mt.bge),O(32.91,33.89,mt.woodF)]);
dr('x',SF,1,26.86,27.69,{leaf:'dark',fr:mt.bge,hinge:0,glow:'k'});plate('pl_blank','x',SF,1,28.20,1.88);pfW('blank','x',SF,1,28.20,1.58);jointW('x',SF,1,28.84);
board('x',SF,1,30.66,['b1_l','b1_m','b1_r2']);plate('pl_4b','x',SF,1,32.50,1.86);pfW('blank2','x',SF,1,32.50,1.55);
const WA=0;dr('x',SF,1,32.91,33.89,{leaf:'wood',fr:mt.woodF,hinge:1,glow:'k'});for(const[u,z,r]of[[32.87,2.20,.17],[33.15,2.31,.17],[33.62,2.31,.17],[33.93,2.02,.21],[32.86,1.62,.13]])PA.push({id:'heart',ax:'x',c:SF+.049,u,z,w:r*1.07,h:r,s:1});
{const cs=Math.cos(WA),sn=Math.sin(WA);for(const[u,z]of[[33.74,1.82],[33.80,1.55],[33.72,1.24],[33.60,1.05],[33.05,1.70]]){const t=33.89-u,x=33.89-t*cs-.026*sn,y=DF+.0016;PA.push({id:'star',ax:'x',c:y,u:x,z,w:.062,h:.062,s:1,rot:WA})}
 const yf=M('#e8dfae',0,.3);ST.yl=h=>[[0,.10,mt.bgeD,.008],[.10,1.25,M('#e9dfa4',0,.12),0],[1.25,h,M('#efe3b4',0,.05),0]];quadF(FL,32.91,33.89,SF-TH,SF,0,yf);solid(32.91,33.89,SF-.14,SF-.06);room('sp','التربية الخاصة، الصف الرابع',31.9,35.2,-3.9,SF-TH,{ceil:mt.ceil,h:HC,lights:[[33.5,-1.6]],floor:yf});wall('y',31.82,-3.9,-.55,'none','yl');wall('y',35.28,-3.9,-.55,'yl','none');wall('x',-3.98,31.8,35.3,'none','yl');wall('x',SF-TH-.005,31.9,32.88,'yl','none');wall('x',SF-TH-.005,33.92,35.2,'yl','none')}
// المكاتب الزجاجية
{const f=SF-.03,P=WP('x',f,1),B=(u0,u1,d0,d1,z0,z1,m)=>pbox('x',f,1,u0,u1,d0,d1,z0,z1,m),z1=2.375,GR=mt.gfr;
 for(const[a,b,lk,hg]of[[34.44,36.88,35.665,36.61],[37.0,39.38,38.23,39.12],[39.5,41.80,40.62,41.55]]){FG.push({ax:'x',c:f,a,b,z0:.02,z1,k:'warm'});
  B(a,b,-.028,.028,z1,z1+.075,GR);B(a,b,-.030,.030,z1+.075,HW,mt.snH);for(const[u,e]of[[a,1],[b,-1]])B(Math.min(u,u+e*.045),Math.max(u,u+e*.045),-.028,.028,0,z1,GR);
  B(a,lk,-.02,.022,0,.032,GR);B(hg,b,-.02,.022,0,.032,GR);B(lk,hg,-.03,.05,0,.005,mt.sill);B(lk,hg,-.0068,.0068,2.085,2.089,mt.gEdL);for(const u of[lk,hg])B(u-.0024,u+.0024,-.0068,.0068,.032,z1,mt.gEdL);
  for(const q of[-1,1]){const D=(u0,u1,o,z0,z1_,m)=>B(u0,u1,Math.min(q*.006,q*(.006+o)),Math.max(q*.006,q*(.006+o)),z0,z1_,m);
   D(hg-.10,hg+.12,.013,2.035,2.082,mt.pch);D(hg-.10,hg+.12,.011,2.092,2.135,mt.pch);D(hg-.09,hg+.09,.013,.034,.075,mt.pch);D(lk-.02,lk+.19,.012,2.092,2.140,mt.pch);D(lk-.02,lk+.02,.012,2.045,2.092,mt.pch);D(hg+.075,hg+.115,.012,1.0,1.145,mt.blk);
   latW('x',f,q,lk,1.20,[[.066,.006],[.066,.030],[.060,.046],[.040,.056],[0,.058]],mt.lkK,30);D(lk-.012,lk+.062,.024,1.0,1.155,mt.lkK);D(lk+.012,lk+.040,.026,1.03,1.05,mt.steel);
   const u=lk+.215,e=.055,C=mt.pch;G.cyl(P(u,q*e,.955),P(u,q*e,1.185),.0125,C,18);for(const[z,g]of[[.955,-1],[1.185,1]]){let o=P(u,q*e,z);for(let i=1;i<=6;i++){const t=i/6*PI/2,n=P(u-.045*(1-Math.cos(t)),q*e,z+g*.045*Math.sin(t));G.cyl(o,n,.0125,C,16);o=n}const n=P(u-.10,q*e,z+g*.045);G.cyl(o,n,.0125,C,16);G.cyl(n,P(u-.10,q*.006,z+g*.045),.0125,C,16);G.cyl(P(u-.10,q*.006,z+g*.045),P(u-.10,q*.011,z+g*.045),.020,C,18)}}
  nplate('pl_blank','x',f+.006,1,lk-.235,1.885,.31)}
 for(const[a,b]of[[36.88,37.0],[39.38,39.50]]){B(a,b,-.05,.034,0,HC,mt.pw)}for(const[a,b]of[[34.41,34.44],[41.80,41.83]])B(a,b,-.07,.03,0,HW,mt.snL);solid(34.4,41.85,SF-.09,SF);WALLS.push(['x',SF-.03,34.4,41.85])}
face('x',SF,1,41.83,XE,'gran',[O(43.49,44.47,mt.woodF),O(48.63,49.45,mt.greyF)]);
plate('pl_blank','x',SF,1,43.0,1.86);pfW('blank','x',SF,1,43.0,1.55);dr('x',SF,1,43.49,44.47,{leaf:'wood',fr:mt.woodF,hinge:0,glow:'k'});
board('x',SF,1,46.33,['b2_l','b2_m','b2_r']);jointW('x',SF,1,47.68);plate('pl_blank','x',SF,1,48.12,1.86);
dr('x',SF,1,48.63,49.45,{leaf:'greyW',fr:mt.greyF,hinge:0,glow:'k'});ext(51.4,SF+.09,'x',1);
// الشمال
face('x',2.774,-1,D0,29.74,'gran');paper('x',2.774,-1,28.18,1.86);face('y',29.74,1,2.774,4.87,'gran',[O(3.42,4.35,mt.bge)]);dr('y',29.74,1,3.42,4.35,{leaf:'cream',fr:mt.bge,hinge:1,glow:'k'});
for(const u of[3.14,3.03])sw('y',29.74,1,u,1.30);
const W0=37.66,W1=39.53;face('x',YN,-1,29.74,XK,'gran',[O(W0,W1,mt.bge,2.08)]);casing('x',YN,-1,W0,W1,2.08,mt.bge,1.6);casing('x',YN+TH,1,W0,W1,2.08,mt.bge,1.2);
jointW('x',YN,-1,30.45);pouf(30.90,4.50,-PI/2,1.42);horse(32.295,4.555);
PA.push({id:'arab',ax:'x',c:YN-.05,u:32.28,z:1.95,w:2.74,h:1.04,s:-1});{const p=(id,x,y,z,w,h,r)=>PA.push({id,ax:'x',c:y,u:x,z:z+h/2,w,h,s:-1,rot:r});p('gsign2',32.69,4.73,.60,.50,.455,.10);G.box(32.60,32.80,4.75,4.80,.60,.80,mt.redB);PA.push({id:'gl2',ax:'y',c:31.695,u:4.55,z:.60+.158,w:.40,h:.318,s:-1});{const P=[],x0=31.70,x1=31.80,hw=.165,hh=.082,z0=.685,rr=.075;for(const[a,b,t0]of[[hw-rr,hh-rr,0],[-hw+rr,hh-rr,90],[-hw+rr,-hh+rr,180],[hw-rr,-hh+rr,270]])for(let k=0;k<=6;k++){const t=(t0+15*k)*PI/180;P.push([4.55+a+rr*Math.cos(t),z0+b+rr*Math.sin(t)])}const R=x=>P.map(p=>[x,p[0],p[1]]),q=(a,b,m)=>{const A=R(a),B=R(b),n=P.length;for(let i=0;i<n;i++){const j=(i+1)%n;G.quad(A[i],A[j],B[j],B[i],m);G.quad(B[i],B[j],A[j],A[i],m)}};q(x0,x0+.045,mt.wTop);q(x0+.045,x0+.055,mt.sill);q(x0+.055,x1,mt.wTop);const A=R(x1),B=R(x0+.002);for(let i=1;i<P.length-1;i++){G.tri(A[0],A[i],A[i+1],mt.redB);G.tri(A[0],A[i+1],A[i],mt.redB);G.tri(B[0],B[i],B[i+1],mt.wTop);G.tri(B[0],B[i+1],B[i],mt.wTop)}for(const[y,z]of[[4.44,.80],[4.48,.865],[4.52,.835],[4.56,.88],[4.60,.84],[4.64,.87],[4.66,.80]]){G.cyl([x0+.03,y,z0+.05],[x0+.03,y,z],.0025,mt.wTop,5);G.cyl([x0+.028,y,z],[x0+.032,y,z],.024,mt.wTop,14)}}
 PH.push({id:'paper',q:[[32.167,3.976,.6015],[32.396,3.969,.6015],[32.387,4.262,.6015],[32.172,4.276,.6015]]});
 // حروف فوم معلقة ومرمية
 const F=[M('#e8722b',0,.1),M('#6cc04a',0,.1),M('#3f86d8',0,.1),M('#f0c93a',0,.1),M('#e0457f',0,.1)],fq=(q,m,d)=>{const i=F.indexOf(m);if(i<4)for(const e of[-1,1])PA.push({id:'fm'+i,z:1,q:[[-.043*e,-.043],[.043*e,-.043],[.043*e,.043],[-.043*e,.043]].map(([u,v])=>d?q.p(u,v,d):q.p(u,-.0075*e,v+q.z0))});return i},fo=(x,y,z,a,m,t)=>{const q=L(x,y,a);q.z0=z;const i=fq(q,m,0),h=.034;q.b(-h,h,-.006,.006,z-h,z+h,m);if(i<4)return;for(const e of[-1,1])q.b(e*.038-.010,e*.038+.010,-.006,.006,z-.012+.02*e,z+.012+.02*e,m);q.b(-.012,.012,-.0072,.0072,z-.018,z+.018,F[t])};
 let k=0;for(const x of[31.70,31.80,31.93,32.08,32.24,32.42,32.58,32.70,32.80]){const y=4.555-Math.sqrt(Math.max(.02,.63**2-(x-32.295)**2)),d=.10+.16*Math.sin((x-31.65)*2.6)+.05*(k%3);G.cyl([x,y,.585],[x,y,.585-d],.0011,mt.wTop,4);fo(x,y,.545-d,.4*Math.sin(k*2.1),F[k%5],(k+2)%5);k++}
 const lay=(x,y,a,m)=>{const q=L(x,y,a);q.b(-.038,.038,-.038,.038,.0015,.010,m)};{const q=L(32.08,4.06,.25);q.b(-.034,.034,-.034,.034,.0015,.010,F[2]);q.z0=0;fq(q,F[2],.0112)}
 const tp=(x,y,m)=>{const q=L(x,y,.5);q.b(-.036,.036,-.036,.036,.6005,.609,m)};tp(31.84,4.30,F[4]);tp(31.91,4.31,F[0]);G.cyl([32.70,4.56,.60],[32.70,4.56,.645],.026,M('#3a2016',0,.3),18,.027);G.cyl([32.70,4.56,.645],[32.70,4.56,.69],.030,mt.gCup,18,.032);G.cyl([32.61,4.54,.60],[32.61,4.54,.64],.026,M('#3a2016',0,.3),18,.027);G.cyl([32.61,4.54,.64],[32.61,4.54,.69],.029,mt.gCup,18,.031)}
hoseCab('x',YN,-1,34.155);sw('x',YN,-1,35.70,.50,1);bench(35.92,YN-.04,1.72);pedBin(40.62,YN-.25,1);bench(43.42,YN-.04,1.85);for(const u of[37.2,37.5])G.cyl([u,YN,1.86],[u,YN-.012,1.86],.005,mt.steel,8);
face('y',XK,-1,YS-.0,YN+.08,'gran');jointW('x',YN,-1,XK-.06);
face('x',YS,-1,XK,49.40,'gran',[O(46.58,47.70,mt.flat)]);dr('x',YS,-1,46.58,47.70,{site:1,leaf:'bar',fr:mt.flat,hinge:1,win:false,side:1});exitSign(YS,-1,47.22,2.335,.38,.16);
callPt(48.60,YS,1.27);sounder(48.60,YS,2.25);plateSw(48.20,YS,1.27);plateSw(48.32,YS,1.27);solid(46.58,47.70,4.30,4.36);G.box(47.70,49.2,YS+TH-.01,4.62,0,3,mt.whD);
{const Y0=YS+TH,X0=46.3,X1=49.2,XM=47.95,YB=5.42,Y9=8.6,W=M('#77767e',0,.05),D=M('#4b4d52',1,.15),K=M('#121315',0,.3),SS=M('#85878c',2,.2),z=y=>Math.max(0,(y-YB)*.5333);ST.sw=h=>[[0,.13,K,.022],[.13,1.03,D,.008],[1.03,1.19,K,.026],[1.19,h,W,0]];
 quadF(FL,X0,X1,Y0-.17,YB,0,mt.floorD);G.quad([X0,YB+.02,.002],[XM,YB+.02,.002],[XM,Y9,.002],[X0,Y9,.002],M('#1d1e21',0,.05));
 for(let i=0;i<10;i++){const a=YB+i*.30;G.box(XM,X1,a,Y9,i*.16,(i+1)*.16,SS);G.box(XM,X1,a-.02,a+.02,(i+1)*.16-.014,(i+1)*.16+.001,mt.gLo)}
 {const q=(y0,y1,a0,a1,b0,b1,d,m)=>{const x=X1-d,Q=[[x,y0,a0],[x,y1,a1],[x,y1,b1],[x,y0,b0]];G.quad(...Q,m);G.quad(...Q.reverse(),m)},e=z(Y9);q(Y0,Y9,0,0,4.2,4.2,.01,W);q(YB,Y9,.18,e+.18,1.05,e+1.05,.02,D);q(YB,Y9,1.05,e+1.05,1.21,e+1.21,.036,K);q(YB,Y9,0,e,.18,e+.18,.032,K);q(4.6,YB,.13,.13,1.05,1.05,.02,D);q(4.6,YB,1.05,1.05,1.21,1.21,.036,K);q(4.6,YB,0,0,.13,.13,.032,K)}
 wall('y',X0+.07,Y0+.02,Y9,'none','sw',[],4.2);wall('x',Y9+.08,X0-.1,X1,'sw','none',[],4.2);G.quad([X0,Y9,4.2],[X1,Y9,4.2],[X1,Y0,4.2],[X0,Y0,4.2],W);G.box(X0,X1,Y0,Y0+.02,DH+.02,4.2,W);G.box(XM-.02,XM,YB,Y9,0,.02,W);
 for(let y=YB+.3,i=1;y<Y9;y+=.3,i++)G.box(XM-.03,XM-.005,y-.3,y,0,i*.16,W);
 const S9=mt.steel;for(const x of[46.45,46.95,47.45,XM-.04])G.cyl([x,YB+.02,0],[x,YB+.02,.95],.020,S9,12);for(const h of[.25,.42,.59,.76])G.cyl([X0,YB+.02,h],[XM-.04,YB+.02,h],.010,S9,8);G.cyl([X0,YB+.02,.96],[XM-.04,YB+.02,.96],.024,S9,14);
 for(const h of[.30,.47,.64,.94])G.cyl([XM-.04,YB+.02,h],[XM-.04,Y9,z(Y9)+h],h>.9?.024:.010,S9,10);for(let y=YB+.62;y<Y9;y+=.62)G.cyl([XM-.04,y,z(y)],[XM-.04,y,z(y)+.94],.016,S9,10);
 ROOMS.push({id:'st2',name:'الدرج الشرقي',x0:X0,x1:X1,y0:YS+.1,y1:Y9,h:4,L:[],e:.5,main:true})}
face('y',49.40,1,YS-.0,10.68,'gran');face('x',10.6,-1,49.40,XE,'gran',[O(50.25,52.05,mt.greyF)]);dr('x',10.6,-1,50.25,52.05,{leaf:'greyS2',fr:mt.greyF,double:true,win:false,R:{nh:true}});
face('y',XE,-1,SF-.08,10.68,'gran',[O(-.06,1.74,mt.greyF)]);dr('y',XE,-1,-.06,1.74,{leaf:'greyW',fr:mt.greyF,double:true,glow:'k'});G.box(XE,XE+TH,-.06,1.74,0,.004,mt.black);G.box(XE-.05,XE-.004,.30,.58,2.08,2.13,mt.wTop);solid(XE+.02,XE+.12,-.1,1.8);
const farC=()=>{const f=XE+TH,X9=78;wall('y',XE+TH/2+.01,1.8,3.62,'none','gran',[],HW);face('x',SF,1,f-.02,X9,'gran',[O(59.3,60.25,mt.woodF),O(66.5,67.4,mt.frame)]);dr('x',SF,1,59.3,60.25,{leaf:'wood',fr:mt.woodF,hinge:0,glow:'k'});dr('x',SF,1,66.5,67.4,{hinge:0,glow:'k'});board('x',SF,1,56.6,['b4_l','b4_m','b4_r2']);board('x',SF,1,63.2,['b3_l','b3_m','b3_r']);face('x',3.6,-1,f-.02,X9,'gran');face('y',X9,-1,SF-.08,3.7,'gran');
 const F1=[];for(let i=0;i<10;i++){const x=SX(54.9+i*2.42);F1.push([x,.98],[x,3.0])}rm('far','ما بعد الباب الرمادي',f,X9,SF,3.6,F1);ceilAll([[f,X9,SF,3.6]],[[f+.4,X9-.4,.2,3.3]]);for(let i=0;i<5;i++)diff(SX(56.1+i*4.84),.98);tri(54.9,2.0,1,mt.tri1);tri(58.1,1.1,-1,mt.tri2);tri(61.4,2.4,1,mt.tri3);tri(54.4,.2,-1,mt.tri3)};


// ---------------- سيب الحمامات وخزائن الطلاب ----------------
const CA=36.96,CB=39.92,CY0=YN+TH,CY1=11.35;
quadF(FL,W0,W1,YN,CY0,0,mt.tileW);
ST.or=h=>[[0,.94,mt.tileB,0],[.94,1.155,mt.orB,.002],[1.155,h,mt.blu,0]];ST.sk=h=>[[0,.09,mt.skC,.003],[.09,h,mt.blu,0]];
wall('x',CY0+.01,CA,W0,'none','or',[],HW);wall('x',CY0+.01,W1,CB,'none','or',[],HW);wall('x',CY0+.01,W0,W1,'none','sk',[[W0,W1,0,2.08,mt.bge,1,0]],HW);
face('y',CB,-1,CY0,13.3,'or');                       // شرق
face('y',CA,1,5.15,7.35,'or');face('y',CA,1,CY0,5.15,'or');face('y',CA,1,7.35,10.75,'sk');face('y',37.10,1,10.75,13.3,'or');face('x',10.75,-1,CA-.05,37.10,'or');
// فتحة الحمامات: ممر قصير مسكر
sw('x',CY0+.09,1,37.30,1.32);sw('x',CY0+.09,1,37.42,1.32);PH.push({id:'s1',ax:'x',c:CY0+.093,u:37.24,z:1.62,w:.12,h:.16,s:1});
board2('y',CB,-1,7.76,['w_e1','w_e2','w_e3']);board2('y',CA,1,8.68,['w_w1','w_w2','w_w3']);
function board2(ax,f,s,u,ids){board(ax,f,s,u,ids)}
// الفتحة الثانية والقوس
const A0=37.67,A1=39.22,CY2=13.3,CY3=19.4;


const B0_=37.50,B1_=39.40;wall('x',CY2+.08,CA-.1,CB+.1,'sk','sk',[[B0_,B1_,0,2.18,mt.blu,0]],HW);
face('y',CA-.02,1,CY2+.16,CY3,'sk',[O(14.35,15.25,mt.bge)]);face('y',CB+.02,-1,CY2+.16,CY3,'sk',[O(13.75,14.62,mt.woodF)]);
dr('y',CA-.02,1,14.35,15.25,{leaf:'cream',fr:mt.bge,hinge:0,win:false});dr('y',CB+.02,-1,13.75,14.62,{leaf:'wood',fr:mt.woodF,hinge:0,win:false});
face('x',CY3,-1,CA-.1,CB+.1,'sk',[O(37.55,39.35,mt.frW,2.15)]);dr('x',CY3,-1,37.55,39.35,{site:1,L:{ast:1},leaf:'whD',fr:mt.frW,double:true,h:2.15,win:false});
sw('x',CY2+.16,1,39.67,1.32);sw('y',CA-.02,1,17.2,.45,1);plate('pl_blank','y',CB+.02,-1,14.95,1.86);
// الخزائن: كل وحدة 3 في 4 بأبواب بيضاء وهيكل غامق
function lockers(f,y0,n){const w=.38,h=.44,d=.45;for(let k=0;k<n;k++){const a=y0+k*(3*w+.05);G.box(f-d,f,a,a+3*w,0,1.86,mt.lokK);for(let i=0;i<3;i++)for(let j=0;j<4;j++){const u=a+i*w+.018,z=.075+j*h,op=(k*7+i*5+j*3)%11===0;G.box(f-d-.018,f-d,u,u+w-.036,z,z+h-.026,mt.lok);const c=u+w-.036;G.box(f-d-.0205,f-d-.018,u+.045,u+.085,z+.15,z+.30,mt.snL);G.box(f-d-.0212,f-d-.0205,u+.052,u+.078,z+.17,z+.28,mt.wTop);G.cyl([f-d-.018,u+.065,z+.105],[f-d-.025,u+.065,z+.105],.012,mt.chrome,14);for(let q=0;q<3;q++)G.box(f-d-.0205,f-d-.018,c-.12,c-.04,z+.30+q*.022,z+.306+q*.022,mt.grB2)}}
 solid(f-d-.03,f,y0,y0+n*(3*w+.05),0,1.9);occ(f-d,f,y0,y0+n*(3*w+.05),.7)}
lockers(CB+.02,14.95+.35,2);

// ---------------- الأرضيات والسقف والإضاءة ----------------
const N0={ceil:null,h:HC,floor:mt.floorG};
const A1_=[.36,2.8,5.2,7.62,10.04,13.07,15.49,17.91,20.33,23.35].map(SX).map(x=>[x,1.03]),A2_=[2.75,5.1,13.07,15.49,17.91,20.33].map(SX).map(x=>[x,3.45]),AS=[[SX(20.4),5.87]],AL=[...A1_,...A2_,...AS];
const near=(x0,x1,y0,y1,L_)=>L_.filter(l=>l[0]>x0-3.2&&l[0]<x1+3.2&&l[1]>y0-3.2&&l[1]<y1+3.2);
const rm=(id,nm,x0,x1,y0,y1,L_)=>{room(id,nm,x0,x1,y0,y1,{...N0,lights:near(x0,x1,y0,y1,L_)})};
rm('h1','سيب التربية الخاصة',0,6.07,0,4.41,AL);rm('lft','المصعد',2.81,6.07,4.41,6.2,AL);quadF(FL,.98,2.39,4.41,4.57,0,mt.floorG);
rm('h2','سيب التربية الخاصة',6.07,D0,0,2.68,AL);rm('h2s','سيب التربية الخاصة',10.24,D0,-.39,0,AL);rm('nv','سيب التربية الخاصة',11.35,22.0,2.68,4.71,AL);rm('nv2','سيب التربية الخاصة',10.0,11.35,2.98,4.71,AL);rm('sd','السيب الجانبي',18.54,22.0,4.71,8.3,AL);
{const gx=(k)=>5.2-.3025+.605*k,gy=k=>1.03-.3025+.605*k;ceilAll([[0,6.07,0,4.41],[2.81,6.07,4.41,6.2],[6.07,D0,0,2.68],[10.24,D0,-.39,0],[11.35,22,2.68,4.71],[10,11.35,2.98,4.71],[18.54,22,4.71,8.3]],[[.25,gx(1),.65,4.05],[gx(1),11.55,.65,gy(2)],[11.55,21.65,.2,4.36],[21.65,24.9,.2,gy(2)],[3.2,5.7,4.05,5.85],[18.95,21.65,4.36,7.95]])}
for(const x of[3.38,5.8,9.43,13.67,16.7])diff(SX(x),1.03);for(const x of[3.38,11.86,13.67,16.7])diff(SX(x),3.45);diff(SX(20.33),4.66);diff(SX(20.33),7.08);
spk(4.6,1.6);spk(13.5,1.75);for(const[x,y]of[[4,1],[9.05,.95],[11.9,.4],[15.9,.4]])spr(x,y);
for(const[x,y]of[[6.9,1.6],[13.6,3.9],[17.9,1.6],[21.2,1.7],[20.0,6.4],[24.4,1.6],[4.4,5.0]])spr(x,y);{const cam=(x,y,h=HS)=>{G.cyl([x,y,h-.030],[x,y,h],.055,mt.wTop,24,.060);G.cyl([x,y,h-.052],[x,y,h-.030],.030,mt.blkG,20,.046)};cam(17.35,-.17);cam(2.95,2.3);cam(18.9,4.95)}{const pir=(ax,f,s,u)=>{pbox(ax,f,s,u-.035,u+.035,0,.040,2.30,2.385,mt.wTop);pbox(ax,f,s,u-.026,u+.026,.040,.046,2.335,2.378,mt.blk)};pir('x',4.71,-1,18.25);pir('y',0,1,2.35);pir('x',2.68,-1,25.6)}for(const[x,y]of[[8.2,1.33],[19.1,1.6]]){G.cyl([x,y,HC-.030],[x,y,HC],.044,mt.wTop,24,.050);G.cyl([x,y,HC-.042],[x,y,HC-.030],.026,mt.wTop,20,.034)}spk(18.2,2.25);
// الجزء الثاني
const B1=[27.57,30.6,33.03,35.46,38.49,40.92,43.35,45.77,48.2,51.24].map(SX),BL=[...B1.map(x=>[x,.98]),...B1.slice(1).map(x=>[x,3.40]),[SX(51.24),5.82],[SX(51.24),8.24]];
rm('p0','السيب الشرقي',D0,29.74,SF,2.774,BL);rm('p1','السيب الشرقي',29.74,XK,SF,YN,BL);rm('p2','السيب الشرقي',XK,XE,SF,YS,BL);rm('p3','السيب الشرقي',49.40,XE,YS,10.6,BL);
ceilAll([[D0,29.74,SF,2.774],[29.74,XK,SF,YN],[XK,XE,SF,YS],[49.4,XE,YS,10.6]],[[27.25,30.4,.2,1.95],[30.4,46,.2,4.15],[34.5,41.95,SF,.2],[46,52.5,-.05,3.62],[49.8,52.5,3.62,10.2]]);
for(const x of[30.0,32.42,34.85,36.67,41.53,43.96,46.99,50.02])diff(SX(x),.98);for(const x of[32.42,34.85,36.67,41.53,43.96,46.99,50.02])diff(SX(x),3.40);diff(SX(51.24),7.03);
spk(45.06,1.445);spk(32.05,1.60);G.cyl([45.03,3.75,HC-.05],[45.03,3.75,HC],.055,mt.wTop,24,.062);G.cyl([45.03,3.75,HC-.085],[45.03,3.75,HC-.05],.035,mt.blk,24,.05);for(const[x,y]of[[31.27,3.7],[45.26,.26],[35.9,3.97],[35.83,.56],[40.6,3.97],[40.5,.56]])spr(x,y);G.cyl([32.93,1.64,HC-.045],[32.93,1.64,HC],.05,mt.wTop,24,.055);G.cyl([39.5,1.4,HC-.03],[39.5,1.4,HC],.05,mt.grB4,20);spr(31.7,.5);spr(28.4,1.2);hexit(47.9,1.45);
const LC=[[38.36,6.01],[38.36,8.43]],LB=[[38.36,14.8],[38.36,17.6]];
room('wc','سيب دورات المياه',CA,CB,CY0,CY1,{floor:mt.tileW,ceil:mt.ceil,h:HC,lights:LC});diff(38.36,7.22);
room('mid','سيب الخزائن',CA,CB,CY1,CY2+.16,{floor:mt.tileW,ceil:mt.ceil,h:HC,lights:[[38.36,12.3]]});
room('lok','سيب الخزائن',CA-.02,CB+.02,CY2+.16,CY3,{floor:mt.tileW,ceil:mt.ceil,h:HC,lights:LB});diff(38.36,16.2);
farC();
// مثلثات الجزء الأول
[[.83,1.42,1,TT],[3.21,.83,-1,TT],[3.27,4.10,1,TT],[4.41,4.69,-1,TG],[5.55,3.48,-1,TK],[3.82,2.62,1,TG],[4.35,1.42,1,TK],[6.14,.52,-1,TG],[7.95,1.11,1,TG],[9.77,.83,-1,TK],[7.31,2.0,-1,TT],[11.01,1.42,1,TT]].forEach(q=>tri(...q));
const _3=0;tri(19.35,7.62,1,TK);const W3=(x,y)=>[(x+5.12)*1.1013+10.2,(y+.78)*1.1013];
[[-3.3,2.12,-1,TK],[-2.2,2.62,1,TT],[-.05,2.1,-1,TT],[1.05,2.62,1,TK],[-1.12,2.92,-1,TG],[.5,3.4,1,TG],[3.2,2.92,-1,TT],[3.75,1.28,1,TG],[1.42,.8,-1,TT],[-2.25,0,-1,TT],[1.42,.26,1,TG],[-2.25,-.3,1,TK],[.35,-.83,-1,TG],[3.26,-.25,-1,TT],[4.6,.2,-1,TT],[5.6,1.05,1,TG],[6.1,-.15,1,TK],[7.2,.9,-1,TG],[7.9,.15,1,TK],[3.2,5.0,1,TG]].forEach(([x,y,k,m])=>tri(...W3(x,y),k,m));
// مثلثات الجزء الثاني (جنوب، شرق)
[[.67,2.6,-1,TK],[1.33,1.75,1,TT],[2.65,1.75,1,TK],[3.52,-.03,-1,TG],[.65,.35,1,TT],[2.37,-1.35,1,TT],[1.0,-1.35,-1,TT],[1.72,-2.27,1,TG],[1.0,-3.66,1,TK],[2.15,-3.66,-1,TG],[2.6,-3.66,1,TT],[.5,-3.2,-1,TT],[2.62,-5.08,1,TT],[3.55,-6.5,-1,TK],[2.7,3.55,-1,TT],[1.83,4.42,-1,TG],[2.28,4.4,1,TT],[1.43,5.75,1,TG],[.7,5.15,-1,TT],[2.77,6.58,-1,TK],[.78,7.1,-1,TG],[3.43,7.45,-1,TT],[3.0,8.45,1,TT],[.4,8.5,1,TG],[1.08,9.35,1,TK],[.9,11,-1,TT],[3.48,11.35,-1,TK],[.5,12.35,-1,TK],[1.55,11.85,1,TK]].forEach(([x,y,k,m])=>tri(X2(y),Y2(x),k,m));
tri(28.18,2.39,2,TT);tri(50.30,6.02,1,TT);tri(52.65,7.36,-1,TT);tri(50.24,9.43,1,TG);
stripF(30.42,YN,28.84,SF);stripF(XK,YS,47.67,SF);
const LX0=1.5,LY0=2,MW=80,MH=23;

[[10.24,0,1,1],[2.81,4.41,1,-1],[6.07,2.68,-1,-1],[11.35,2.68,1,-1],[18.54,4.71,1,-1],[22.0,2.68,-1,-1],[29.74,2.774,1,-1],[46.26,4.155,-1,-1],[49.40,4.155,1,-1]].forEach(q=>crn(...q));


// ================= الخامة الموحدة والإضاءة =================
const RS=10,mw=MW*RS,mh=MH*RS,Y_=0;   // خريطة الإضاءة على المخطط
function bake(){const d=new Uint8Array(mw*mh*4),wallA=new Float32Array(mw*mh),oc=new Float32Array(mw*mh);
 const put=(A,x0,x1,y0,y1,v)=>{x0+=LX0;x1+=LX0;y0+=LY0;y1+=LY0;for(let j=Math.max(0,Math.floor(y0*RS));j<Math.min(mh,Math.ceil(y1*RS));j++)for(let i=Math.max(0,Math.floor(x0*RS));i<Math.min(mw,Math.ceil(x1*RS));i++)A[j*mw+i]=Math.max(A[j*mw+i],v)};
 WALLS.forEach(w=>w[0]==='x'?put(wallA,w[2],w[3],w[1]-.09,w[1]+.09,1):put(wallA,w[1]-.09,w[1]+.09,w[2],w[3],1));OCC.forEach(o=>put(oc,o[0],o[1],o[2],o[3],o[4]));
 const blur=(A,r)=>{const B=new Float32Array(A.length),n=2*r+1;for(let j=0;j<mh;j++){let s=0;for(let i=-r;i<mw+r;i++){if(i+r<mw&&i+r>=0)s+=A[j*mw+i+r];if(i-r-1>=0)s-=A[j*mw+i-r-1];if(i>=0&&i<mw)B[j*mw+i]=s/n}}for(let i=0;i<mw;i++){let s=0;for(let j=-r;j<mh+r;j++){if(j+r<mh&&j+r>=0)s+=B[(j+r)*mw+i];if(j-r-1>=0)s-=B[(j-r-1)*mw+i];if(j>=0&&j<mh)A[j*mw+i]=s/n}}return A};
 blur(wallA,3);blur(wallA,2);blur(oc,1);blur(oc,1);
 const E=new Float32Array(mw*mh*2);
 ROOMS.forEach(r=>{const Ls=r.L.map(l=>[l[0],l[1],l[2]&&l[2]<.15?.34:1]);for(let j=Math.max(0,Math.floor((r.y0+LY0)*RS));j<Math.min(mh,Math.ceil((r.y1+LY0)*RS));j++)for(let i=Math.max(0,Math.floor((r.x0+LX0)*RS));i<Math.min(mw,Math.ceil((r.x1+LX0)*RS));i++){const x=(i+.5)/RS-LX0,y=(j+.5)/RS-LY0;let a=0,b=0;for(const l of Ls){const q=(x-l[0])**2+(y-l[1])**2;if(q>40)continue;const h=Math.min(r.h,2.85),f=q+h*h;a+=l[2]*h*h/(f*f);const g=q+.75;b+=l[2]*.5/g/(1+q*.35)}const k=j*mw+i;E[k*2]=Math.max(E[k*2],a*r.e);E[k*2+1]=Math.max(E[k*2+1],b*r.e)}});
 for(let k=0;k<mw*mh;k++){d[k*4]=Math.min(255,255*Math.min(1,.34+E[k*2]*1.15)*.8);d[k*4+1]=Math.min(255,255*Math.min(1,.30+E[k*2+1]*.62)*.85);d[k*4+2]=Math.min(255,255*wallA[k]);d[k*4+3]=Math.min(255,255*oc[k])}
 const t=new T.DataTexture(d,mw,mh,T.RGBAFormat);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t}
const U={lm:{value:null},gr:{value:null},wd:{value:null},ms:{value:new T.Vector2(MW,MH)}};
const VS=`attribute vec3 col;attribute vec2 kg;uniform float mir;varying vec3 P,Nn,C;varying vec2 K;
void main(){vec3 p=position,n=normal;C=col;
#ifdef USE_INSTANCING
 p=(instanceMatrix*vec4(p,1.)).xyz;n=mat3(instanceMatrix)*n;
 #ifdef USE_INSTANCING_COLOR
 if(kg.x>19.5)C=instanceColor;
 #endif
#endif
 vec4 w=modelMatrix*vec4(p,1.);vec3 m=mat3(modelMatrix)*n;P=w.xyz;Nn=m;if(mir>.5){P.y=-P.y;Nn.y=-Nn.y;}K=kg;gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS=`precision highp float;uniform sampler2D lm,gr,wd;uniform vec2 ms;uniform float mir,flr;uniform vec3 eye;varying vec3 P,Nn,C;varying vec2 K;
float gl(vec2 u,float s,float w){vec2 q=abs(fract(u/s+.5)-.5)*s,f=fwidth(u)+1e-4;vec2 a=1.-smoothstep(vec2(w),vec2(w)+f,q);return max(a.x,a.y)*clamp(w*3./max(f.x,f.y),0.,1.);}
vec4 L(vec2 b){return texture2D(lm,(b+vec2(1.5,2.0))/ms);}
void main(){vec3 N=normalize(Nn);if(mir>.5&&P.y<0.)discard;
 float k=floor(K.x+.5);vec3 a=C;vec3 an=abs(N);vec2 uv=an.y>.6?vec2(P.x,-P.z):an.x>an.z?vec2(-P.z,P.y):vec2(P.x,P.y);float g=K.y;
 if(k==9.){vec3 e=C*1.25;if(an.y<.6)e=mix(C*.75,vec3(1.05,1.08,1.12),smoothstep(1.,2.5,P.y));gl_FragColor=vec4(pow(min(e,1.),vec3(1./2.2)),1.);return;}
 if(k==14.){gl_FragColor=vec4(pow(C,vec3(1./2.2)),1.);return;}
 if(k==1.||k==2.){vec3 t=texture2D(gr,uv/(k==1.?1.45:1.829)).rgb;t=pow(t,vec3(2.2));t=max(vec3(.004),vec3(.375)+(t-.375)*1.12);t=mix(t,vec3(.375),.55*step(.06,abs(C.r-C.b)/max(C.r,.01)));a=C*t*2.75*vec3(1.012,.988,.968);if(P.x<26.4)a*=1.22;float j=k==1.?gl(uv+vec2(0.,.17),1.2,.001):max(gl(vec2(uv.x-31.30,0.3),.6135,.0014),gl(vec2(.3,uv.y-1.16),.3066,.0012));a*=1.-.45*j;}
 if(k==3.){a*=1.-.28*gl(uv+vec2(.1,.2),.6,.002);a*=.97+.05*texture2D(gr,uv/7.).r;}
 if(k==4.){vec2 g4=uv+.3025-(P.x<26.4?vec2(5.2,1.03):-P.z>4.9&&P.x<40.?vec2(38.36,6.01):vec2(5.2,.98));a*=1.-.06*gl(g4,.605,.0075);a*=1.-.26*gl(g4,.605,.0018);a*=.955+.12*texture2D(gr,uv*1.9).r;}
 if(an.y>.6&&N.y<0.&&P.y>2.3&&(P.x<26.4||(-P.z>4.96&&P.x>36.&&P.x<41.)))a*=P.x<26.4?1.72:1.38;
 if(k==5.){vec3 t=texture2D(wd,uv/vec2(1.,2.)).rgb;a*=pow(t,vec3(2.2))*18.;}
 if(k==6.){float j=gl(vec2(uv.x+.05,.075),.19,.003);a=mix(a,vec3(.8),.75*j);}
 if(k==7.){vec2 q=abs(fract(uv)-.5);a*=.55+.45*step(.4,fract(uv.y*24.));}
 if(k==8.){vec2 q=fract(uv*7.)-.5;float r=length(q),s=abs(sin(atan(q.y,q.x)*4.));a=mix(a*.35,a*1.9,smoothstep(.06,.0,abs(r-.32-.09*s)-.02));}
 if(k==11.){vec2 q=vec2(atan(N.z,N.x)*4.,P.y*18.);q.x+=.5*mod(floor(q.y),2.);a=mix(a,vec3(.02),smoothstep(.36,.3,length(fract(q)-.5)));}
 float lh=1.;if(k==15.){vec2 w=an.y>.6?vec2(P.x,-P.z):vec2(atan(N.z,N.x)*.12+P.x*.7+P.z*.7,P.y);w*=230.;vec2 ip=floor(w),fp=fract(w);float d1=9.,d2=9.;vec2 mv=vec2(0.);for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g2=vec2(float(i),float(j)),o=fract(sin(vec2(dot(ip+g2,vec2(127.1,311.7)),dot(ip+g2,vec2(269.5,183.3))))*43758.5453);vec2 e=g2+o*.8-fp;float d=dot(e,e);if(d<d1){d2=d1;d1=d;mv=e;}else if(d<d2)d2=d;}float fd=1.-smoothstep(.25,1.1,max(fwidth(w.x),fwidth(w.y))),cr=smoothstep(.0,.22,sqrt(d2)-sqrt(d1));vec3 T1=an.y>.6?vec3(1.,0.,0.):normalize(vec3(-N.z,0.,N.x)+1e-4),T2=an.y>.6?vec3(0.,0.,-1.):vec3(0.,1.,0.);N=normalize(N-(T1*mv.x+T2*mv.y)*.20*fd);a*=mix(1.,.80+.24*cr,fd);lh=mix(1.,.55+.55*cr,fd);}
 vec3 Q=P+N*.13;vec2 b=vec2(Q.x,-Q.z);vec4 l=L(b);float fl=l.r/.8,hi=l.g/.85,E;
 vec4 l2=L(vec2(P.x+N.x*.42,-(P.z+N.z*.42)));
 if(N.y>.5){float s=1.-l.a*.62*smoothstep(.35,.0,P.y);E=fl*s*(1.-l.b*.38)*(1.+.12*clamp(P.y,0.,1.5));}
 else if(N.y<-.5)E=P.y>2.3?.50+.30*hi:.30+.18*fl;
 else{float v=smoothstep(.1,2.5,P.y);E=mix(.62*fl,.36*fl+.66*hi,v);E*=1.-.34*exp(-max(P.y,0.)*7.);E*=1.-l2.b*.75;E*=.93+.07*dot(N,vec3(.6,0.,.8));}
 if(k==13.){float u=smoothstep(-.35,.95,N.y);E=mix(.40*fl+.22*hi,.78*fl+.18*hi,u)*(.86+.14*dot(N,vec3(.5,.5,.7)));}
 if(P.y<-.02)E*=exp(P.y*.8);
 if(k==12.)E=E*.7+.35;
 vec3 c=a*E*1.42;vec3 V=normalize(P-eye);if(mir>.5)V=normalize(vec3(P.x-eye.x,P.y+eye.y,P.z-eye.z));
 float fr=pow(1.-clamp(dot(-V,N),0.,1.),4.);
 if(flr<.5&&mir<.5){vec3 R=reflect(V,N);float h=2.505;float sp=0.;if(R.y>.03){float t=min((h-P.y)/R.y,9.);vec3 H=P+R*t;sp=pow(L(vec2(H.x,-H.z)).g,3.);}float amt=g*(.05+.5*fr);vec3 tint=k==10.?a*2.2:vec3(1.);c+=tint*sp*amt;if(k==10.)c=c*.55+a*(.18+.55*pow(abs(R.y),.6))*E;}
 if(k==15.){vec3 h0=normalize(vec3(0.,1.,0.)-V);float s1=pow(max(dot(N,h0),0.),38.)*.34+pow(max(dot(N,normalize(vec3(.35,1.,.2)-V)),0.),160.)*.30;c+=vec3(1.,.93,.95)*s1*E*lh+vec3(.55,.38,.46)*(.05+.30*fr)*E*lh*max(N.y+.35,0.);}
 float al=1.;if(flr>.5){float m=g*(.15+.70*fr);al=1.-m;}
 c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),al);}`;
const mkMat=(mir,flr)=>new T.ShaderMaterial({uniforms:{lm:U.lm,gr:U.gr,wd:U.wd,ms:U.ms,mir:{value:mir},flr:{value:flr},eye:F2.eye},vertexShader:VS,fragmentShader:FS,transparent:!!flr,extensions:{derivatives:true}});

// ================= الطاولة والكرسي والكرسي الدوّار =================
const TINT={c:[1,1,1],k:20,g:.3};
function stoolGeo(){const g=new Geo();g.cyl([0,0,.47],[0,0,.53],.16,TINT,18,.155);g.cyl([0,0,.1],[0,0,.47],.022,mt.chrome,8);for(let k=0;k<5;k++){const t=k*1.257,x=.22*Math.cos(t),y=.22*Math.sin(t);g.cyl([0,0,.13],[x,y,.07],.014,mt.chrome,6);g.cyl([x,y,0],[x,y,.055],.022,mt.blk,7)}return g.build()}
function glassLeaf(w,h){const g=new Geo(),t=.006,B=(a,b,c,d,e,f,m)=>g.box(a,b,c,d,e,f,m),x0=.004,x1=w-.004,z0=.012;
 B(x0,x0+.0015,-t,t,z0,h,mt.gEd);B(x1-.0015,x1,-t,t,z0,h,mt.gEd);B(x0,x1,-t,t,h-.0015,h,mt.gEd);B(x0,x1,-t,t,z0,z0+.0015,mt.gEd);
 for(const[z,q]of[[z0,.055],[h-.055,.055]]){B(x0-.001,x0+.170,-.0155,.0155,z-.001,z+q+.001,mt.steel);for(const e of[-1,1])g.cyl([x0+.030,e*.0155,z+q/2],[x0+.030,e*.0165,z+q/2],.007,mt.chrome,16)}
 B(x1-.075,x1+.001,-.0155,.0155,.905,1.005,mt.steel);for(const e of[-1,1]){g.cyl([x1-.038,e*.0155,.955],[x1-.038,e*.0195,.955],.013,mt.chrome,22);B(x1-.0392,x1-.0368,Math.min(e*.0195,e*.0199),Math.max(e*.0195,e*.0199),.949,.961,mt.blk);
  const hx=x1-.125,y=e*.056;g.cyl([hx,y,.80],[hx,y,1.30],.0135,mt.chrome,22);for(const z of[.80,1.30]){g.cyl([hx,y,z],[hx,y,z+(z>1?.003:-.003)],.0135,mt.chrome,22,.011)}for(const z of[.88,1.22]){g.cyl([hx,e*t,z],[hx,y,z],.0085,mt.chrome,16);g.cyl([hx,e*t,z],[hx,e*(t+.005),z],.017,mt.chrome,22)}}
 return g.build()}
function leafGeo(w,h,d){if(d.leaf==='glassH')return glassLeaf(w,h);const g=new Geo(),m=d.col||{dark:mt.door,wood:mt.wood,grey:mt.grey,greyW:mt.greyN,greyL:mt.greyL,greyS:mt.lTop,bar:mt.grB,darkR:mt.door,court:mt.crt,cream:mt.bgeL,whD:mt.whD,greyS2:mt.gLt}[d.leaf],t=.022,x0=.004,x1=w-.004,wn=d.win&&d.leaf!=='grey'&&d.leaf!=='greyL',top=h-.006;
 if(wn){const rc=d.leaf==='darkR'?2:d.leaf==='greyW',H=RW(...WIN(w,rc)),n=H.length,cx=w/2,cz=(WIN(w,rc)[2]+WIN(w,rc)[3])/2,B=H.map(([x,z])=>{const dx=x-cx,dz=z-cz,t=Math.min(Math.abs(dx)>1e-9?((dx>0?x1:x0)-cx)/dx:1e9,Math.abs(dz)>1e-9?((dz>0?top:.008)-cz)/dz:1e9);return[cx+dx*t,cz+dz*t]});
  for(let i=0;i<n;i++){const j=(i+1)%n,a=H[i],b=H[j],p=B[i],q=B[j],onx=v=>Math.abs(v[0]-x0)<1e-6||Math.abs(v[0]-x1)<1e-6,L=[[a,p,q,b]];if(onx(p)&&onx(q)&&Math.abs(p[0]-q[0])>1e-6){const e=p[1]<cz?.008:top;L.push([p,[p[0],e],[q[0],e],q])}else if(onx(p)!==onx(q)){const c=onx(p)?[p[0],q[1]]:[q[0],p[1]];L.push([p,c,q])}
   for(const f of L)for(const y of[-t,t]){const v=f.map(k=>[k[0],y,k[1]]),o=y<0?v.slice().reverse().map(k=>k):v;for(let k=1;k<o.length-1;k++)g.tri(o[0],o[k+1],o[k],m)}
   g.quad([b[0],-.02,b[1]],[a[0],-.02,a[1]],[a[0],.02,a[1]],[b[0],.02,b[1]],mt.blk)}
  g.quad([x0,t,.008],[x0,-t,.008],[x0,-t,top],[x0,t,top],m);g.quad([x1,-t,.008],[x1,t,.008],[x1,t,top],[x1,-t,top],m);g.quad([x0,-t,top],[x1,-t,top],[x1,t,top],[x0,t,top],m);
  const rb=d.leaf==='cream'?mt.bgeD:d.leaf==='darkR'?mt.fLo:rc?mt.gHi:M('#17181b',0,.45),pr=rc?[[-.004,.0185],[-.003,.030],[.002,.033],[.030,.033],[.036,.028],[.038,.0221]]:[[-.010,.0185],[-.009,.0245],[-.003,.0275],[.006,.0270],[.012,.0245],[.0135,.0221]],O=H.map((p,i)=>{const a=H[(i+n-1)%n],b=H[(i+1)%n],d=[b[0]-a[0],b[1]-a[1]],l=Math.hypot(...d);return[d[1]/l,-d[0]/l]});
  for(const s of[-1,1]){const st=g.p.length/3;for(let k=0;k<pr.length-1;k++)for(let i=0;i<n;i++){const j=(i+1)%n,q=(e,i)=>[H[i][0]+O[i][0]*pr[e][0],s*pr[e][1],H[i][1]+O[i][1]*pr[e][0]],v=[q(k,i),q(k,j),q(k+1,j),q(k+1,i)];s<0?g.quad(v[0],v[1],v[2],v[3],rb):g.quad(v[3],v[2],v[1],v[0],rb)}g.smooth(st)}}else g.box(x0,x1,-t,t,.008,top,m);
 const bar0=g.p.length/3;if(d.leaf==='bar'){const B=(a,b,y0,y1,z0,z1,m_)=>g.box(a,b,t+y0,t+y1,z0,z1,m_),e0=w-.030,e1=w*.33,z=1.02;
  B(e0-.105,e0,0,.052,z-.040,z+.040,mt.satin);B(e0-.100,e0-.005,.052,.0545,z-.034,z+.034,mt.satD);B(e1+.030,e0-.105,0,.030,z-.030,z+.030,mt.satin);B(e1+.085,e0-.108,.030,.056,z-.021,z+.021,mt.satin);B(e1+.085,e0-.108,.0302,.0305,z-.030,z-.021,mt.satD);B(e1+.085,e0-.108,.056,.0563,z-.0035,z+.0035,mt.satD);B(e1+.030,e1+.082,.030,.048,z-.028,z+.028,mt.satin);B(e1,e1+.032,0,.052,z-.034,z+.034,mt.satin);B(e1+.050,e1+.064,.048,.0486,z-.006,z+.006,mt.blk);
  g.cyl([e0-.052,t+.0545,z],[e0-.052,t+.0575,z],.010,mt.chrome,16);
  for(const h_ of[.24,.93,1.60,1.98]){g.cyl([.016,t+.010,h_-.055],[.016,t+.010,h_+.055],.0095,h_>1.9?mt.gold:mt.steel,14);for(const q of[-.0195,.0195])g.cyl([.016,t+.010,h_+q-.0009],[.016,t+.010,h_+q+.0009],.0101,mt.blk,14);B(.020,.054,0,.0026,h_-.055,h_+.055,mt.steel);for(const q of[-.036,0,.036])g.cyl([.040,t+.0026,h_+q],[.040,t+.0036,h_+q],.0042,mt.blk,8)}
  B(.075,.315,0,.050,top-.105,top-.040,mt.satin);B(.080,.310,.050,.0525,top-.100,top-.045,mt.steel);g.cyl([.235,t+.025,top-.040],[.235,t+.025,top-.022],.013,mt.steel,14);
  g.cyl([.235,t+.025,top-.026],[.405,t+.185,top-.026],.0085,mt.steel,10);g.cyl([.405,t+.185,top-.034],[.405,t+.185,top-.014],.012,mt.steel,14);g.cyl([.405,t+.185,top-.020],[.560,t+.050,top-.020],.0075,mt.steel,10);B(.535,.605,.030,.068,top-.028,top-.004,mt.satin);
  // ظلال ناعمة على الدرفة: تحت الذراع، حول علبة الإغلاق، وعند حواف الإطار
  const S=(a,b,z0,z1,k)=>B(a,b,0,.0004+.0001*k,z0,z1,[mt.grB1,mt.grB2,mt.grB3,mt.grB4][k-1]);
  S(e1-.012,e0+.006,.940,1.064,1);S(e1-.006,e0+.002,.956,1.060,2);S(e1,e0,.970,1.056,3);S(.060,.330,top-.145,top-.022,1);S(.066,.324,top-.130,top-.028,2);S(.072,.318,top-.118,top-.034,3);
  for(const[k,d_]of[[1,.050],[2,.032],[3,.018],[4,.008]]){S(x0,x0+d_,.008,top,k);S(x1-d_,x1,.008,top,k);S(x0,x1,top-d_*1.3,top,k)}S(x0,x1,.008,.022,3)}
 if(d.leaf==='bar'&&d.flip)for(let i=bar0;i<g.p.length/3;i++){g.p[i*3+2]*=-1;g.n[i*3+2]*=-1;if(i%3===2)for(const A of[g.p,g.n])for(let j=0;j<3;j++){const q=A[i*3+j];A[i*3+j]=A[i*3-3+j];A[i*3-3+j]=q}}
 if(d.ast)for(const s of[-1,1])g.box(w-.0035,w+.0035,Math.min(s*t,s*(t+.0012)),Math.max(s*t,s*(t+.0012)),.008,top,mt.blk);const hx=w-.075;if(!d.nh&&d.leaf!=='bar')for(const s of[-1,1]){if(d.leaf==='greyL'||d.leaf==='greyS'||d.leaf==='grey'||d.leaf==='greyW'||d.leaf==='cream'||d.leaf==='darkR'||d.leaf==='court'||d.leaf==='whD'||d.leaf==='greyS2'){g.cyl([hx,s*t,1.02],[hx,s*(t+.045),1.02],.012,mt.chrome,8);g.cyl([hx,s*t,1.02],[hx,s*(t+.007),1.02],.026,mt.chrome,16);g.cyl([hx,s*t,.93],[hx,s*(t+.007),.93],.024,mt.chrome,16);g.cyl([hx,s*(t+.007),.93],[hx,s*(t+.0085),.93],.007,mt.blk,8);g.cyl([hx,s*(t+.045),1.02],[hx-.12,s*(t+.045),1.02],.011,mt.chrome,8)}else{g.cyl([hx,s*t,1.0],[hx,s*(t+.05),1.0],.028,mt.chrome,12);g.cyl([hx,s*t,.9],[hx,s*(t+.02),.9],.024,mt.chrome,12)}}return g.build()}

// ================= طفاية الحريق وقزاز الأبواب =================
const ENVC=window.F1ENV;
const PR_V='attribute vec3 col;attribute vec2 kg;uniform float mir;varying vec3 P,N,C;varying vec2 K,v;void main(){vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;N=mat3(modelMatrix)*normal;if(mir>.5){P.y=-P.y;N.y=-N.y;}C=col;K=kg;v=uv;gl_Position=projectionMatrix*viewMatrix*w;}';
const PR_F='precision highp float;uniform sampler2D lm,map;uniform vec2 ms;uniform vec3 eye;varying vec3 P,N,C;varying vec2 K,v;'+ENVC+`
void main(){vec3 n=normalize(N),V=normalize(eye-P),a=C;if(dot(n,V)<0.)n=-n;if(v.x>-.5){vec3 t=texture2D(map,v).rgb;a=C.g>.5?pow(t,vec3(2.2))*1.22:mix(C,vec3(.80,.80,.79),smoothstep(.12,.88,t.g));}vec4 l=texture2D(lm,(vec2(P.x,-P.z)+vec2(1.5,2.0))/ms);float E=.42*l.r/.8+.55*l.g/.85;E=clamp(E,.45,1.1);
 float nv=clamp(dot(n,V),.02,1.),r=K.x,m=K.y;vec3 F=mix(vec3(.045),a,m);F+=(1.-F)*pow(1.-nv,5.)*(1.-r*.8);vec3 q=reflect(-V,n),s=envC(P,q);if(r>.2){vec3 b=vec3(.62)+vec3(.55)*smoothstep(-.1,.95,q.y)-vec3(.30)*smoothstep(.1,-.7,q.y);s=mix(s,b,clamp((r-.12)*3.6,0.,.94));}else if(r>.1){vec3 b=vec3(.42)+vec3(.30)*smoothstep(-.5,.5,q.y);s=mix(s,b,smoothstep(.45,.15,q.y)*.9);}
 float d=.74+.30*n.y+.10*clamp(dot(n,V),0.,1.);vec3 c=a*(1.-m)*E*d*1.38+s*F*E;if(abs(r-.16)<.004&&m<.5){vec2 h=normalize(V.xz);float z=n.x*h.y-n.z*h.x,e=(1.-smoothstep(.25,.75,abs(n.y)));c+=vec3(1.,.93,.93)*E*e*(.30*exp(-pow((z-.40)/.050,2.))+.13*exp(-pow((z-.10)/.040,2.))+.10*exp(-pow((z+.72)/.07,2.)));}c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`;
const DG_V='varying vec3 P,N;void main(){vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;N=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}';
const DG_F='precision highp float;uniform vec3 eye;varying vec3 P,N;'+ENVC+`
void main(){vec3 n=normalize(N),V=normalize(eye-P);if(dot(n,V)<0.)n=-n;float nv=clamp(dot(n,V),0.,1.),F=.115+.885*pow(1.-nv,3.4);vec3 q=reflect(-V,n),s=mix(envC(P,q),envC(P+vec3(0.,.012,0.),normalize(q+vec3(.006,.010,.004))),.35);vec3 c=s*F;c=c/(1.+max(c-.7,0.)*.75);c=pow(max(c,0.),vec3(1./2.2));float A=clamp(.035+F*.75,0.,.92);gl_FragColor=vec4(c*mix(.55,1.,smoothstep(.05,.5,F))+vec3(.010,.016,.014),A);}`;
const RW=(x0,x1,z0,z1,r,n=8)=>{const P=[];for(const[cx,cz,a]of[[x1-r,z1-r,0],[x0+r,z1-r,90],[x0+r,z0+r,180],[x1-r,z0+r,270]])for(let k=0;k<=n;k++){const t=(a+90*k/n)*PI/180;P.push([cx+r*Math.cos(t),cz+r*Math.sin(t)])}return P};
const WIN=(w,rc)=>rc===2?[w/2-.155,w/2+.155,1.27,1.88,.006]:!rc?[w/2-.17,w/2+.17,1.225,1.86,.07]:[w/2-.16,w/2+.16,1.345,1.975,.006];
function glassGeo(w,rc){const H=RW(...WIN(w,rc)),n=H.length,p=[],nn=[],c=[w/2,(WIN(w,rc)[2]+WIN(w,rc)[3])/2];for(let i=0;i<n;i++)for(const q of[c,H[i],H[(i+1)%n]]){p.push(q[0],q[1],0);nn.push(0,0,1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(nn,3));return g}
const tagSheet=()=>window.F1X.ext;

// ================= اللوحات =================
function signAtlas(){const S=2048,c=document.createElement('canvas');c.width=c.height=S;const x=c.getContext('2d'),mp={},ft='"IBM Plex Sans Arabic","Segoe UI",Tahoma,Arial,sans-serif';x.fillStyle='#fff';x.fillRect(0,0,S,S);x.textBaseline='middle';x.textAlign='center';let cx=4,cy=4,rh=0;
 const logo=(X,Y,s,col,dot)=>{x.strokeStyle=col;x.lineWidth=s*.09;x.lineJoin='round';x.beginPath();x.moveTo(X-s*.45,Y-s*.2);x.lineTo(X-s*.45,Y+s*.35);x.lineTo(X,Y+s*.48);x.lineTo(X+s*.45,Y+s*.35);x.lineTo(X+s*.45,Y-s*.2);x.lineTo(X,Y);x.closePath();x.moveTo(X,Y);x.lineTo(X,Y+s*.48);x.stroke();x.fillStyle=dot;x.beginPath();x.arc(X,Y-s*.3,s*.14,0,7);x.fill()};
 SIGNS.forEach(s=>{const key=s.k+s.t;if(!mp[key]){const H={plate:96,list:300,exit:120,big:200,ads:140}[s.k],W=Math.round(H*s.w/s.h);if(cx+W+8>S){cx=4;cy+=rh+8;rh=0}const X=cx,Y=cy;cx+=W+8;rh=Math.max(rh,H);x.save();x.beginPath();x.rect(X,Y,W,H);x.clip();
  if(s.k==='plate'){const g=x.createLinearGradient(X,Y,X+W,Y+H);g.addColorStop(0,'#e3e5e7');g.addColorStop(.5,'#c9ccd0');g.addColorStop(1,'#dfe1e3');x.fillStyle=g;x.fillRect(X,Y,W,H);x.fillStyle='#b01a63';x.fillRect(X+34,Y+8,84,H-16);logo(X+76,Y+46,40,'#fff','#fff');x.fillStyle='#b01a63';x.font='600 50px '+ft;x.direction='rtl';x.fillText(s.t,X+(W+100)/2,Y+H/2+2);x.fillStyle='#9a9da1';for(const q of[18,W-18]){x.beginPath();x.arc(X+q,Y+H/2,9,0,7);x.fill()}}
  if(s.k==='list'){x.fillStyle='#c3c8cc';x.fillRect(X,Y,W,H);x.fillStyle='#fbfbfb';x.fillRect(X+14,Y+14,W-28,H-28);x.fillStyle='#7b2d86';x.beginPath();x.moveTo(X+14,Y+14);x.lineTo(X+W-14,Y+14);x.lineTo(X+W-14,Y+30);x.quadraticCurveTo(X+W/2,Y+50,X+14,Y+20);x.fill();x.fillStyle='#8bbf3a';x.fillRect(X+W/2,Y+H-92,W/2-24,9);x.fillStyle='#7b2d86';x.fillRect(X+W/2,Y+56,W/2-24,9);x.fillStyle='#c9ccd2';for(let k=0;k<13;k++)x.fillRect(X+W/2+4,Y+72+k*10,W/2-32,3);x.fillStyle='#3b3e44';for(let k=0;k<3;k++)x.fillRect(X+34,Y+100+k*36,56,9);x.fillStyle='#d5d8dd';for(let k=0;k<4;k++)x.fillRect(X+26,Y+H-76+k*13,W-52,7);logo(X+44,Y+62,20,'#7b2d86','#8bbf3a')}
  if(s.k==='exit'){x.fillStyle='#0d6b41';x.fillRect(X,Y,W,H);x.fillStyle='#eafff2';x.font='700 54px '+ft;x.direction='ltr';x.fillText('EXIT',X+W*.27,Y+H/2+4);x.fillText('مخرج',X+W*.75,Y+H/2)}
  if(s.k==='big'){x.fillStyle='#6a2369';x.fillRect(X,Y,W,H);x.fillStyle='#8fbf3f';x.beginPath();x.arc(X,Y+H*.75,H*.85,0,7);x.fill();x.fillStyle='#d9dbdd';x.lineWidth=8;x.strokeStyle='#d9dbdd';x.beginPath();x.arc(X,Y+H*.75,H*.87,0,7);x.stroke();logo(X+72,Y+104,88,'#5b2a5c','#5b2a5c');x.fillStyle='#fff';x.direction='rtl';const q=s.t.split('|');x.font='600 48px '+ft;x.fillText(q[0],X+W*.68,Y+62);x.font='700 66px '+ft;x.fillText(q[1],X+W*.68,Y+136)}
  if(s.k==='ads'){x.fillStyle='#7a2f86';x.fillRect(X,Y,W,H);x.strokeStyle='#cdb0d2';x.lineWidth=4;x.strokeRect(X+7,Y+7,W-14,H-14);x.fillStyle='#e9eaec';x.beginPath();x.arc(X+30,Y+H*.6,82,0,7);x.fill();logo(X+58,Y+72,52,'#6a2c78','#8bbf3a');x.fillStyle='#fff';x.direction='rtl';x.font='700 66px '+ft;x.fillText(s.t,X+W*.61,Y+H/2)}
  x.restore();mp[key]=[X/S,Y/S,(X+W)/S,(Y+H)/S]}s.uv=mp[key]});const t=new T.CanvasTexture(c);t.anisotropy=8;return t}
function planes(list,uvOf){const p=[],u=[],q=[];list.forEach(s=>{if(s.z<0)return;if(s.q){const c=uvOf(s),[A,B,C,D]=s.q.map(e=>[e[0],e[2],-e[1]]),a=[c[0],1-c[3]],b=[c[2],1-c[3]],e=[c[2],1-c[1]],d=[c[0],1-c[1]];p.push(...A,...B,...C,...A,...C,...D);u.push(...a,...b,...e,...a,...e,...d);return}const c=uvOf(s),w=s.w/2,h=s.h/2,r=s.rot||0;let U,V;if(s.ax==='x'){U=[s.s>0?-1:1,0]}else U=[0,s.s>0?1:-1];const cs=Math.cos(r),sn=Math.sin(r);U=[U[0]*cs-U[1]*sn,U[0]*sn+U[1]*cs];const o=s.ax==='x'?[s.u,s.c]:[s.c,s.u],P=(a,b)=>[o[0]+U[0]*a*w,s.z+b*h,-(o[1]+U[1]*a*w)];
 const A=P(-1,-1),B=P(1,-1),C=P(1,1),D=P(-1,1);p.push(...A,...B,...C,...A,...C,...D);const a=[c[0],1-c[3]],b=[c[2],1-c[3]],e=[c[2],1-c[1]],d=[c[0],1-c[1]];u.push(...a,...b,...e,...a,...e,...d)});const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));return g}
const TX_V='uniform float mir;varying vec2 v;varying vec3 P;void main(){v=uv;vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;if(mir>.5)P.y=-P.y;gl_Position=projectionMatrix*viewMatrix*w;}';
const TX_F='precision highp float;uniform sampler2D map,lm;uniform vec2 ms;uniform float gain;varying vec2 v;varying vec3 P;void main(){vec4 t=texture2D(map,v);vec4 l=texture2D(lm,(vec2(P.x,-P.z)+vec2(1.5,2.0))/ms);float E=mix(.62*l.r/.8,.45*l.r/.8+.5*l.g/.85,smoothstep(.2,2.4,P.y));gl_FragColor=vec4(t.rgb*pow(clamp(E*1.25,.35,1.12),.4545)*gain,1.);}';
const txM=(map,mir,gain)=>new T.ShaderMaterial({uniforms:{map:{value:map},lm:U.lm,ms:U.ms,mir:{value:mir},gain:{value:gain}},vertexShader:TX_V,fragmentShader:TX_F,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-8});

const txA=(map,mir,gain)=>{const m=txM(map,mir,gain);m.fragmentShader=TX_F.replace('*gain,1.)','*gain,t.a)');m.transparent=true;m.depthWrite=false;m.polygonOffsetUnits=-12;return m};
// ================= التجميع =================
function chunks(g,cell){const by=new Map();for(let i=0;i<g.p.length/9;i++){const x=g.p[i*9],z=g.p[i*9+2],k=Math.floor(x/cell)+'_'+Math.floor(-z/cell);let c=by.get(k);if(!c)by.set(k,c=new Geo());for(let j=0;j<9;j++){c.p.push(g.p[i*9+j]);c.n.push(g.n[i*9+j]);c.c.push(g.c[i*9+j])}for(let j=0;j<6;j++)c.k.push(g.k[i*6+j])}return[...by.values()].map(c=>c.build())}
const F2={ENVC,map:w0,eye:{value:new T.Vector3()},rooms:ROOMS,walls:WALLS,boxes:BX,doors:DOORS,glass:GL,B3,dim:{MW,MH}};
F2.build=function(photoTex,photoUV){F2.ptx=photoTex;F2.puv=photoUV;U.lm.value=bake();U.gr.value=window.F1X.gr;U.wd.value=window.F1X.wd;const root=new T.Group(),mirror=new T.Group();mirror.scale.y=-1;root.add(mirror);
 const m0=mkMat(0,0),m1=mkMat(1,0),mf=mkMat(0,1);mf.depthWrite=false;const add=(mk)=>{const a=mk(m0);root.add(a);const b=mk(m1);mirror.add(b);return[a,b]};
 chunks(G,7).forEach(g=>add(m=>new T.Mesh(g,m)));F2.sets=[];const f=new T.Mesh(FL.build(),mf);f.renderOrder=2;root.add(f);F2.floor=f;
 const inst=(geo,list)=>{const o=new T.Object3D(),c=new T.Color();return add(m=>{const M_=new T.InstancedMesh(geo,m,list.length);list.forEach((q,i)=>{o.position.copy(B3(q[0],q[1],0));o.rotation.set(0,q[2],0);o.updateMatrix();M_.setMatrixAt(i,o.matrix);const l=lin(q[3]);M_.setColorAt(i,c.setRGB(...l))});M_.frustumCulled=false;return M_})};
 
 const sa=signAtlas(),sg=planes(SIGNS,s=>s.uv);root.add(new T.Mesh(sg,txM(sa,0,1)));mirror.add(new T.Mesh(sg,txM(sa,1,1)));
 {const n=64,d=new Uint8Array(n*n*4),e=v=>{const t=Math.min(1,Math.max(0,v));return t*t*(3-2*t)};for(let j=0;j<n;j++)for(let i=0;i<n;i++){const f=Math.min(i,j)/(n-1),k=e((i/(n-1)))*e(j/(n-1));d.set([18,21,26,255*k],(j*n+i)*4)}const t=new T.DataTexture(d,n,n,T.RGBAFormat);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;
  const by=new Map();SHD.forEach(q=>{const[ax,f,sg,u,z,w,h,m,a]=q;let b=by.get(a);if(!b)by.set(a,b=[[],[]]);const X=[u-w/2-m,u-w/2+m,u+w/2-m,u+w/2+m],Z=[z-h/2-m,z-h/2+m,z+h/2-m,z+h/2+m],U_=[0,1,1,0],c=f+sg*.0016,P=(i,j)=>{b[0].push(...(ax==='x'?[X[i],Z[j],-c]:[c,Z[j],-X[i]]));b[1].push(U_[i],U_[j])};for(let i=0;i<3;i++)for(let j=0;j<3;j++){if(i===1&&j===1)continue;P(i,j);P(i+1,j);P(i+1,j+1);P(i,j);P(i+1,j+1);P(i,j+1)}});
  by.forEach((b,a)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(b[0],3));g.setAttribute('uv',new T.Float32BufferAttribute(b[1],2));const h=new T.Mesh(g,new T.MeshBasicMaterial({map:t,transparent:true,opacity:a,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-2}));h.renderOrder=1;root.add(h)})}
 if(photoTex){const g=planes(DEC,s=>photoUV[s.id]),h=new T.Mesh(g,new T.ShaderMaterial({uniforms:{map:{value:photoTex}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;uniform sampler2D map;varying vec2 v;void main(){vec3 c=texture2D(map,v).rgb;gl_FragColor=vec4(mix(c,vec3(1.),smoothstep(.90,.97,min(c.r,min(c.g,c.b)))),1.);}',transparent:true,depthWrite:false,blending:T.MultiplyBlending,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-4}));h.renderOrder=2;root.add(h);
  CUT.forEach(q=>{const f=T.ShapeUtils.triangulateShape(q.V.map(e=>new T.Vector2(e[0],e[1])),[]),p=[],u=[],b=photoUV.ar_t;f.forEach(t=>t.forEach(i=>{const e=q.q(...q.V[i]);p.push(e[0],e[2],-e[1]);u.push(b[0]+(b[2]-b[0])*q.uv[i][0],1-(b[1]+(b[3]-b[1])*q.uv[i][1]))}));const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));root.add(new T.Mesh(g,txM(photoTex,0,1.17)));mirror.add(new T.Mesh(g,txM(photoTex,1,1.17)))})}
 {{const u=k=>'vec4('+photoUV[k].map(v=>v.toFixed(6)).join()+')';GM.lift=sm1(LF2().replace(/U1/g,u('q_l')).replace(/U2/g,u('q_m')).replace(/U3/g,u('q_r')));GM.lift.uniforms.map={value:photoTex};GM.lift.uniforms.gr=U.gr}for(const q of FG){const g=new T.PlaneGeometry(q.b-q.a,q.z1-q.z0);for(const mi of[0,1]){const m=new T.Mesh(g,q.k==='lift'?GM.lift:q.k==='warm'?GM.warm:GM.cool);const u=(q.a+q.b)/2,z=(q.z0+q.z1)/2;m.position.copy(q.ax==='x'?B3(u,q.c,z):B3(q.c,u,z));if(q.ax==='y')m.rotation.y=PI/2;m.renderOrder=1;(mi?mirror:root).add(m)}}}
 if(photoTex)for(let k=0;k<=window.F1X.xt.length;k++){const l=PA.filter(q=>photoUV[q.id]&&(photoUV[q.id][4]||0)===k);if(!l.length)continue;const g=planes(l,s=>photoUV[s.id]);for(const mi of[0,1]){const h=new T.Mesh(g,txA(k?window.F1X.xt[k-1]:photoTex,mi,1.12));h.renderOrder=mi?.5:3;(mi?mirror:root).add(h)}} {const sn=new Set(),p=[],u=[];ROOMS.forEach(r=>r.L.forEach(l=>{const k=l[0].toFixed(2)+l[1].toFixed(2);if(sn.has(k))return;sn.add(k);const s=((l[2]||.29)+.01)*1.75,y=-(r.h-.05);for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,-1],[1,1],[-1,1]]){p.push(l[0]+a*s,y,-l[1]+b*s);u.push(a,b)}}));const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));
  const h=new T.Mesh(g,new T.ShaderMaterial({vertexShader:'varying vec2 v;varying vec3 P;void main(){v=uv;P=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;uniform vec3 eye;varying vec2 v;varying vec3 P;void main(){float c=clamp(abs(normalize(P-eye).y),0.,1.),F=pow(1.-c,3.);vec2 q=1.-smoothstep(vec2(.80),vec2(1.),abs(v)*1.75);gl_FragColor=vec4(vec3(1.),max(q.x*q.y*(.62+.35*F),(.16+.25*F)*exp(-dot(v,v)*3.4)));}',uniforms:{eye:F2.eye},transparent:true,depthWrite:false,side:T.DoubleSide}));h.renderOrder=2.5;h.frustumCulled=false;root.add(h)}
 if(photoTex)for(let k=0;k<=window.F1X.xt.length;k++){const l=PH.filter(q=>(photoUV[q.id][4]||0)===k);if(!l.length)continue;const pg=planes(l,s=>photoUV[s.id]),tx=k?window.F1X.xt[k-1]:photoTex;root.add(new T.Mesh(pg,txM(tx,0,1.17)));mirror.add(new T.Mesh(pg,txM(tx,1,1.17)))}
 {const g=new T.BufferGeometry(),f=(a,n)=>new T.Float32BufferAttribute(a,n);g.setAttribute('position',f(XG.p,3));g.setAttribute('normal',f(XG.n,3));g.setAttribute('col',f(XG.c,3));g.setAttribute('kg',f(XG.k,2));g.setAttribute('uv',f(XG.u,2));const tg=tagSheet();for(const mi of[0,1]){const h=new T.Mesh(g,new T.ShaderMaterial({uniforms:{lm:U.lm,ms:U.ms,map:{value:tg},mir:{value:mi},eye:F2.eye},vertexShader:PR_V,fragmentShader:PR_F,extensions:{derivatives:true}}));(mi?mirror:root).add(h)}
  const c=document.createElement('canvas');c.width=128;c.height=256;const x=c.getContext('2d');x.filter='blur(9px)';x.fillStyle='rgba(20,24,30,.50)';x.fillRect(40,66,50,146);x.fillRect(56,42,16,26);x.lineCap='round';x.beginPath();x.moveTo(56,58);x.bezierCurveTo(10,66,20,150,34,206);x.lineWidth=7;x.strokeStyle='rgba(20,24,30,.38)';x.stroke();x.beginPath();x.moveTo(72,60);x.bezierCurveTo(118,52,108,96,108,140);x.bezierCurveTo(108,168,100,170,84,170);x.lineWidth=9;x.strokeStyle='rgba(20,24,30,.42)';x.stroke();const sm=new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-4}),pg=new T.PlaneGeometry(.40,.80);XS.forEach(q=>{const h=new T.Mesh(pg,sm);h.position.set(q[0],q[1]-.05,q[2]);if(q[3]==='y')h.rotation.y=PI/2;h.scale.x=(q[3]==='y'?-1:1)*q[4];h.renderOrder=1;root.add(h)})}
 const cache={};DOORS.forEach(d=>{if(d.custom){d.g=[];d.base=0;d.sw=d.sw0||(d.hinge?-1.52:1.52);d.t=0;return}const w=d.b-d.a,k=[w.toFixed(3),d.h,d.leaf,d.win,d.ast,d.nh,d.flip,d.col?1:0].join();const ge=cache[k]||(cache[k]=leafGeo(w,d.h,d));d.g=[];for(const[p,m,mi]of[[root,m0,0],[mirror,m1,1]]){const h=new T.Group(),me=new T.Mesh(ge,m);h.add(me);const c=d.c+d.side*(TH/2-.04),u=d.hinge?d.b:d.a;h.position.copy(d.ax==='x'?B3(u,c,0):B3(c,u,0));p.add(h);d.g.push(h);
   if(d.poster&&photoTex&&!mi){const s=d.side*(d.hinge?1:-1);const pg=planes([{id:'door',ax:'x',c:0,u:0,z:.735,w:.31,h:.44,s:1}],q=>photoUV[q.id]),pm=new T.Mesh(pg,txM(photoTex,0,1.17));d.pm=pm;h.add(pm);pm.position.set(w/2,0,0)}
   if(d.leaf==='glassH'){const pg=new T.PlaneGeometry(w-.008,d.h-.012);for(const e of mi?[GM.clear]:[GM.pane,GM.door]){const q=new T.Mesh(pg,e);q.position.set(w/2,(d.h+.012)/2,0);q.renderOrder=4;h.add(q)}}
   if(d.win&&d.leaf!=='grey'){if(!mi){const q=new T.Mesh(glassGeo(w,d.leaf==='darkR'?2:d.leaf==='greyW'),d.glow?GM['g'+d.glow]:GM.door);q.renderOrder=4;h.add(q)}}}
  // زاوية الإغلاق: الدرفة تمتد من المفصلة باتجاه الطرف الثاني
  d.base=d.ax==='x'?(d.hinge?PI:0):(d.hinge?-PI/2:PI/2);const dir=d.ax==='x'?1:1;d.sw=(d.ax==='x'?d.side:-d.side)*(d.hinge?-1:1)*(d.ang||1.5);d.t=d.open?1:0;
  if(d.pm){const n=new T.Vector3(0,0,1);const want=d.ax==='x'?new T.Vector3(0,0,d.side):new T.Vector3(-d.side,0,0);n.set(0,0,-1).applyAxisAngle(new T.Vector3(0,1,0),d.base);const front=n.dot(want)>0;d.pm.position.z=front?-.026:.026;if(!front)d.pm.rotation.y=PI}
  d.g.forEach(h=>h.rotation.y=d.base+d.sw*d.t)});
 GL.forEach(q=>{const[ax,c,a,b,z0,z1,k]=q;const mk=(y0,y1,m)=>{const p=new T.Mesh(new T.PlaneGeometry(b-a,y1-y0),m);const u=(a+b)/2;p.position.copy(ax==='x'?B3(u,c,(y0+y1)/2):B3(c,u,(y0+y1)/2));if(ax==='y')p.rotation.y=PI/2;p.renderOrder=3;root.add(p)};if(k==='rib')mk(z0,z1,GM.rib);else if(k==='clear')mk(z0,z1,GM.clear);else if(k==='pane')mk(z0,z1,GM.pane);else{mk(0,1.2,GM.frost);mk(1.2,z1,GM.clear)}});
 {const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(FCP,3));q.setAttribute('normal',new T.Float32BufferAttribute(FCN,3));root.add(new T.Mesh(q,GM.fcab));mirror.add(new T.Mesh(q,new T.MeshBasicMaterial({color:'#a3a6a4',side:T.DoubleSide})))}
 F2.root=root;F2.mirror=mirror;return root};
const gm=(c,o)=>new T.MeshBasicMaterial({color:c,transparent:true,opacity:o,side:T.DoubleSide,depthWrite:false});
const LF_F='precision highp float;uniform vec3 eye;varying vec3 P,N;'+ENVC+`
void main(){vec3 n=normalize(N),V=normalize(eye-P);if(dot(n,V)<0.)n=-n;n=normalize(n+vec3(.0025*sin(P.y*3.1+P.x*2.),.002*sin(P.x*6.+P.z*5.),0.));vec3 c=envC(P,reflect(-V,n))*vec3(.80,.805,.80)*.92+.02;c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`;
const FC_F='precision highp float;uniform vec3 eye;varying vec3 P,N;'+ENVC+`
float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
void main(){vec3 n=normalize(N),V=normalize(eye-P);if(dot(n,V)<0.)n=-n;float s=abs(N.x)>.5?P.z:P.x,h=P.y;vec3 al=abs(N.x)>.5?vec3(0.,0.,1.):vec3(1.,0.,0.);n+=al*(.030*sin(s*7.3+1.5*sin(h*1.9))+.016*sin(s*17.+h*1.3+1.))+vec3(0.,.010*sin(h*4.1+s*2.3),0.);n=normalize(n);vec3 r=reflect(-V,n),c=vec3(0.);float W=0.;
 for(int i=0;i<11;i++){float k=(float(i)-5.)*.8;float w=exp(-k*k*.09);c+=min(envC(P,normalize(r+vec3(0.,k*.085,0.)+al*(fract(float(i)*.618)-.5)*.10)),vec3(1.9))*w;W+=w;}c/=W;
 float q=ns(vec2(s*5.,3.7))*.6+ns(vec2(s*13.,8.1))*.4;c*=mix(.72,1.08,smoothstep(.30,.66,q));
 float px=length(fwidth(P));float g=mix(ns(vec2(s*5.,h*760.))*.6+ns(vec2(s*13.,h*1900.))*.4,.5,smoothstep(.0004,.0028,px));c*=.93+.14*g;
 float nv=clamp(dot(n,V),.02,1.);c=c*.62*mix(vec3(.80,.765,.715),vec3(1.),pow(1.-nv,5.))*.98+vec3(.05);c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`;
// زجاج مصنفر: ضوء المكتب من ورا، وانعكاس لمبات السقف بس على الوجه
const WG_F=w=>'precision highp float;uniform vec3 eye;varying vec3 P,N;'+ENVC+`
float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
void main(){vec3 n=normalize(N),V=normalize(eye-P);if(dot(n,V)<0.)n=-n;float s=abs(N.x)>.5?P.z:P.x,h=P.y;
 vec3 c=${w?"mix(vec3(.36,.40,.31),vec3(.60,.63,.51),smoothstep(.1,1.8,h))+vec3(.20,.06,.03)*smoothstep(36.0,34.6,P.x)*smoothstep(.9,1.7,h)+vec3(.0,.0,.04)*sin(P.x*1.7)":"mix(vec3(.31,.355,.34),vec3(.46,.485,.465),smoothstep(.1,2.2,h))"};
 float b=ns(vec2(s*.9+3.,h*.7))*.65+ns(vec2(s*2.1,h*1.6+4.))*.35;c*=.84+.32*b;c*=1.-${w?".42":".20"}*smoothstep(.58,.80,ns(vec2(s*1.15+7.3,h*.35)))*smoothstep(1.45,.4,h);
 ${w?"c*=mix(.90,1.,smoothstep(1.21,1.25,h));c*=1.-.38*smoothstep(35.9,34.8,P.x)*exp(-pow((h-.75)/.45,2.));float tq=exp(-pow((P.x-37.02)/.20,2.)-pow((h-.18)/.17,2.));tq=max(tq,.55*smoothstep(39.95,39.6,P.x)*step(39.4,P.x)*smoothstep(1.6,1.1,h));c=mix(c,vec3(.17,.27,.29),tq*.8);":""}
 c+=${w?"vec3(.17,.17,.11)":"vec3(.07,.07,.07)"}*exp(-pow((h-2.0)/.42,2.))*(.5+.5*sin(s*2.6));
 float nv=clamp(dot(n,V),.0,1.),F=.05+.95*pow(1.-nv,4.4);vec3 r=reflect(-V,n);vec3 e=envC(P,r);float L=smoothstep(1.4,2.6,e.g);
 vec3 soft=r.y>0.?vec3(.66):vec3(.26);soft=mix(vec3(.45),soft,clamp(abs(r.y)*5.,0.,1.));c=mix(c,soft,F*.75);c+=vec3(1.)*L*(.20+.75*F);
 c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`;
// أبواب المصعد مراية: اللوحة والجدار المقابل والسقف والأرض
const LF2=()=>'precision highp float;uniform vec3 eye;uniform sampler2D map,gr;varying vec3 P,N;'+ENVC+`
vec4 q4(vec2 p,vec4 r,vec4 u){vec2 t=(p-r.xy)/(r.zw-r.xy);if(t.x<0.||t.x>1.||t.y<0.||t.y>1.)return vec4(0.);return vec4(pow(texture2D(map,vec2(mix(u.x,u.z,1.-t.x),1.-mix(u.w,u.y,t.y))).rgb,vec3(2.2)),1.);}
void main(){vec3 r=normalize(P-eye);r.z=abs(r.z);r.x+=.003*sin(P.y*3.1+P.x*2.)+(P.x>3.84?.006:-.004);r.y+=.002*sin(P.x*6.);vec3 c;float t=-P.z/max(r.z,1e-3);vec3 h=P+r*(6.355/max(r.z,1e-3));
 if(h.y<0.){vec3 f=P+r*(P.y/max(-r.y,1e-3));c=pow(texture2D(gr,f.xz/1.829).rgb,vec3(2.2))*.72;vec3 q=vec3(f.x,0.,f.z);float l=1e3;for(int i=0;i<3;i++){vec2 e=abs(f.xz+r.xz/max(-r.y,1e-3)*2.5-vec2(2.8+2.42*float(i),7.4));l=min(l,max(e.x,e.y));}c+=vec3(.55)*smoothstep(.34,.2,l);}
 else if(h.y>2.5){vec3 f=P+r*((2.5-P.y)/max(r.y,1e-3));c=vec3(.42);for(int i=0;i<3;i++)for(int j=0;j<2;j++){vec2 e=abs(f.xz-vec2(2.8+2.42*float(i),2.75+2.42*float(j)));if(max(e.x,e.y)<.28)c=vec3(1.5);}}
 else{float w=.02;c=mix(vec3(.03),pow(texture2D(gr,h.xy/1.45).rgb,vec3(2.2))*1.05,smoothstep(.13-w,.13+w,h.y));c=mix(c,vec3(.03),smoothstep(1.03-w,1.03+w,h.y));c=mix(c,vec3(.78,.79,.80),smoothstep(1.19-w,1.19+w,h.y));
  if(h.y<2.3&&(h.x>.55&&h.x<2.62||h.x>6.44&&h.x<7.57))c=vec3(.06,.065,.08);if(h.x>3.28&&h.x<5.72&&h.y>1.215&&h.y<2.305)c=vec3(.42,.44,.45);
  vec4 a=q4(h.xy,vec4(3.395,1.28,4.095,2.25),U3);c=mix(c,a.rgb,a.a);a=q4(h.xy,vec4(4.25,1.29,4.75,1.96),U2);c=mix(c,a.rgb,a.a);a=q4(h.xy,vec4(4.905,1.28,5.605,2.25),U1);c=mix(c,a.rgb,a.a);if(h.x>4.24&&h.x<4.76&&h.y>2.06&&h.y<2.27)c=vec3(.20,.04,.14);}
 c*=vec3(.80,.808,.81);c*=.97+.03*sin(P.x*900.)*smoothstep(.002,.0004,fwidth(P.x));c+=.02;c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`;
const sm1=f=>new T.ShaderMaterial({uniforms:{eye:F2.eye},vertexShader:DG_V,fragmentShader:f,side:T.DoubleSide,extensions:{derivatives:true}});
const GW=(a,b,r0=.04,r1=.8)=>sm1('precision highp float;uniform vec3 eye;varying vec3 P,N;'+ENVC+`
float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
void main(){vec3 n=normalize(N),V=normalize(eye-P);if(dot(n,V)<0.)n=-n;float s=P.x+P.z,h=P.y;vec3 c=mix(${a},${b},smoothstep(1.25,1.85,h));c*=.90+.16*ns(vec2(s*4.,h*3.))+.07*ns(vec2(s*60.,h*60.));float nv=clamp(dot(n,V),0.,1.);c=mix(c,min(envC(P,reflect(-V,n)),vec3(1.6)),${r0.toFixed(3)}+${r1.toFixed(2)}*pow(1.-nv,4.6));c=c/(1.+max(c-.7,0.)*.75);gl_FragColor=vec4(pow(max(c,0.),vec3(1./2.2)),1.);}`);
const GM={gw:GW('vec3(.46,.34,.16)','vec3(.80,.66,.42)'),gk:GW('vec3(.002)','vec3(.004)',.010,.55),gc:GW('vec3(.58,.60,.60)','vec3(.80,.82,.83)'),gd:GW('vec3(.20,.13,.08)','vec3(.34,.24,.17)'),fcab:new T.ShaderMaterial({uniforms:{eye:F2.eye},vertexShader:DG_V,fragmentShader:FC_F,side:T.DoubleSide,extensions:{derivatives:true}}),lift:sm1(LF_F),warm:sm1(WG_F(true)),cool:sm1(WG_F(false)),pane:gm('#dff0ea',.05),rib:gm('#4a5d80',.42),clear:gm('#cfe0dc',.13),frost:gm('#9db8ae',.8),door:new T.ShaderMaterial({uniforms:{eye:F2.eye},vertexShader:DG_V,fragmentShader:DG_F,side:T.DoubleSide,transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,premultipliedAlpha:true,extensions:{derivatives:true}})};
F2.TH=TH;const _f=new T.Frustum(),_m=new T.Matrix4(),_s=new T.Sphere(new T.Vector3(),4.6);
F2.cull=function(){};
F2.update=function(dt,p){F2.eye.value.copy(p);let moving=false;const x=p.x,y=-p.z;for(const d of DOORS){if(!d.auto)continue;const m=(d.a+d.b)/2,dx=d.ax==='x'?x-m:x-d.c,dy=d.ax==='x'?y-d.c:y-m,in_=(d.ax==='x'?dy:dx)*d.side>0,near=d.open||(d.zn?x>d.zn[0]&&x<d.zn[1]&&y>d.zn[2]&&y<d.zn[3]:dx*dx+dy*dy<(in_?7.3:3.2));const t=near?1:0;if(Math.abs(d.t-t)>.002){F2.turn(d,d.t+(t-d.t)*Math.min(1,dt*7.5),p);moving=true}}return moving};
// الدرفة قطعة صلبة بأي زاوية: من المفصلة لطرفها. إذا انفتحت على أحد تدفه قدامها وما تمر من وسطه
const _w=new T.Vector3(),RL_=.192,lf=d=>{if(!d.hp){d.g[0].getWorldPosition(_w);const u=d.ax==='x'?_w.x:-_w.z,m=(d.a+d.b)/2,e=u<m;d.hp=[_w.x,-_w.z,Math.abs((e?d.b:d.a)-u)-.012,d.ax==='x'?(e?0:PI):(e?PI/2:-PI/2)]}const h=d.hp,a=(d.custom?h[3]:0)+d.g[0].rotation.y;return[h[0],h[1],h[0]+Math.cos(a)*h[2],h[1]+Math.sin(a)*h[2]]},
 lsd=(l,x,y)=>(l[2]-l[0])*(y-l[1])-(l[3]-l[1])*(x-l[0]),
 // يبعد النقطة عن الدرفة لمسافة r من جهتها (sd)، ويرجع المكان الجديد أو null إذا ما فيه تلامس
 lpu=(l,x,y,r,sd)=>{const ux=l[2]-l[0],uy=l[3]-l[1],q=ux*ux+uy*uy,t=((x-l[0])*ux+(y-l[1])*uy)/q;if(t>=0&&t<=1){const n=Math.sqrt(q),e=lsd(l,x,y)/n;if(e*sd>=r)return null;if(e*sd<0&&Math.abs(e)>.5)return null;return[x+(-uy/n)*sd*(r-e*sd),y+(ux/n)*sd*(r-e*sd)]}const c=t<0?0:1,cx=l[0]+ux*c,cy=l[1]+uy*c,ex=x-cx,ey=y-cy,e=Math.hypot(ex,ey);if(e>=r||e<1e-5)return null;return[cx+ex/e*r,cy+ey/e*r]},
 leafs=()=>DOORS.filter(d=>d.g&&d.g[0]&&(d.auto||d.open)).map(lf);F2.leafs=leafs;F2.lf=lf;
F2.turn=function(d,nt,p){if(!d.g||!d.g[0]){d.t=nt;return}const n=Math.max(1,Math.ceil(Math.abs((nt-d.t)*d.sw)/.05)),dt=(nt-d.t)/n;for(let i=0;i<n;i++){const l0=lf(d),x=p.x,y=-p.z,sd=lsd(l0,x,y)>=0?1:-1,t0=d.t,set=t=>{d.t=t;for(const h of d.g)h.rotation.y=d.base+d.sw*t};set(t0+dt);if(Math.hypot(x-l0[0],y-l0[1])>1.6)continue;const l1=lf(d),q=lpu(l1,x,y,RL_,sd);if(!q)continue;p.x=q[0];p.z=-q[1];F2.box(p,.2);const c=lpu(l1,p.x,-p.z,.15,sd);if(c){set(t0);p.x=x;p.z=-y;return}}};
F2.collide=function(p,r){for(let k=0;k<3;k++){let hit=0;for(const d of DOORS){if(!d.g||!d.g[0]||!(d.auto||d.open)||Math.abs(p.x-(d.ax==='x'?(d.a+d.b)/2:d.c))>2.2||Math.abs(-p.z-(d.ax==='x'?d.c:(d.a+d.b)/2))>2.2)continue;const l=lf(d),q=lpu(l,p.x,-p.z,r-.008,lsd(l,p.x,-p.z)>=0?1:-1);if(q){p.x=q[0];p.z=-q[1];hit=1}}F2.box(p,r);if(!hit)break}};
F2.box=function(p,r){let x=p.x,y=-p.z;for(let it=0;it<4;it++)for(const b of BX){if(b[4]>1.5)continue;if(x>b[0]-r&&x<b[1]+r&&y>b[2]-r&&y<b[3]+r){const a=[x-b[0]+r,b[1]+r-x,y-b[2]+r,b[3]+r-y],m=Math.min(...a);if(m===a[0])x=b[0]-r;else if(m===a[1])x=b[1]+r;else if(m===a[2])y=b[2]-r;else y=b[3]+r}}
 p.x=Math.max(-1,Math.min(MW-LX0,x));p.z=-Math.max(-1,Math.min(MH-LY0,y));return p};
F2.near=p=>{const x=p.x,y=-p.z;let m=1;for(const b of BX){const dx=Math.max(b[0]-x,x-b[1],0),dy=Math.max(b[2]-y,y-b[3],0);if(dx<m&&dy<m)m=Math.min(m,Math.hypot(dx,dy))}for(const l of leafs()){const ux=l[2]-l[0],uy=l[3]-l[1],t=Math.max(0,Math.min(1,((x-l[0])*ux+(y-l[1])*uy)/(ux*ux+uy*uy)));m=Math.min(m,Math.hypot(x-l[0]-ux*t,y-l[1]-uy*t))}return Math.max(.05,Math.min(.2,(m-.1)*.42))};
F2.free=function(){U.lm.value.dispose();U.gr.value.dispose()};
F2.where=(x,y)=>ROOMS.filter(q=>x>=q.x0&&x<=q.x1&&y>=q.y0&&y<=q.y1).sort((a,b)=>(a.x1-a.x0)*(a.y1-a.y0)-(b.x1-b.x0)*(b.y1-b.y0))[0];
return F2};

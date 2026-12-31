// يفك ملفات المجسم (assets/out.bin و in.bin) ويجهز مصفوفاتها. يشتغل في الخلفية (Worker) عشان الصفحة ما تعلّق، وإذا ما نفع الـWorker يشتغل داخل الصفحة.
(function(g){
'use strict';
var inWorker=typeof document==='undefined';if(inWorker)importScripts(g.location.search?'lib/fflate.min.js'+g.location.search:'lib/fflate.min.js');
function decode(u8,o){   // o: lo بداية الإحداثيات، sz مداها، K التوسيع، org أصل كل قسم، ext خارجي
 var z=g.fflate.inflateSync(u8),n=new DataView(z.buffer,z.byteOffset).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(z.subarray(4,4+n))),p=4+n,tr=[];
 function u16(v,c){var s=v*c,a=new Uint16Array(s),i,j,t;for(j=0;j<c;j++){t=0;for(i=0;i<v;i++){var k=p+j*v+i;t=(t+z[k]+(z[k+s]<<8))&65535;a[i*c+j]=t;}}p+=s*2;return a;}
 h.sec.forEach(function(s){var org=h.org&&h.org[s]||o.org[s]||(s.slice(0,5)==='leaf_'?o.org.leaf:o.org.all);h[s].forEach(function(e){
  var v=e.v,m=e.i,q=u16(v,3),P=new Float32Array(v*3),N=new Int8Array(v*4),i,j,t;
  for(i=0;i<v;i++){P[i*3]=(q[i*3]/65535*o.sz[0]+o.lo[0]-org[0])*o.K;P[i*3+1]=q[i*3+2]/65535*o.sz[2]+o.lo[2];P[i*3+2]=(org[1]-(q[i*3+1]/65535*o.sz[1]+o.lo[1]))*o.K;
   N[i*4]=z[p+i];N[i*4+1]=z[p+2*v+i];N[i*4+2]=-(z[p+v+i]<<24>>24);if(o.ext&&e.n==='flag'){N[i*4]*=.4;N[i*4+2]*=.4;N[i*4+1]=100;}}p+=v*3;
  if(e.u)e.u=u16(v,2);if(e.w)e.w=u16(v,2);
  if(e.c){var c=new Uint8Array(v*4);for(j=0;j<4;j++){t=0;for(i=0;i<v;i++){t=(t+z[p+j*v+i])&255;c[i*4+j]=t;}}p+=v*4;e.c=c;}
  var ix=v<65536?new Uint16Array(m):new Uint32Array(m);t=0;for(i=0;i<m;i++){var d=(z[p+i]|z[p+m+i]<<8|z[p+2*m+i]<<16|z[p+3*m+i]<<24)>>>0;t=(t+((d>>>1)^-(d&1)))|0;ix[i]=t;}p+=m*4;
  if(o.ext&&e.n.slice(0,5)==='glass'){   // قيمة عشوائية لكل لوح زجاج
   var P2=new Float32Array(m*3),N2=new Int8Array(m*4),r=new Float32Array(m);for(i=0;i<m;i++){t=ix[i];for(j=0;j<3;j++){P2[i*3+j]=P[t*3+j];N2[i*4+j]=N[t*4+j];}var w=Math.floor(i/6),y=Math.sin(w*127.1+(e.n==='glassB'?31:7))*43758.5453;r[i]=y-Math.floor(y);}
   P=P2;N=N2;ix=null;e.r=r;tr.push(r.buffer);}
  e.P=P;e.N=N;e.x=ix;tr.push(P.buffer,N.buffer);if(ix)tr.push(ix.buffer);if(e.u)tr.push(e.u.buffer);if(e.w)tr.push(e.w.buffer);if(e.c)tr.push(e.c.buffer);});});
 return[h,tr];}
if(inWorker)g.onmessage=function(e){try{var r=decode(new Uint8Array(e.data.b),e.data.o);g.postMessage({h:r[0]},r[1]);}catch(x){g.postMessage({e:String(x&&x.stack||x)});}};
else g.decodeGeo=function(u8,o){return decode(u8,o)[0];};
})(typeof self!=='undefined'?self:this);

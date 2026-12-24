// ISIŞAH: canlı çelik sahneleri. WebGL2, bağımlılık yok.
//   data-sahne="duvar"  yan yana paslanmaz borular; ad çeliğin içinde ısınır, dokunulan boru tavlanır
//   data-sahne="boru"   aynı boru üç üründe: düz boru, bükülü rezistans, sarmal eşanjör
// Sahne kurulamazsa ya da hareket azaltma açıksa sayfadaki duran görüntü yerinde kalır.
const ISI=`vec3 kor(float T){ // sıcaklık -> ışıma (kızıl, turuncu, kehribar)
 vec3 c=mix(vec3(0),vec3(.24,.002,.009),smoothstep(.34,.52,T));
 c=mix(c,vec3(1.10,.016,.012),smoothstep(.48,.66,T));
 c=mix(c,vec3(2.3,.17,.006),smoothstep(.62,.80,T));
 c=mix(c,vec3(3.4,.58,.012),smoothstep(.78,.96,T));
 return mix(c,vec3(4.8,2.0,.20),smoothstep(.96,1.18,T));}
vec3 menevis(float h){ // tav renkleri: saman, tunç, mor, mavi, gri
 vec3 c=vec3(1);
 c=mix(c,vec3(1.03,.84,.50),smoothstep(.07,.20,h));
 c=mix(c,vec3(.93,.54,.24),smoothstep(.20,.33,h));
 c=mix(c,vec3(.55,.25,.42),smoothstep(.33,.45,h));
 c=mix(c,vec3(.22,.33,.80),smoothstep(.45,.58,h));
 c=mix(c,vec3(.40,.60,.78),smoothstep(.60,.76,h));
 c=mix(c,vec3(.40,.40,.41),smoothstep(.78,1.,h));
 return c;}`;
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
// gölgelendirici derlemesi sayfayı dondurmasın: tarayıcı destekliyorsa bitmesi beklenir, sonra denetlenir
const baglandi=async(g,ps)=>{const e=g.getExtension('KHR_parallel_shader_compile');
  for(const p of ps){if(e)for(let i=0;i<500&&!g.isContextLost()&&!g.getProgramParameter(p,e.COMPLETION_STATUS_KHR);i++)await new Promise(r=>setTimeout(r,12));
    if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error((g.getAttachedShaders(p)||[]).map(h=>g.getShaderInfoLog(h)).join('')||g.getProgramInfoLog(p)||'baglanmadi')}};

/* ---------- çelik duvar ---------- */
const VS=`#version 300 es
in vec2 a;void main(){gl_Position=vec4(a,0.,1.);}`;
const FS=`#version 300 es
precision highp float;precision highp int;
out vec4 renk;
uniform vec2 uCoz,uTan,uDon;uniform vec3 uGoz;uniform mat3 uKam;uniform vec4 uHk,uGk;
uniform float uTek,uPul,uKen,uDEs,uPara,uYan;uniform vec2 uOrta;uniform vec3 uSayfa;uniform float uPx,uIsik,uDamgaBoy,uZaman,uPus,uSac,uAlt,uTon;uniform int uOrn;
uniform sampler2D uIsi,uIz,uParilti,uCevre,uDamga;
const float R=.502;
float h1(float n){return fract(sin(n*91.3458+1.7)*47453.5453);}
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float gur(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float zj(float j){return (h1(j)-.5)*.09;}
bool kes(vec2 o,vec2 d,float j,out float t){if(j<uAlt)return false;vec2 q=o-vec2(j,zj(j));float a=dot(d,d),b=dot(q,d),D=b*b-a*(dot(q,q)-R*R);
 if(D<0.)return false;t=(-b-sqrt(D))/a;return t>1e-3;}
vec2 isiAl(vec2 p,float j){
 vec2 k=(vec2(p.x,mix(p.y,j,uTek))-uHk.xy)*uHk.zw,ic=step(abs(k-.5),vec2(.5)),a=texture(uIsi,k).rg*ic.x*ic.y,b=texture(uIz,(vec2(p.x,j)-uGk.xy)*uGk.zw).rg;
 if(a.r>.3)a.r*=1.+.03*sin(uZaman*.9+p.x*.35)+.05*(gur(vec2(p.x*.7-uZaman*.35,p.y*.8+uZaman*.12))-.5);
 return vec2(max(a.r,b.r),max(a.g,b.g));}
${ISI}
vec3 ornek(float az,float el,float l){vec3 e=textureLod(uCevre,vec2(az/3.14159+.5,.5-el/3.14159),l).rgb;return e*e*8.;}
vec3 cevre(vec3 d,float p,vec2 y){d=normalize(d+vec3((y-uOrta)*uPara,0.));
 float az=atan(d.x,max(d.z,.05))+uDon.x,el=asin(clamp(d.y,-1.,1.))+uDon.y*(1.-abs(d.y));
 float l=1.+p*3.,s=.012+p*.13;
 if(p>.7)return ornek(az,el,l+.6);
 return ornek(az,el,l)*.4+(ornek(az,el+1.35*s,l)+ornek(az,el-1.35*s,l))*.3;}
vec4 izle(vec3 o,vec3 d,int nb){
 vec3 L=vec3(0),k=vec3(1);float kendi=-1e6,pz=.2;
 for(int b=0;b<nb;b++){
  float y0=b==0?o.y+d.y*(R*.8-o.z)/d.z:o.y,j0=floor(y0+.5),en=1e9,js=0.;
  for(int i=-1;i<=1;i++){float j=j0+float(i),t;if(j==kendi)continue;if(kes(o.yz,d.yz,j,t)&&t<en){en=t;js=j;}}
  if(en>1e8){
   if(b==0)return o.y-d.y*o.z/d.z>uAlt-R*.98?vec4(vec3(.012,.014,.018)*uIsik,1.):vec4(0);
   if(d.z>0.)L+=k*cevre(d,pz,o.xy);else if(o.y<uAlt+.3)L+=k*vec3(.75);break;}
  vec3 p=o+d*en;vec2 m=(p.yz-vec2(js,zj(js)))/R;float f=atan(m.x,m.y);
  vec2 I=isiAl(p.xy,js);
  vec3 F0=vec3(.70,.70,.695)*(.86+.20*h1(js*3.1));
  float e=0.,ny=0.,pul=.4;
  if(b==0){
   e=(gur(vec2(p.x*.09+js*3.7,js*5.7))-.5)*.05;ny=(gur(vec2(p.x*.11,js*9.1))-.5)*.03;
   if(I.r>.3)pul=gur(vec2(p.x*.55+js*7.,f*2.+js*3.))*.6+gur(vec2(p.x*2.1,f*7.+js*5.))*.4;
   float iz=en*uPx/(R*max(m.y,.12)),kay=js*7.31;
   float g2=1.-smoothstep(.15,.6,iz*26.),g3=1.-smoothstep(.15,.6,iz*90.);
   float n2=gur(vec2(f*26.+kay*2.,p.x*.045+kay)),n3=gur(vec2(f*90.+kay*3.,p.x*.12));
   F0*=1.-(.055*g2*(n2-.5)+.085*g3*(n3-.5))*2.;
   e+=(n2-.5)*.012*g2;
   pz=.13+.14*h1(js+9.)+min(iz*1.6,1.2);
  }
  float ce=cos(e),se=sin(e);m=vec2(m.x*ce-m.y*se,m.x*se+m.y*ce);
  vec3 n=normalize(vec3(ny,m));
  float c=clamp(dot(-d,n),0.,1.);
  float sic=smoothstep(.42,.80,I.r);
  vec3 F=(F0+(1.-F0)*pow(1.-c,5.))*menevis(I.g)*mix(1.,.09,sic);
  vec3 E=kor(I.r*(1.-uPul*smoothstep(.40,.90,pul)))*(uKen+(1.-uKen)*m.y*m.y);
  if(b==0){
   if(uDamgaBoy>0.){float s=h1(js*1.37+4.);
    if(s>uDEs){float u=(p.x+s*173.)/uDamgaBoy,v=(f-.02)/.80+.5;
     if(v>0.&&v<1.){float a=texture(uDamga,vec2(u,1.-v)).r*.82*(1.-smoothstep(.20,.42,I.r));F*=1.-a;L+=k*a*vec3(.010,.011,.013);}}}
   E+=texture(uParilti,(p.xy-uGk.xy)*uGk.zw).rgb*uPus*(.35+.65*m.y)*(1.-sic);
  }
  L+=k*E/uIsik;k*=F;o=p;d=reflect(d,n);kendi=js;pz+=.38;
  if(b==nb-1)L+=k*vec3(.15,.17,.20);
 }
 return vec4(min(L*uIsik,vec3(9.)),1.);}
vec3 ton(vec3 c){c=1.-exp(-c*uTon);c=pow(c,vec3(1./2.2));return mix(c,c*c*(3.-2.*c),uSac);}
vec3 sahne(vec3 o,vec3 d){
 vec4 r=izle(o,d,3);if(r.a>.5)return ton(r.rgb);
 float yz=uAlt-R;if(d.y>-1e-4)return uSayfa;
 float t=(yz-o.y)/d.y;vec3 p=o+d*t;float u=max(p.z-.3,0.);      // beyaz zemin: duvarin golgesi, yansimasi, isisi
 vec3 g=texture(uParilti,(vec2(p.x,uAlt+2.)-uGk.xy)*uGk.zw).rgb;
 float sicak=(1.-exp(-(g.r+g.g)*.55))*exp(-u*.085);
 vec3 c=uSayfa*(1.-.34*exp(-u*1.5)-.10*exp(-u*.22));
 c*=mix(vec3(1),vec3(1.,.80,.66),sicak);
 vec4 y=izle(vec3(p.x,yz+.001,p.z),vec3(d.x,-d.y,d.z),2);
 if(y.a>.5)c=mix(c,ton(y.rgb),uYan*exp(-u*.16)*(1.-smoothstep(14.,30.,u)));
 return c;}
void main(){
 vec4 T=vec4(0);
 for(int s=0;s<uOrn;s++){
  vec2 q=gl_FragCoord.xy+(uOrn==1?vec2(0):(s==0?vec2(.2,.26):vec2(-.2,-.26)));
  vec4 r=vec4(sahne(uGoz,normalize(uKam*vec3((q/uCoz*2.-1.)*uTan,-1.))),1.);
  T+=r;
 }
 T/=float(uOrn);
 T.rgb+=(h2(gl_FragCoord.xy)-.5)/255.*T.a;
 renk=T;
}`;
const KOR=[[.34,.52,.24,.002,.009],[.48,.66,1.10,.016,.012],[.62,.80,2.3,.17,.006],[.78,.96,3.4,.58,.012],[.96,1.18,4.8,2.0,.20]];
const kor=T=>{let r=0,g=0,b=0;for(const k of KOR){const m=ss(k[0],k[1],T);r+=(k[2]-r)*m;g+=(k[3]-g)*m;b+=(k[4]-b)*m}return[r,g,b]};
const RAD=Math.PI/180;
class Celik{
  constructor(cv,o){
    this.cv=cv;this.o={hfov:52,aci:[24,5],dpr:2,orn:0,N:6,SR:6,isik:.66,ton:1.35,sac:.30,pus:.16,T0:.60,T1:1.12,alt:-3,ara:1,satir:[[0,1,2,3,4,5]],sol:-.88,sag:.92,taban:-.50,damga:true,...o};
    this.t=0;this.el=[];this.kapi=0;this.kay=[0,0];this.don=[0,0];
  }
  async kur(){
    const g=this.g=this.cv.getContext('webgl2',{antialias:false,alpha:true,premultipliedAlpha:true,powerPreference:'high-performance'});if(!g)throw Error('webgl2 yok');
    const sh=(t,s)=>{const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);return h};
    const p=g.createProgram(),v=sh(g.VERTEX_SHADER,VS),f=sh(g.FRAGMENT_SHADER,FS);g.attachShader(p,v);g.attachShader(p,f);g.linkProgram(p);
    await baglandi(g,[p]);
    g.useProgram(p);const U={};this.u=n=>U[n]??(U[n]=g.getUniformLocation(p,n));
    const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const al=g.getAttribLocation(p,'a');g.enableVertexAttribArray(al);g.vertexAttribPointer(al,2,g.FLOAT,false,0,0);
    ['uIsi','uIz','uParilti','uCevre','uDamga'].forEach((n,i)=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);g.uniform1i(this.u(n),i);
      const p=(k,v)=>g.texParameteri(g.TEXTURE_2D,k,v);p(g.TEXTURE_MIN_FILTER,g.LINEAR);p(g.TEXTURE_MAG_FILTER,g.LINEAR);p(g.TEXTURE_WRAP_S,n==='uDamga'?g.REPEAT:n==='uCevre'?g.MIRRORED_REPEAT:g.CLAMP_TO_EDGE);p(g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);});
    g.activeTexture(g.TEXTURE3);g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,this.o.cevre);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);
    this.boyut();
  }
  // --- kamera: harfler dünyada sabit durur, kamera ekrana sığdırmak için yer değiştirir
  boy2(){const H=this.o.harf,N=this.o.N,S=this.o.satir,g=S.map(a=>(H[a[a.length-1]].x1-H[a[0]].x0)*N),en=Math.max(...g);
    return{en,satir:S.map((a,i)=>({harfler:a,x:0,alt:-.5+(S.length-1-i)*(N+this.o.ara),g:g[i]})),ust:-.5+(S.length-1)*(N+this.o.ara)+N}}
  donus(){const[a,b]=this.o.aci,ca=Math.cos(a*RAD),sa=Math.sin(a*RAD),cb=Math.cos(b*RAD),sb=Math.sin(b*RAD);return[ca,0,-sa,sa*sb,cb,ca*sb,sa*cb,-sb,ca*cb]}
  yans(C,x,y,z=.3){const K=this.K,v=[x-C[0],y-C[1],z-C[2]],c=[0,3,6].map(i=>K[i]*v[0]+K[i+1]*v[1]+K[i+2]*v[2]);return[c[0]/this.tx,c[1]/this.ty,-c[2]]}
  kamera(){
    const o=this.o,asp=this.W/this.H,B=this.B0=this.boy2();this.tx=Math.tan(o.hfov/2*RAD);this.ty=this.tx/asp;this.K=this.donus();const K=this.K;
    const goz=q=>[q[0]+K[6]*q[2],q[1]+K[7]*q[2],K[8]*q[2]],yo=B.ust/2,yb=o.alt-.5;
    const hata=q=>{const C=goz(q),l=this.yans(C,0,yo),r=this.yans(C,B.en,yo),a=this.yans(C,-40,yb,0),b=this.yans(C,B.en+20,yb,0);
      const s=-(a[0]+a[2])/((b[0]-a[0])+(b[2]-a[2])),w=a[2]+s*(b[2]-a[2]);return[l[0]/l[2]-o.sol,r[0]/r[2]-o.sag,(a[1]+s*(b[1]-a[1]))/w-o.taban]};
    let q=[B.en/2,yo,B.en/(this.tx*(o.sag-o.sol))];
    for(let n=0;n<24;n++){const e=hata(q),h=1e-3,J=[0,1,2].map(i=>{const p=q.slice();p[i]+=h;return hata(p).map((v,k)=>(v-e[k])/h)}); // sütunlar
      const M=[0,1,2].map(r=>[J[0][r],J[1][r],J[2][r],-e[r]]);for(let i=0;i<3;i++){let p=i;for(let r=i+1;r<3;r++)if(Math.abs(M[r][i])>Math.abs(M[p][i]))p=r;[M[i],M[p]]=[M[p],M[i]];for(let r=0;r<3;r++)if(r!==i){const m=M[r][i]/M[i][i];for(let c=i;c<4;c++)M[r][c]-=m*M[i][c]}}
      const d=[0,1,2].map(i=>M[i][3]/M[i][i]),z=Math.min(1,6/Math.hypot(...d));q=q.map((v,i)=>v+d[i]*z);if(Math.hypot(...d)<1e-5)break;}
    this.C=goz(q);this.uzak=q[2];
  }
  isin(px,py,z=.4){const K=this.K,e=[(px/this.W*2-1)*this.tx,(1-py/this.H*2)*this.ty,-1],d=[0,1,2].map(i=>K[i]*e[0]+K[i+3]*e[1]+K[i+6]*e[2]),t=(z-this.C[2])/d[2];return[this.C[0]+d[0]*t,this.C[1]+d[1]*t,t]}
  boyut(){
    const g=this.g,o=this.o,r=this.cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,o.dpr);if(!r.width||!r.height)return;this.W=r.width;this.H=r.height;
    this.cv.width=Math.round(r.width*d);this.cv.height=Math.round(r.height*d);g.viewport(0,0,this.cv.width,this.cv.height);this.kamera();
    // harf ızgarası: yalnız adın çevresi
    const B=this.B0,p=3,pa=Math.ceil(o.N*.2)+2,w=B.en+2*p,h=Math.ceil(B.ust+.5)+p+pa;this.hk=[-p,-.5-pa,w,h];const NX=this.NX=Math.min(1024,Math.max(384,Math.round(r.width*Math.min(d,1.5)/1.6))),NY=this.NY=h*o.SR,n=NX*NY;
    const eski=this.T&&this.T.length===n;if(!eski){this.T=new Float32Array(n);this.Y=new Float32Array(n);this.h=new Float32Array(n);this.D=new Float32Array(n*2);if(this.kapi)this.t=Math.max(this.t,0)}
    // el izi ızgarası: görünen duvar
    const k=[[0,0],[r.width,0],[0,r.height],[r.width,r.height]].map(q=>this.isin(...q,0)),xs=k.map(v=>v[0]),ys=k.map(v=>v[1]),x0=Math.max(Math.min(...xs)-2,-60),x1=Math.min(Math.max(...xs)+2,90),y0=o.alt-1,y1=Math.min(Math.ceil(Math.max(...ys))+1,60);
    this.NR=y1-y0+1;this.gk=[x0,y0-.5,x1-x0,this.NR];this.PX=320;const m=this.PX*this.NR;this.P=new Float32Array(m);this.Q=new Float32Array(m);this.ph=new Float32Array(m);this.E=new Float32Array(m*2);
    this.GX=128;this.GY=this.NR*2;this.G=new Float32Array(this.GX*this.GY*3);this.kirli=this.halekirli=1;this.maske();if(!this.damgali)this.damga();this.oturdu=0;
    g.uniform2f(this.u('uCoz'),this.cv.width,this.cv.height);g.uniform2f(this.u('uTan'),this.tx,this.ty);g.uniform4f(this.u('uHk'),this.hk[0],this.hk[1],1/w,1/h);g.uniform4f(this.u('uGk'),this.gk[0],this.gk[1],1/this.gk[2],1/this.NR);
    g.uniform1f(this.u('uPx'),2*this.tx/this.cv.width);g.uniform1i(this.u('uOrn'),o.orn||(d<1.5?2:1));g.uniform1f(this.u('uAlt'),o.alt);g.uniformMatrix3fv(this.u('uKam'),false,this.K);
  }
  maske(){ // harfler: kenarı keskin örtü, içi kenardan uzaklaştıkça daha sıcak
    const o=this.o,H=o.harf,N=o.N,{NX,NY}=this,[x0,y0,w,h]=this.hk,c=document.createElement('canvas');c.width=NX;c.height=NY*2;const x=c.getContext('2d',{willReadFrequently:true}),kx=NX/w,ky=NY*2/h;x.fillStyle='#fff';
    for(const l of this.B0.satir){const b=H[l.harfler[0]].x0;for(const i of l.harfler){x.setTransform(kx*N,0,0,ky*N,(l.x-b*N-x0)*kx,(y0+h-(l.alt+N))*ky);x.fill(new Path2D(H[i].d));}}
    const d=x.getImageData(0,0,NX,NY*2).data,M=this.M=new Float32Array(NX*NY);for(let j=0;j<NY;j++){const r=(NY-1-j)*2;for(let i=0;i<NX;i++)M[j*NX+i]=Math.max(0,((d[(r*NX+i)*4+3]+d[((r+1)*NX+i)*4+3])/510-.22)/.78);}
    const b=this.B=M.slice();const bl=(n,ad,m,adm,k)=>{for(let q=0;q<m;q++){let o=q*adm,s=0;for(let i=0;i<n;i++,o+=ad){s+=(b[o]-s)*k;b[o]=s}o-=ad;for(let i=0;i<n;i++,o-=ad){s+=(b[o]-s)*k;b[o]=s}}};
    bl(NX,1,NY,NX,1-Math.exp(-(w/NX)/(o.ic??.9)));bl(NY,NX,NX,1,1-Math.exp(-(h/NY)/((o.ic??.9)*.6)));
  }
  damga(){
    const g=this.g,c=document.createElement('canvas');c.width=2048;c.height=56;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,2048,56);x.fillStyle='#fff';x.font='500 42px ui-monospace,Menlo,Consolas,monospace';x.textBaseline='middle';
    const t=new Date(),i=n=>String(n).padStart(2,'0');x.fillText(`BORŞAH AISI304 10,00X0,5   ${i(t.getDate())}/${i(t.getMonth()+1)}/${String(t.getFullYear()).slice(2)}   ${i(t.getHours())}:${i(t.getMinutes())}`,40,29);
    g.activeTexture(g.TEXTURE4);g.texImage2D(g.TEXTURE_2D,0,g.R8,g.RED,g.UNSIGNED_BYTE,c);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);
    g.uniform1f(this.u('uDamgaBoy'),this.o.damga?2048/56*.80*.4985:0);this.damgali=1;
  }
  isit(px,py,guc=1){const p=this.isin(px,py);if(p[2]>0)this.el.push([p[0],p[1],guc])}
  adimla(dt){
    this.t+=dt;const{NX,NY,NR,T,Y,h,M,B,o}=this;
    if(this.kapi&&this.oturdu<90){ // harflerin ısısı: oturunca hesap durur
      const w=this.hk[2],dx=w/NX,k=.030/(dx*dx),alt=Math.max(1,Math.ceil(dt*k/.45)),ds=dt/alt;let fark=0;
      for(let a=0;a<alt;a++){
        for(let j=0;j<NY;j++){const q=j*NX,tb=Math.floor(this.hk[1]+(j+.5)/o.SR+.5),gec=.1+.6*(Math.abs(Math.sin(tb*12.9898)*43758.5453)%1);
          for(let i=0;i<NX;i++){const n=q+i,t=T[n],l=i?T[n-1]:t,r=i<NX-1?T[n+1]:t;let v=t+ds*k*(l+r-2*t);const m=M[n];
            if(m>.01){const x=i/NX,ac=Math.min(1,Math.max(0,(this.t-gec-x*1.4)*.85)),he=(o.T0+(o.T1-o.T0)*x)*(o.kenar??.52)*(1+B[n]*(o.cek??1))*ac;if(he>t)v+=ds*5*m*(he-t);}
            v-=ds*t*.62;Y[n]=v<0?0:v;}
        }
        T.set(Y);
      }
      for(let n=0;n<T.length;n++){const he=Math.min(1,Math.max(0,(T[n]-.04)*1.55)),d=he-h[n];h[n]+=d*Math.min(1,dt*(d>0?7:.22));if(d>.004||d<-.02)fark++;this.D[n*2]=T[n];this.D[n*2+1]=h[n];}
      this.oturdu=fark>20?0:this.oturdu+1;this.kirli=this.halekirli=1;
    }
    const{PX,P,Q,ph,E}=this;if(this.el.length)this.izli=1; // elin izi: boru başına tek sıra, ısı boru boyunca yürür
    if(this.izli){
      const w=this.gk[2],dx=w/PX,k=.55/(dx*dx),alt=Math.max(1,Math.ceil(dt*k/.45)),ds=dt/alt;let en=0;
      for(let a=0;a<alt;a++){
        for(let j=0;j<NR;j++)for(let i=0,q=j*PX;i<PX;i++){const n=q+i,t=P[n],l=i?P[n-1]:t,r=i<PX-1?P[n+1]:t;let v=t+ds*k*(l+r-2*t);v-=ds*t*(.30+.50*t*t*t);Q[n]=v<0?0:v;}
        for(const[ex,ey,guc]of this.el){const jj=ey-this.gk[1]-.5;for(let j=Math.max(1,Math.floor(jj-2));j<=Math.min(NR-1,jj+2);j++){const v=Math.exp(-(((j-jj)/.72)**2)),ii=(ex-this.gk[0])/w*PX,g=1.5/dx;
          for(let i=Math.max(0,Math.floor(ii-g*3));i<Math.min(PX,ii+g*3);i++){const n=j*PX+i,q=v*Math.exp(-(((i-ii)/g)**2))*guc;if(Q[n]<1.12)Q[n]+=ds*11*q*(1.15-Q[n]);}}}
        P.set(Q);
      }
      this.el.length=0;for(let n=0;n<P.length;n++){const he=Math.min(1,Math.max(0,(P[n]-.06)*1.55)),d=he-ph[n];ph[n]+=d*Math.min(1,dt*(d>0?7:.20));E[n*2]=P[n];E[n*2+1]=ph[n];if(ph[n]>en)en=ph[n];}
      if(en<.02){P.fill(0);ph.fill(0);E.fill(0);this.izli=0}this.halekirli=this.izkirli=1;
    }
    if(this.halekirli)this.hale();
  }
  hale(){
    const{GX,GY,G,PX,NX,NY,NR,T,P}=this,[gx,gy,gw,gh]=this.gk,[hx,hy,hw,hh]=this.hk;
    for(let j=0;j<GY;j++){const y=gy+(j+.5)/GY*gh,hj=Math.floor((y-hy)/hh*NY),pj=Math.min(NR-1,Math.floor((j+.5)/2));for(let i=0;i<GX;i++){const x=gx+(i+.5)/GX*gw,hi=Math.floor((x-hx)/hw*NX);
      const a=hj>=0&&hj<NY&&hi>=0&&hi<NX?T[hj*NX+hi]:0,q=P[pj*PX+Math.floor((i+.5)*PX/GX)],e=kor(Math.max(a,q)),n=(j*GX+i)*3;G[n]=e[0];G[n+1]=e[1];G[n+2]=e[2];}}
    const yay=(n,ad,m,adm,k)=>{for(let q=0;q<m;q++)for(let c=0;c<3;c++){let o=q*adm+c,s=0;for(let i=0;i<n;i++,o+=ad){s+=(G[o]-s)*k;G[o]=s}o-=ad;for(let i=0;i<n;i++,o-=ad){s+=(G[o]-s)*k;G[o]=s}}};
    const bul=r=>{yay(GX,3,GY,GX*3,1-Math.exp(-gw/GX/r));yay(GY,GX*3,GX,3,1-Math.exp(-.5/r))};
    bul(1.0);const D=this.G2??=new Float32Array(G.length);if(D.length!==G.length)this.G2=new Float32Array(G.length);this.G2.set(G);bul(4.5);for(let n=0;n<G.length;n++)G[n]=G[n]*(this.o.genis??.5)+this.G2[n]*(this.o.dar??.8);this.haleyukle=1;this.halekirli=0;
  }
  ciz(){
    const g=this.g,o=this.o,f=(b,i,w,h,bi,v)=>{g.activeTexture(g.TEXTURE0+b);g.texImage2D(g.TEXTURE_2D,0,i,w,h,0,bi,g.FLOAT,v)};
    if(this.kirli)f(0,g.RG16F,this.NX,this.NY,g.RG,this.D);if(this.izkirli||this.kirli)f(1,g.RG16F,this.PX,this.NR,g.RG,this.E);if(this.haleyukle)f(2,g.RGB16F,this.GX,this.GY,g.RGB,this.G);this.kirli=this.izkirli=this.haleyukle=0;
    const K=this.K,[a,b]=this.kay;g.uniform3f(this.u('uGoz'),this.C[0]+K[0]*a+K[3]*b,this.C[1]+K[1]*a+K[4]*b,this.C[2]+K[2]*a+K[5]*b);
    g.uniform2f(this.u('uDon'),this.don[0],this.don[1]);g.uniform1f(this.u('uIsik'),o.isik);g.uniform1f(this.u('uTon'),o.ton);g.uniform1f(this.u('uSac'),o.sac);g.uniform1f(this.u('uPus'),o.pus);g.uniform1f(this.u('uTek'),o.SR===1?1:0);g.uniform1f(this.u('uDEs'),o.dEs??.94);g.uniform1f(this.u('uPara'),o.para??.011);g.uniform1f(this.u('uYan'),o.yan??.42);g.uniform2f(this.u('uOrta'),this.B0.en*.55,this.B0.ust*.5);g.uniform3f(this.u('uSayfa'),1,1,1);g.uniform1f(this.u('uPul'),o.pul??.05);g.uniform1f(this.u('uKen'),o.ken??.22);g.uniform1f(this.u('uZaman'),this.t);
    g.drawArrays(g.TRIANGLES,0,3);
  }
}

/* ---------- boru: düz, bükülü, sarmal ---------- */
const BAS=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
`;
const KV=BAS+`layout(location=0) in vec4 aH;uniform sampler2D uC;uniform mat4 uPV;uniform float uA;uniform int uMod;uniform vec3 uGun;uniform vec2 uAlan;
out vec3 vP,vN,vT,vB;out vec4 vD,vK;
void main(){ivec2 q=ivec2(int(aH.x),gl_InstanceID*4);vec4 P=texelFetch(uC,q,0),N=texelFetch(uC,q+ivec2(0,1),0),B=texelFetch(uC,q+ivec2(0,2),0);
 vec3 T=cross(N.xyz,B.xyz),d=N.xyz*cos(aH.w)+B.xyz*sin(aH.w),p=P.xyz+d*uA*aH.y;
 vP=p;vT=T;vN=aH.z<.5?d:aH.z<1.5?-T:aH.z<2.5?-d:T;vD=vec4(P.w,N.w,aH.z,B.w);vK=texelFetch(uC,q+ivec2(0,3),0);vB=N.xyz*cos(vK.x)+B.xyz*sin(vK.x);
 if(uMod==0)gl_Position=uPV*vec4(p,1.);
 else{vec2 y=uMod==1?p.xy-uGun.xy*(p.z/uGun.z):p.xy;gl_Position=vec4(y/uAlan,0.,1.);}}`;
const KF=BAS+`in vec3 vP,vN,vT,vB;in vec4 vD,vK;out vec4 o;
uniform sampler2D uCevre,uGolge;uniform vec3 uGoz;uniform mat4 uPV;uniform mat3 uEnv;uniform vec2 uAlan;uniform float uTon,uSac,uIsik,uIc;uniform vec3 uEk,uEy;uniform float uA;
#KOR#
vec3 ornek(vec3 d,float l){d=uEnv*d;float az=atan(d.x,d.z),el=asin(clamp(d.y,-1.,1.));vec3 e=textureLod(uCevre,vec2(az/3.14159+.5,.5-el/3.14159),l).rgb;return e*e*8.*uIsik;}
vec4 golge(vec2 p){return texture(uGolge,p/uAlan*.5+.5);}
vec3 bak(vec3 p,vec3 r,float l){
 vec3 g=ornek(r,l);if(r.z<.02){float t=p.z/max(-r.z,.02);vec4 s=golge(p.xy+r.xy*t);vec3 z=vec3(1.05)*(1.-.86*max(s.r*.8,s.g));z=mix(z,vec3(1.,.42,.12)*1.3,s.b*.75);g=mix(g,z,smoothstep(.02,-.10,r.z));}return g;}
vec3 renk(vec3 p,vec3 n,vec3 r,float l,vec3 b,vec3 c,vec3 K){
 vec2 P=uA*vec2(dot(n,b),dot(n,c)),R=vec2(dot(r,b),dot(r,c));float q=max(dot(R,R),1e-4),g=R.x>0.?1.:-1.,f=R.x>0.?vK.z:vK.w;vec3 L=bak(p,r,l);
 vec2 m=P-vec2(g*vK.y,0.);float B=dot(m,R),D=B*B-q*(dot(m,m)-uA*uA);
 if(D>0.&&f>.01){float t=(-B-sqrt(D))/q;if(t>0.){vec2 k=(m+t*R)/uA;vec3 y=b*k.x+c*k.y,s=reflect(r,y);float geri=smoothstep(.15,.85,-g*dot(s,b));
  L=mix(L,bak(p+r*t,s,l+1.2)*vec3(.60,.60,.61)*(1.-.72*geri)+K*.55,f*smoothstep(0.,.10*q*uA*uA,D));}}
 return L;}
void main(){
 vec3 n=normalize(vN),v=normalize(vP-uGoz),T=normalize(vT),b=normalize(vB-T*dot(vB,T)),k3=cross(T,b);
 float kap=step(.5,vD.z),ic=step(1.5,vD.z)*step(vD.z,2.5),sic=vD.x,tv=vD.y;vec3 K=kor(sic);
 vec3 y=cross(T,n);float dl=.13;vec3 r=reflect(v,n),L;
 if(kap>.5)L=bak(vP,r,2.4);
 else L=renk(vP,n,r,1.2,b,k3,K)*.44+(renk(vP,n,reflect(v,normalize(n+y*dl)),1.5,b,k3,K)+renk(vP,n,reflect(v,normalize(n-y*dl)),1.5,b,k3,K))*.28;
 float c=clamp(-dot(n,v),0.,1.),fr=pow(1.-c,5.),yn=dot(n,b),A=1.-.8*smoothstep(.35,1.,abs(yn))*(yn>0.?vK.z:vK.w)*(1.-kap);
 vec3 cel=mix(vec3(.72,.72,.73),vec3(1.),fr);L*=cel;L+=bak(vP,n,6.)*.07*A;
 L*=1.-.88*ic;L=mix(L,L*.8,kap*(1.-ic));
 vec3 mn=menevis(tv);L*=mix(vec3(1),mn,smoothstep(.02,.2,tv));
 L=L*mix(vec3(1.),vec3(.16,.05,.03),smoothstep(.36,.62,sic))+K*(.50+.50*c*c)*(.72+.28*A)*(1.-.5*ic);
 // sarmalin ici: alev isigi yalniz ice bakan yuzeyde
 vec3 e=vP-uEk;float x=dot(e,uEy);vec3 rad=e-uEy*x;float iy=clamp(-dot(n,normalize(rad)),0.,1.);
 L+=uIc*vec3(2.3,.62,.07)*pow(iy,1.5)*smoothstep(3.,.1,abs(x))*(.30+.70*A);
 vec3 q=1.-exp(-L*uTon);q=pow(q,vec3(1./2.2));q=mix(q,q*q*(3.-2.*q),uSac);
 o=vec4(q,1.);}`;
const SF=BAS+`in vec3 vP,vN,vT;in vec4 vD;out vec4 o;uniform int uMod;
#KOR#
void main(){if(uMod==1)o=vec4(1.,0,0,1.);else if(uMod==2)o=vec4(0.,exp(-max(vP.z-.02,0.)*2.1),smoothstep(.35,1.,vD.x)*exp(-vP.z*.7),1.);else o=vec4(1);}`;
const DV=BAS+`out vec2 vU;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;vU=p;gl_Position=vec4(p*2.-1.,0,1);}`;
const BF=BAS+`in vec2 vU;out vec4 o;uniform sampler2D uG;uniform vec2 uY;uniform vec3 uR;
void main(){vec3 c=vec3(0);float w=0.;for(int i=-6;i<=6;i++){float k=exp(-float(i*i)*.09);vec2 d=uY*float(i);c+=k*vec3(texture(uG,vU+d*uR.r).r,texture(uG,vU+d*uR.g).g,texture(uG,vU+d*uR.b).b);w+=k;}o=vec4(c/w,1.);}`;
const ZV=BAS+`uniform mat4 uPV;uniform vec2 uAlan;out vec2 vX;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;vX=p;gl_Position=uPV*vec4(p*uAlan,0.,1.);}`;
const ZF=BAS+`in vec2 vX;out vec4 o;uniform sampler2D uGolge;uniform float uKoyu,uGol;
void main(){vec4 s=texture(uGolge,vX*.5+.5);float k=smoothstep(1.,.80,max(abs(vX.x),abs(vX.y)));float g=clamp(1.-(1.-uGol*s.r)*(1.-.62*s.g*s.g),0.,1.)*k*uKoyu,w=clamp(s.b*.66,0.,1.)*k;
 vec3 sc=vec3(1.,.50,.20);float A=1.-(1.-w)*(1.-g);o=vec4(mix(vec3(.10,.12,.16)*g,sc*w*(1.-g)+vec3(.10,.12,.16)*g,1.),A);}`;
const mul=(a,b)=>{const r=new Float32Array(16);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+j]*b[i*4+k];r[i*4+j]=s}return r};
const cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nr=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l)};
const mq=(T,N,B)=>{const m=[T[0],N[0],B[0],T[1],N[1],B[1],T[2],N[2],B[2]],t=m[0]+m[4]+m[8];let q; // satir sirali 3x3 -> kuaterniyon
 if(t>0){const s=Math.sqrt(t+1)*2;q=[(m[7]-m[5])/s,(m[2]-m[6])/s,(m[3]-m[1])/s,s/4]}
 else if(m[0]>m[4]&&m[0]>m[8]){const s=Math.sqrt(1+m[0]-m[4]-m[8])*2;q=[s/4,(m[1]+m[3])/s,(m[2]+m[6])/s,(m[7]-m[5])/s]}
 else if(m[4]>m[8]){const s=Math.sqrt(1+m[4]-m[0]-m[8])*2;q=[(m[1]+m[3])/s,s/4,(m[5]+m[7])/s,(m[2]-m[6])/s]}
 else{const s=Math.sqrt(1+m[8]-m[0]-m[4])*2;q=[(m[2]+m[6])/s,(m[5]+m[7])/s,s/4,(m[3]-m[1])/s]}return q};
const slerp=(a,b,t)=>{let d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];if(d<0){b=b.map(v=>-v);d=-d}if(d>.9995)return nr(a.map((v,i)=>v+(b[i]-v)*t));const o=Math.acos(d),s=Math.sin(o);return a.map((v,i)=>(v*Math.sin((1-t)*o)+b[i]*Math.sin(t*o))/s)};
const qm=q=>{const[x,y,z,w]=q;return[[1-2*(y*y+z*z),2*(x*y+z*w),2*(x*z-y*w)],[2*(x*y-z*w),1-2*(x*x+z*z),2*(y*z+x*w)],[2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y)]]};
class Boru{
 constructor(cv,o){this.cv=cv;this.o={n:7,seg:300,yan:20,a:.155,L:18.9,fov:.40,dpr:2,ton:1.3,sac:.30,isik:.62,koyu:1,env:.95,alan:[9,7],ara:.39,kad:[[-.34,.78,13.2,-.35,.1,.1],[-.26,.62,17.2,.1,0,.1],[-.30,.80,14.6,.05,.1,1.25]],...o};this.m=0;this.t=0;this.bk=[0,0]}
 prog(v,f){const g=this.g,p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){const h=g.createShader(t);g.shaderSource(h,s.replace('#KOR#',ISI));g.compileShader(h);g.attachShader(p,h)}g.linkProgram(p);return p}
 adlar(p){const g=this.g;p.u={};for(let i=0,n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);i<n;i++){const a=g.getActiveUniform(p,i).name;p.u[a]=g.getUniformLocation(p,a)}}
 dok(w,h,i,f,t,s){const g=this.g,x=g.createTexture();g.bindTexture(g.TEXTURE_2D,x);g.texImage2D(g.TEXTURE_2D,0,i,w,h,0,f,t,null);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,s);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,s);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);return x}
 async kur(){const g=this.g=this.cv.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true,powerPreference:'high-performance'});if(!g)throw Error('webgl2 yok');const o=this.o,{n,seg,yan}=o;
  this.pB=this.prog(KV,KF);this.pS=this.prog(KV,SF);this.pU=this.prog(DV,BF);this.pZ=this.prog(ZV,ZF);const hep=[this.pB,this.pS,this.pU,this.pZ];await baglandi(g,hep);hep.forEach(p=>this.adlar(p));
  const H=[],di=.80,ic=9; // halkalar: ic duvar, alin, dis yuzey, alin, ic duvar
  const hal=[[ic,di,2],[0,di,2],[0,di,1],[0,1,1]];for(let i=0;i<=seg;i++)hal.push([i,1,0]);hal.push([seg,1,3],[seg,di,3],[seg,di,2],[seg-ic,di,2]);
  for(const[a,b,c]of hal)for(let j=0;j<=yan;j++)H.push(a,b,c,j/yan*2*Math.PI);
  const I=[],kop=new Set([1,3,4+seg,6+seg]);for(let i=0;i<hal.length-1;i++){if(kop.has(i))continue;for(let j=0;j<yan;j++){const p=i*(yan+1)+j,q=p+yan+1;I.push(p,q,p+1,p+1,q,q+1)}}
  this.ni=I.length;this.va=g.createVertexArray();g.bindVertexArray(this.va);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(H),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,4,g.FLOAT,false,0,0);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(I),g.STATIC_DRAW);g.bindVertexArray(null);this.bos=g.createVertexArray();
  this.C=new Float32Array((seg+1)*n*4*4);this.tC=this.dok(seg+1,n*4,g.RGBA32F,g.RGBA,g.FLOAT,g.NEAREST);
  this.tE=this.dok(1,1,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,g.LINEAR);g.texImage2D(g.TEXTURE_2D,0,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,o.cevre);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.MIRRORED_REPEAT);
  const G=this.G=384;this.fS=[0,1].map(()=>{const t=this.dok(G,G,g.RGBA8,g.RGBA,g.UNSIGNED_BYTE,g.LINEAR),f=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);return{t,f}})}
 boy(gen,yuk){const o=this.o,d=Math.min(devicePixelRatio||1,o.dpr),w=Math.round(gen*d),h=Math.round(yuk*d);if(!w||!h||w===this.W&&h===this.H)return;this.W=this.cv.width=w;this.H=this.cv.height=h;this.kamera()}
 kamera(){const o=this.o,m=Math.min(2,Math.max(0,this.m)),i=m<1?0:1,gm=ss(0,1,m-i),A=o.kad[i],Z=o.kad[i+1],K=A.map((v,j)=>v+(Z[j]-v)*gm),[y0,e0,u0,ox,oy,oz]=K,en=this.W/this.H,y=y0+this.bk[0],e=e0+this.bk[1],k=Math.max(1,(o.enaz??.95)/en),u=u0*k,O=[ox,oy,oz];const dir=[Math.sin(y)*Math.sin(e),-Math.cos(y)*Math.sin(e),Math.cos(e)];
  const E=this.goz=O.map((v,i)=>v+dir[i]*u),z=dir,x=nr(cr([0,1e-3,1],z)),Y=cr(z,x),V=new Float32Array([x[0],Y[0],z[0],0,x[1],Y[1],z[1],0,x[2],Y[2],z[2],0,-(x[0]*E[0]+x[1]*E[1]+x[2]*E[2]),-(Y[0]*E[0]+Y[1]*E[1]+Y[2]*E[2]),-(z[0]*E[0]+z[1]*E[1]+z[2]*E[2]),1]);
  const f=1/Math.tan(o.fov/2),n=u-9,s=u+14;this.yf=[Math.max(1,n),s];const[N,F]=this.yf;this.PV=mul(new Float32Array([f/en,0,0,0,0,f,0,0,0,0,(F+N)/(N-F),-1,o.kx??0,o.ky??0,2*F*N/(N-F),0]),V);
  const c=Math.cos(o.env),q=Math.sin(o.env);this.E=new Float32Array([1,0,0,0,c,-q,0,q,c])} // sutun sirali: harita y'si sayfanin yukarisiyla yukari arasinda
 hal(k,i){ // i: 0 duz, 1 bukulu, 2 sarmal -> orta nokta, cerceve
  const o=this.o,{a,L,n}=o,B=[0,0,-1];
  if(i===0){const th=o.duzAci??-.10,c=Math.cos(th),s=Math.sin(th),T=[c,s,0],N=[s,-c,0],y=(k-(n-1)/2)*(o.duzAra??.44),x=(o.duzX??-2.7)+[.0,.55,.16,.72,-.12,.4,.1][k]+L/2;return{p:[x*c-y*s,x*s+y*c,a],T,N,B}}
  if(i===1){const r=.40+o.ara*k;return{p:[(o.uX??.35)-r,0,a],T:[0,1,0],N:[1,0,0],B,r}}
  const P=2*a*1.05,c=P/2/Math.PI,D=L/4/Math.PI,R=Math.sqrt(D*D-c*c),ro=o.sarAci??.62,C=Math.cos(ro),S=Math.sin(ro),x=(2*k+1-n)*P,dn=v=>[v[0]*C-v[1]*S,v[0]*S+v[1]*C,v[2]];
  const T=nr(dn([c,R,0])),N=[0,0,1];this.sar={R,c,ka:R/(D*D),ta:c/(D*D),ek:[(o.sarX??0),(o.sarY??0),R+a],ey:dn([1,0,0])};const m=dn([x,0,0]);return{p:[m[0]+(o.sarX??0),m[1]+(o.sarY??0),a],T,N,B:cr(T,N)}}
 yuru(){const o=this.o,{n,seg,L,a}=o,ds=L/seg,C=this.C,S=seg+1,h=seg/2;
  for(let k=0;k<n;k++){const g=o.gec??.05,u=Math.min(2,Math.max(0,this.m)),i=u<1?0:1,f=u-i,mk=ss(0,1,Math.min(1,Math.max(0,(f*(1+g*(n-1))-g*(i?k:n-1-k))))),A=this.hal(k,i),Z=this.hal(k,i+1),U=this.hal(k,1);
   const p=A.p.map((v,j)=>v+(Z.p[j]-v)*mk),q=slerp(mq(A.T,A.N,A.B),mq(Z.T,Z.N,Z.B),mk),[T0,N0,B0]=(m=>[[m[0][0],m[0][1],m[0][2]],[m[1][0],m[1][1],m[1][2]],[m[2][0],m[2][1],m[2][2]]])(qm(q));
   const wU=i?1-mk:mk,wS=i?mk:0,Lb=Math.PI*U.r,k0=1/U.r,e=Math.min(.35,Lb*.3),sr=this.sar||(this.hal(0,2),this.sar);
   const kap=s=>{const x=Math.abs(s);return wU*k0*(1-ss(Lb/2-e,Lb/2+e,x))+wS*sr.ka},tau=wS*sr.ta;
   for(const yo of[1,-1]){let P=p.slice(),T=T0.slice(),N=N0.slice(),B=B0.slice();
    for(let j=0;j<=h;j++){const s=yo*j*ds,x=h+yo*j,b=(k*4*S+x)*4;C[b]=P[0];C[b+1]=P[1];C[b+2]=P[2];C[b+S*4]=N[0];C[b+S*4+1]=N[1];C[b+S*4+2]=N[2];C[b+S*8]=B[0];C[b+S*8+1]=B[1];C[b+S*8+2]=B[2];
     const isi=this.isi(k,s,wU,wS);C[b+3]=isi[0];C[b+S*4+3]=isi[1];C[b+S*8+3]=s;
     {const X=(2*k+1-n)+s/L*2,z=Math.abs(2*mk-1),v=.25+.75*z*z,e=b+S*12,w=wS;C[e]=w*1.5708;C[e+1]=(i?.0:(1-mk)*(o.duzAra??.44))+wU*o.ara+w*2*a*1.05;C[e+2]=v*((1-w)*(k>0)+w*ss(n+.05,n-.9,X+1.));C[e+3]=v*((1-w)*(k<n-1)+w*ss(-n-.05,-n+.9,X-1.))}
     const kk=kap(s+yo*ds/2),w=Math.hypot(kk,tau)*ds*yo,ax=w?nr([0,1,2].map(d=>tau*T[d]+kk*B[d])):B,c=Math.cos(w),z=Math.sin(w),don=v=>{const d=ax[0]*v[0]+ax[1]*v[1]+ax[2]*v[2],r=cr(ax,v);return[v[0]*c+r[0]*z+ax[0]*d*(1-c),v[1]*c+r[1]*z+ax[1]*d*(1-c),v[2]*c+r[2]*z+ax[2]*d*(1-c)]};
     const T2=don(T);for(let d=0;d<3;d++)P[d]+=(T[d]+T2[d])*.5*ds*yo;T=T2;N=don(N);B=don(B)}}}}
 isi(k,s,wU,wS){ // kıvrım kızgın, uçlar çelik: arada tav renkleri
  const o=this.o,n=o.n-1,f=(this.guc??0)*wU*wU,x=Math.max(0,Math.abs(s)-Math.PI*(.40+o.ara*k)/2),h=(o.sicak??2.5)+[.5,-.1,.7,.1,.6,-.2,.3][k]+(s>0?.35:0),y=1-ss(h,h+(o.gecis??3.4),x),
  T=f*y*(.86-.25*k/n+.018*Math.sin(this.t*1.3+k*.9+s*.5));return[T,Math.min(1,T/.50)]}
 ciz(){const g=this.g,o=this.o,sw=ss(1.2,2,this.m);this.kamera();this.yuru();g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,this.tC);g.texSubImage2D(g.TEXTURE_2D,0,0,0,o.seg+1,o.n*4,g.RGBA,g.FLOAT,this.C);
  const bas=(p,m)=>{g.useProgram(p);g.uniform1i(p.u.uC,0);if(p.u.uMod)g.uniform1i(p.u.uMod,m);g.uniformMatrix4fv(p.u.uPV,false,this.PV);g.uniform1f(p.u.uA,o.a);if(p.u.uGun)g.uniform3f(p.u.uGun,o.gun?.[0]??-.42,o.gun?.[1]??.50,1);if(p.u.uAlan)g.uniform2f(p.u.uAlan,...o.alan)},top=()=>{g.bindVertexArray(this.va);g.drawElementsInstanced(g.TRIANGLES,this.ni,g.UNSIGNED_SHORT,0,o.n)};
  // golge
  g.disable(g.DEPTH_TEST);g.bindFramebuffer(g.FRAMEBUFFER,this.fS[0].f);g.viewport(0,0,this.G,this.G);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.enable(g.BLEND);g.blendEquation(g.MAX);
  g.colorMask(true,false,false,true);bas(this.pS,1);top();g.colorMask(false,true,true,true);bas(this.pS,2);top();g.colorMask(true,true,true,true);g.disable(g.BLEND);g.blendEquation(g.FUNC_ADD);
  g.useProgram(this.pU);g.bindVertexArray(this.bos);g.uniform1i(this.pU.u.uG,1);g.activeTexture(g.TEXTURE1);const yu=(a,b,x,y)=>{g.bindFramebuffer(g.FRAMEBUFFER,this.fS[b].f);g.bindTexture(g.TEXTURE_2D,this.fS[a].t);g.uniform2f(this.pU.u.uY,x/this.G,y/this.G);g.drawArrays(g.TRIANGLES,0,3)};g.uniform3f(this.pU.u.uR,1.5+2.4*sw,.62,2.4);yu(0,1,1,0);yu(1,0,0,1);g.uniform3f(this.pU.u.uR,1.1+2.2*sw,.3,2.2);yu(0,1,1,0);yu(1,0,0,1);
  // goruntu
  g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,this.W,this.H);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);
  g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,this.fS[0].t);g.activeTexture(g.TEXTURE2);g.bindTexture(g.TEXTURE_2D,this.tE);
  g.disable(g.DEPTH_TEST);g.useProgram(this.pZ);g.bindVertexArray(this.bos);g.uniformMatrix4fv(this.pZ.u.uPV,false,this.PV);g.uniform2f(this.pZ.u.uAlan,...o.alan);g.uniform1i(this.pZ.u.uGolge,1);g.uniform1f(this.pZ.u.uKoyu,o.koyu);g.uniform1f(this.pZ.u.uGol,.40-.12*sw);g.drawArrays(g.TRIANGLE_STRIP,0,4);
  g.enable(g.DEPTH_TEST);const p=this.pB;bas(p,0);g.uniform1i(p.u.uCevre,2);g.uniform1i(p.u.uGolge,1);g.uniform3f(p.u.uGoz,...this.goz);g.uniformMatrix3fv(p.u.uEnv,false,this.E);g.uniform1f(p.u.uTon,o.ton);g.uniform1f(p.u.uSac,o.sac);g.uniform1f(p.u.uIsik,o.isik);
  const s=this.sar,w=ss(1.35,2,this.m);g.uniform3f(p.u.uEk,...s.ek);g.uniform3f(p.u.uEy,...s.ey);g.uniform1f(p.u.uIc,w*(o.alev??1));top();g.bindVertexArray(null)}
}

/* ---------- oynatıcı: yalnız görünürken çizer, koparsa yeniden kurar ---------- */
const HARF=[{"d":"M0.2499 0.9562C0.2423 0.9873 0.2306 1.0005 0.1998 1.0005L0.0411 1.0005C0.0104 1.0005 0.0000 0.9873 0.0076 0.9562L0.2150 0.0454C0.2226 0.0149 0.2375 0.0011 0.2683 0.0011L0.4269 0.0011C0.4577 0.0011 0.4653 0.0149 0.4573 0.0454ZM0.2499 0.9562","x0":0.0,"x1":0.4653,"y1":1.0005},{"d":"M1.0391 0.2735L1.0402 0.2645C1.0464 0.2044 1.0077 0.1809 0.9430 0.1809C0.8756 0.1809 0.8245 0.2058 0.8082 0.2735L0.8054 0.2880L0.8048 0.2970C0.8006 0.3350 0.8245 0.3454 0.8383 0.3513L1.0664 0.4349C1.1584 0.4688 1.2123 0.5421 1.2026 0.6334C1.2016 0.6434 1.1992 0.6538 1.1957 0.6700L1.1760 0.7609C1.1480 0.8874 1.0409 1.0122 0.7615 1.0122C0.5102 1.0122 0.4248 0.9037 0.4369 0.7858C0.4376 0.7789 0.4387 0.7699 0.4439 0.7492L0.4632 0.6624C0.4694 0.6320 0.4853 0.6185 0.5161 0.6185L0.6692 0.6185C0.7004 0.6185 0.7073 0.6347 0.6997 0.6624L0.6869 0.7170C0.6845 0.7274 0.6834 0.7347 0.6824 0.7433C0.6765 0.8007 0.7259 0.8211 0.7965 0.8211C0.8684 0.8211 0.9271 0.7962 0.9441 0.7284L0.9493 0.7098C0.9520 0.6990 0.9527 0.6935 0.9527 0.6918C0.9575 0.6448 0.8912 0.6185 0.8476 0.6012L0.6544 0.5214C0.5980 0.4999 0.5489 0.4349 0.5576 0.3513C0.5586 0.3423 0.5614 0.3292 0.5645 0.3143L0.5811 0.2410C0.6088 0.1148 0.7028 -0.0103 0.9779 -0.0103C1.2248 -0.0103 1.3001 0.0982 1.2884 0.2116C1.2877 0.2175 1.2873 0.2237 1.2839 0.2410L1.2721 0.2953C1.2659 0.3261 1.2500 0.3395 1.2189 0.3395L1.0661 0.3395C1.0381 0.3395 1.0291 0.3292 1.0353 0.2953ZM1.0391 0.2735","x0":0.4248,"x1":1.3001,"y1":1.0122},{"d":"M1.5144 0.9562C1.5065 0.9873 1.4951 1.0005 1.4640 1.0005L1.3053 1.0005C1.2745 1.0005 1.2642 0.9873 1.2718 0.9562L1.4792 0.0454C1.4868 0.0149 1.5017 0.0011 1.5324 0.0011L1.6911 0.0011C1.7222 0.0011 1.7295 0.0149 1.7219 0.0454ZM1.5144 0.9562","x0":1.2642,"x1":1.7295,"y1":1.0005},{"d":"M2.2421 -0.0103C1.9673 -0.0103 1.8733 0.1148 1.8453 0.2410L1.8287 0.3143C1.8256 0.3292 1.8231 0.3423 1.8221 0.3513C1.8131 0.4349 1.8622 0.4999 1.9189 0.5214L2.1118 0.6012C2.1554 0.6185 2.2217 0.6448 2.2169 0.6918C2.2165 0.6935 2.2162 0.6990 2.2138 0.7098L2.2082 0.7284C2.1913 0.7962 2.1329 0.8211 2.0606 0.8211C1.9901 0.8211 1.9410 0.8007 1.9469 0.7433C1.9476 0.7347 1.9486 0.7274 1.9511 0.7170L1.9642 0.6624C1.9714 0.6347 1.9645 0.6185 1.9334 0.6185L1.7806 0.6185C1.7499 0.6185 1.7336 0.6320 1.7274 0.6624L1.7084 0.7492C1.7028 0.7699 1.7022 0.7789 1.7015 0.7858C1.6904 0.8888 1.7526 0.9829 1.9355 1.0064L1.9811 1.0074L1.9521 1.0620C1.9400 1.0859 1.9493 1.0980 1.9752 1.0980L2.0447 1.0980L2.0527 1.1059L2.0430 1.1156L1.9566 1.1156C1.9376 1.1156 1.9289 1.1218 1.9244 1.1405L1.9196 1.1592C1.9154 1.1754 1.9213 1.1847 1.9410 1.1847L2.0523 1.1847C2.1052 1.1847 2.1446 1.1557 2.1509 1.0969C2.1550 1.0575 2.1322 1.0319 2.0873 1.0319L2.0634 1.0319L2.0741 1.0091L2.0879 1.0095C2.3202 0.9932 2.4150 0.8771 2.4405 0.7609L2.4602 0.6700C2.4634 0.6538 2.4661 0.6434 2.4672 0.6334C2.4765 0.5421 2.4226 0.4688 2.3306 0.4349L2.1028 0.3513C2.0886 0.3454 2.0648 0.3350 2.0689 0.2970L2.0700 0.2880L2.0727 0.2735C2.0886 0.2058 2.1398 0.1809 2.2072 0.1809C2.2722 0.1809 2.3106 0.2044 2.3043 0.2645L2.3037 0.2735L2.2998 0.2953C2.2933 0.3292 2.3026 0.3395 2.3306 0.3395L2.4834 0.3395C2.5142 0.3395 2.5301 0.3261 2.5363 0.2953L2.5481 0.2410C2.5515 0.2237 2.5519 0.2175 2.5525 0.2116C2.5643 0.0982 2.4893 -0.0103 2.2421 -0.0103","x0":1.6904,"x1":2.5643,"y1":1.1847},{"d":"M3.1596 0.0011C3.1907 0.0011 3.2024 0.0163 3.2035 0.0457L3.2622 0.9562C3.2636 0.9842 3.2515 1.0008 3.2208 1.0008L3.0607 1.0008C3.0296 1.0008 3.0196 0.9842 3.0182 0.9562L3.0123 0.8155L2.7683 0.8155L2.6977 0.9562C2.6846 0.9842 2.6680 1.0008 2.6372 1.0008L2.4858 1.0008C2.4564 1.0008 2.4492 0.9842 2.4637 0.9562L2.9359 0.0457C2.9525 0.0149 2.9701 0.0011 3.0009 0.0011ZM3.0012 0.5452C2.9981 0.4318 3.0244 0.2410 3.0244 0.2382C3.0206 0.2486 2.9480 0.4616 2.9055 0.5452L2.8650 0.6244L3.0030 0.6244ZM3.0012 0.5452","x0":2.4492,"x1":3.2636,"y1":1.0008},{"d":"M3.7386 0.3952L4.0048 0.3952L4.0843 0.0457C4.0919 0.0149 4.1064 0.0011 4.1372 0.0011L4.2958 0.0011C4.3269 0.0011 4.3342 0.0149 4.3266 0.0457L4.1192 0.9562C4.1116 0.9873 4.0998 1.0008 4.0691 1.0008L3.9104 1.0008C3.8793 1.0008 3.8693 0.9860 3.8769 0.9562L3.9605 0.5936L3.6943 0.5936L3.6103 0.9562C3.6031 0.9860 3.5913 1.0008 3.5602 1.0008L3.4015 1.0008C3.3708 1.0008 3.3604 0.9873 3.3680 0.9562L3.5754 0.0457C3.5830 0.0149 3.5979 0.0011 3.6287 0.0011L3.7873 0.0011C3.8181 0.0011 3.8257 0.0149 3.8181 0.0457ZM3.7386 0.3952","x0":3.3604,"x1":4.3342,"y1":1.0008}];
const AZ=matchMedia('(prefers-reduced-motion: reduce)').matches;
const resimler={},resim=u=>resimler[u]??=(async()=>{for(let n=0;;n++){try{const i=new Image();i.src=n?u+'?'+n:u;await i.decode();return i}
  catch(e){if(n>2){delete resimler[u];throw e}await new Promise(r=>setTimeout(r,500*(n+1)))}}})(); // bağlantı koparsa yeniden dener
// ekran kartına iki kare çizdirilip süresi ölçülür; ağır gelirse çözünürlük bir kez düşürülür
const olc=s=>{const g=s.g,p=new Uint8Array(4),oku=()=>g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);s.ciz();oku();const t=performance.now();s.ciz();oku();return performance.now()-t};
// is: { ekle, kur(cv,im) , boy(s), kare(s,dt,t) -> sonraki kareye bekleme (ms; 0 hemen, -1 dur) }
function oynat(kap,is){
  let s=null,cv=null,raf=0,son=0,bekle=0,gorunur=false,kuruluyor=false,kopma=0,bitti=false,zam=0;
  const olur=()=>gorunur&&!document.hidden&&!bitti;
  const uyan=()=>{if(bekle)bekle=0;if(!s)basla();else if(!raf&&olur())raf=requestAnimationFrame(don)};
  function don(t){raf=0;if(!s||!olur())return;const g=t-son;
    if(g<(bekle||13)-3){raf=requestAnimationFrame(don);return}
    son=t;bekle=is.kare(s,Math.min(.05,g/1000),t)||0;kap.classList.add('canli');
    if(bekle>=0)raf=requestAnimationFrame(don)}
  function koptu(){if(!s&&!kuruluyor)return;s=null;kap.classList.remove('canli');if(is.ekle!==false)cv.remove();cancelAnimationFrame(raf);raf=0;kopma++;setTimeout(basla,260*kopma);setTimeout(()=>{kopma=0},45000)}
  async function basla(){if(s||kuruluyor||!olur()||kopma>5)return;kuruluyor=true;
    const c=cv=document.createElement('canvas');c.setAttribute('aria-hidden','true');if(is.ekle!==false)kap.append(c);
    c.addEventListener('webglcontextlost',e=>{e.preventDefault();if(c===cv)koptu()});
    try{const im=await resim(kap.closest('[data-src]').dataset.src),y=await is.kur(c,im);is.boy(y);const ms=olc(y);if(ms>12){y.o.dpr=Math.max(.7,Math.min(devicePixelRatio||1,y.o.dpr)*Math.sqrt(10/ms));is.boy(y)}
      kuruluyor=false;if(y.g.isContextLost())return koptu();s=kap.sahne=y;y.ms=ms;son=performance.now();uyan()}
    catch(e){kuruluyor=false;c.remove();if(!bitti){bitti=true;kap.classList.add('sabit');is.olmadi?.(e)}}}
  new IntersectionObserver(e=>{gorunur=e.at(-1).isIntersecting;if(gorunur)uyan()},{rootMargin:'12% 0px'}).observe(kap);
  document.addEventListener('visibilitychange',uyan);
  new ResizeObserver(()=>{clearTimeout(zam);zam=setTimeout(()=>{if(s){is.boy(s);uyan()}},140)}).observe(kap);
  return{uyan,yik(){bitti=true;s=null;cancelAnimationFrame(raf);raf=0;kap.classList.remove('canli');if(cv&&is.ekle!==false)cv.remove();cv?.getContext('webgl2')?.getExtension('WEBGL_lose_context')?.loseContext()}}}

/* ---------- açılış: ad çeliğin içinde ısınır ---------- */
function duvar(kap){
  let el=null,elz=0,hx=0,hy=0,kx=scrollY;
  const sec=()=>{const W=kap.clientWidth,H=kap.clientHeight,a=W/H;
    if(W<700)return{satir:[[0,1,2],[3,4,5]],N:11,hfov:40,aci:[20,4],alt:-4,taban:-.62,sol:-.86*Math.min(1,.98/a),sag:.90*Math.min(1,.98/a),yan:.45};
    const k=Math.min(.86,2.02/a);return{satir:[[0,1,2,3,4,5]],N:14,hfov:52,aci:[24,5],alt:-5,taban:-.5,sol:-.88*k,sag:.92*k,yan:.6}};
  const p=oynat(kap,{
    async kur(cv,cevre){const s=new Celik(cv,{...sec(),dpr:kap.clientWidth<700?2:1.5,orn:1,SR:1,isik:.78,kenar:.60,genis:.7,dar:1.1,T1:1.03,harf:HARF,cevre});await s.kur();s.kapi=1;s.t=-.35;return s},
    boy(s){Object.assign(s.o,sec());s.boyut()},
    kare(s,dt,t){
      const oyna=el&&t-elz<2600;if(oyna)s.isit(el[0],el[1]);
      const k=1-Math.exp(-dt*5),dx=hx+(scrollY-kx)*.0007,dy=hy;s.don[0]+=(dx-s.don[0])*k;s.don[1]+=(dy-s.don[1])*k;
      s.o.isik=.78-.16*ss(.1,2.4,s.t);s.adimla(dt);s.ciz();
      return oyna||s.oturdu<60||s.izli||Math.abs(dx-s.don[0])>.002?0:55},
    olmadi(){const k=kap.querySelectorAll('source[media*="reduced-motion"]');k.forEach(x=>{x.media=x.media.replace(/\(prefers-reduced-motion: reduce\)( and )?/,'')||'all'})}});
  const nok=(x,y)=>{const r=kap.getBoundingClientRect();el=[x-r.left,y-r.top];elz=performance.now();hx=(el[0]/r.width-.5)*.5;hy=(el[1]/r.height-.5)*-.12;p.uyan()};
  kap.addEventListener('pointermove',e=>{if(e.pointerType!=='touch')nok(e.clientX,e.clientY)});
  kap.addEventListener('pointerleave',()=>{el=null});
  for(const o of['touchstart','touchmove'])kap.addEventListener(o,e=>nok(e.touches[0].clientX,e.touches[0].clientY),{passive:true});
  for(const o of['touchend','touchcancel'])kap.addEventListener(o,()=>{el=null},{passive:true});
  addEventListener('scroll',p.uyan,{passive:true})}

/* ---------- üç marka: geniş ekranda kaydırmayla, dokunmatikte her markanın yerinde bir kez bükülür ---------- */
function borular(kok){
  const mars=[...kok.querySelectorAll('.marka')],mq=matchMedia('(min-width: 960px) and (min-height: 560px) and (hover: hover) and (pointer: fine)');let p=null;
  const yeni=async(cv,cevre)=>{const b=new Boru(cv,{cevre,dpr:2});await b.kur();b.guc=0;return b};
  function yapisik(){
    const kap=kok.querySelector('.sahne');let bx=0,by=0;kok.classList.add('yapis');
    const hedef=()=>{const v=innerHeight*.54,c=mars.map(a=>{const r=a.getBoundingClientRect();return(r.top+r.bottom)/2});if(v<=c[0])return 0;for(let i=0;i<c.length-1;i++)if(v<c[i+1])return i+ss(.16,.84,(v-c[i])/(c[i+1]-c[i]));return c.length-1};
    p=oynat(kap,{async kur(cv,im){const b=await yeni(cv,im);b.m=hedef();return b},boy(b){b.boy(kap.clientWidth,kap.clientHeight)},
      kare(b,dt){const h=hedef(),k=1-Math.exp(-dt*9),sicak=b.m>.68&&b.m<1.3?1:0;b.t+=dt;b.m+=(h-b.m)*k;if(Math.abs(h-b.m)<4e-4)b.m=h;b.guc+=(sicak-b.guc)*(1-Math.exp(-dt*(sicak?1.7:3.2)));
        b.bk[0]+=(bx-b.bk[0])*k*.5;b.bk[1]+=(by-b.bk[1])*k*.5;b.ciz();
        const oyna=b.m!==h||Math.abs(sicak-b.guc)>.01||Math.abs(bx-b.bk[0])+Math.abs(by-b.bk[1])>.0015;return oyna?0:sicak?55:-1},
      olmadi(){kok.classList.remove('yapis')}});
    kok.onpointermove=e=>{bx=(e.clientX/innerWidth-.5)*.16;by=(e.clientY/innerHeight-.5)*-.10;p.uyan()}}
  function yuvali(){
    const Y=mars.map((a,i)=>{const kap=a.querySelector('.mgor'),cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');kap.append(cv);const y={kap,cv,x:cv.getContext('2d'),i,f:i?0:1,guc:0,ilk:1};kap.onclick=()=>{if(i){y.f=0;y.guc=i===2?1:0;p.uyan()}};return y});
    let w=0,h=0;
    p=oynat(kok,{ekle:false,kur:yeni,boy(b){const r=Y[0].kap;w=r.clientWidth;h=r.clientHeight;b.boy(w,h);Y.forEach(y=>{y.cv.width=b.W;y.cv.height=b.H;y.ilk=1})},
      kare(b,dt){b.t+=dt;let sonra=-1;
        for(const y of Y){const r=y.kap.getBoundingClientRect(),g=Math.min(r.bottom,innerHeight)-Math.max(r.top,0);if(g<=0)continue;
          const basla=g>r.height*.55||y.f>0;if(basla&&y.f<1){y.f=Math.min(1,y.f+dt/2.1);sonra=0}
          const m=y.i?y.i-1+ss(0,1,y.f):0,s=m>.68&&m<1.3?1:0,o=y.guc;if(y.i===2&&y.f===0)y.guc=1;else y.guc+=(s-y.guc)*(1-Math.exp(-dt*(s?1.7:3.2)));
          if(Math.abs(s-y.guc)>.01)sonra=0;else if(s&&sonra<0)sonra=66;
          if(y.ilk||sonra>=0&&(y.f<1||Math.abs(y.guc-o)>1e-4||s)){y.ilk=0;b.m=m;b.guc=y.guc;b.ciz();y.x.clearRect(0,0,y.cv.width,y.cv.height);y.x.drawImage(b.cv,0,0)}}
        return sonra},
      olmadi(){Y.forEach(y=>y.cv.remove())}});
    addEventListener('scroll',p.uyan,{passive:true})}
  const kur=()=>{if(p){p.yik();p=null;kok.classList.remove('yapis','sabit');kok.querySelectorAll('.mgor canvas').forEach(c=>c.remove());kok.onpointermove=null}mq.matches?yapisik():yuvali()};
  mq.addEventListener('change',kur);kur();
  addEventListener('scroll',()=>p?.uyan(),{passive:true})}

if(!AZ){document.querySelectorAll('[data-sahne="duvar"]').forEach(duvar);document.querySelectorAll('[data-sahne="boru"]').forEach(borular)}

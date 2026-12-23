import * as T from 'three';
import {mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const W=1080,H=1920,DUR=19;const Q=new URLSearchParams(location.search);const SC=+(Q.get('sc')||1);
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,seg=(t,a,b)=>clamp((t-a)/(b-a)),lerp=(a,b,x)=>a+(b-a)*x,ss=x=>x*x*(3-2*x),eO=x=>1-Math.pow(1-x,3),eI=x=>x*x*x,eIO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const V=(x,y,z)=>new T.Vector3(x,y,z);
const gl=document.createElement('canvas');
const R=new T.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W*SC,H*SC,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.toneMapping=T.NoToneMapping;R.autoClear=true;
const out=document.getElementById('c');out.width=W;out.height=H;const g2=out.getContext('2d');
const scene=new T.Scene(),cam=new T.PerspectiveCamera(50,W/H,.3,60000);
const PLZ=V(-412,0,-418),LAND=V(-376,0,-394),TREE=V(-406.3,0,-416.9);
const az=32*Math.PI/180,al=21*Math.PI/180;const MD=V(Math.sin(az)*Math.cos(al),Math.sin(al),-Math.cos(az)*Math.cos(al));
const MOONC=new T.Color(.36,.47,.78);
const U={uT:{value:0},uMoon:{value:MD},uMC:{value:MOONC},uFront:{value:-1e5},uAll:{value:0},uEnt:{value:new T.Vector4()},uFogC:{value:new T.Color(.020,.036,.082)},uFogD:{value:1/9000},uSl:{value:V(0,-999,0)},uSlP:{value:1},uLG:{value:1},uLight:{value:null},uHv:{value:[new T.Vector4(),new T.Vector4(),new T.Vector4()]},uPx:{value:H*SC}};
const DIR=V(Math.sin(az),0,-Math.cos(az));            // de donde viene
const ENT=V(PLZ.x,0,PLZ.z).addScaledVector(DIR,1150);U.uEnt.value.set(ENT.x,ENT.z,-DIR.x,-DIR.z);
const COMMON=`
uniform float uT,uFront,uAll,uFogD,uSlP,uLG;uniform vec3 uMoon,uMC,uFogC,uSl;uniform vec4 uEnt;uniform sampler2D uLight;
float h11(float n){return fract(sin(n*127.1+311.7)*43758.5453);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float onAt(vec2 p,float j){vec2 d=p-uEnt.xy;float s=dot(d,uEnt.zw);float l=abs(d.x*uEnt.w-d.y*uEnt.z);float f=smoothstep(0.,50.,uFront-s-l*.42-j*45.);return max(f,uAll);}
vec3 lamp(vec2 p){vec2 q=(p-vec2(-430.,-120.))/3400.+.5;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)return vec3(0.);float v=texture2D(uLight,vec2(q.x,1.-q.y)).r;v=v*v*2.2;return vec3(1.,.60,.26)*v*(.30+.70*onAt(p,0.))*2.1*uLG;}
vec3 fog(vec3 c,vec3 wp){vec3 d=wp-cameraPosition;float L=length(d);float k=1.-exp(-L*uFogD);float up=max(0.,dot(normalize(vec3(d.x,0.,d.z)),normalize(vec3(uMoon.x,0.,uMoon.z))));return mix(c,uFogC*(1.+1.1*up*up),k);}
vec3 slg(vec3 wp,vec3 n){vec3 d=uSl-wp;float L=length(d);return vec3(1.,.66,.30)*uSlP*max(.15,dot(n,d/L))/(1.+L*L/260.);}
`;
const tl=new T.TextureLoader();const tex=(u,srgb)=>new Promise(r=>tl.load(u,t=>{t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=T.MirroredRepeatWrapping;r(t)}));
const mat=(vs,fs,un={},o={})=>new T.ShaderMaterial({vertexShader:vs,fragmentShader:COMMON+fs,uniforms:{...U,...un},...o});
const F={};let TW,MODELS;
function geom(m,bin){const g=new T.BufferGeometry(),a=(k,C)=>new C(bin.slice(m[k][0],m[k][0]+m[k][1]*C.BYTES_PER_ELEMENT));
 g.setAttribute('position',new T.BufferAttribute(a('v',Float32Array),3));g.setAttribute('normal',new T.BufferAttribute(a('n',Int8Array),4,true));g.setAttribute('color',new T.BufferAttribute(a('c',Uint8Array),4,true));g.setIndex(new T.BufferAttribute(a('f',Uint32Array),1));return g}

// ================= CIELO, LUNA, NUBES =================
const sky=new T.Mesh(new T.SphereGeometry(40000,48,32),mat(`varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_Position=p.xyww;}`,`varying vec3 d;uniform float uMS,uMB;uniform float uStar;
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}
void main(){vec3 n=normalize(d);float y=n.y;float m=max(0.,dot(n,uMoon));
 vec3 c=mix(vec3(.020,.036,.082),vec3(.0035,.007,.024),pow(clamp(y*1.5,0.,1.),.55));
 vec3 hz=normalize(vec3(uMoon.x,0.,uMoon.z));c+=vec3(.020,.032,.066)*pow(max(0.,dot(normalize(vec3(n.x,.0001,n.z)),hz)),2.)*exp(-max(y,0.)*3.);
 c+=vec3(.11,.12,.15)*pow(m,90.)+vec3(.022,.032,.062)*pow(m,7.);
 vec2 sp=vec2(atan(n.x,n.z)*150.,asin(n.y)*150.);vec2 ip=floor(sp);float r=h21(ip);vec2 o=vec2(h21(ip+3.1),h21(ip+7.7))*.7+.15;float sd=length(fract(sp)-o);
 float st=step(.87,r)*smoothstep(.11,.0,sd)*(.35+2.2*pow(h21(ip+9.),6.))*(.8+.2*sin(uT*4.+r*90.));c+=vec3(.8,.88,1.)*st*uStar*smoothstep(.0,.25,y)*(1.-smoothstep(.93,.99,m));
 // luna
 vec3 ax=normalize(cross(uMoon,vec3(0,1,0))),ay=cross(ax,uMoon);vec2 q=vec2(dot(n,ax),dot(n,ay))/uMS;float L=length(q);
 if(m>0.&&L<1.06){float dk=smoothstep(1.,.985,L);float mr=smoothstep(.36,.66,fb(q*1.35+vec2(1.7,6.4)))*smoothstep(1.02,.55,length(q-vec2(-.12,.12)));float dt=fb(q*7.+2.);float cr=smoothstep(.62,.75,fb(q*13.));
  vec3 mc=vec3(1.,.93,.80)*(1.-.55*mr)*(.86+.28*dt)+.06*cr;mc*=.80+.20*sqrt(max(0.,1.-L*L));c=mix(c,mc*uMB,dk);}
 gl_FragColor=vec4(c,1.);}`,{uMS:{value:.05},uStar:{value:1},uMB:{value:.80}},{side:T.BackSide,depthWrite:false,depthTest:false}));sky.renderOrder=-10;sky.frustumCulled=false;scene.add(sky);
function cloudTex(seed){const n=384,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),id=x.createImageData(n,n),r=rng(seed);
 const bl=[];for(let i=0;i<34;i++){const a=(r()-.5)*2;bl.push([.5+a*.33,.60-(1-a*a)*r()*.26,.05+r()*.11*(1.2-Math.abs(a))])}
 const N=256,gr=new Float32Array(N*N);for(let i=0;i<N*N;i++)gr[i]=r();const vn=(X,Y)=>{const i=Math.floor(X),j=Math.floor(Y);let f=X-i,g=Y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const G=(a,b)=>gr[((b%N+N)%N)*N+((a%N+N)%N)];return(G(i,j)*(1-f)+G(i+1,j)*f)*(1-g)+(G(i,j+1)*(1-f)+G(i+1,j+1)*f)*g};
 const fb=(X,Y)=>{let s=0,a=.5;for(let k=0;k<6;k++){s+=a*vn(X,Y);X=X*2.02+5.3;Y=Y*2.02+1.7;a*=.52}return s};
 const D=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const X=i/n,Y=j/n;const wx=(fb(X*5+9,Y*5)-.5)*.10,wy=(fb(X*5,Y*5+4)-.5)*.10;let d=0;for(const b of bl){const q=((X+wx-b[0])**2+(Y+wy-b[1])**2*1.5)/(b[2]*b[2]);if(q<1)d+=(1-q)**1.5}
  d=d*1.1-(fb(X*9,Y*9)-.25)*.95;const e=Math.min(X,1-X,Y,1-Y)*7;D[j*n+i]=clamp(d)*clamp(e)}
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let s=0;for(let k=1;k<22;k++){const jj=j-k*3,ii=i+k;if(jj>=0&&ii<n)s+=D[jj*n+ii]}const li=Math.exp(-s*.17),k=(j*n+i)*4,d=D[j*n+i];id.data[k]=li*255;id.data[k+1]=d*255;id.data[k+3]=255}
 x.putImageData(id,0,0);const t=new T.CanvasTexture(c);t.colorSpace=T.NoColorSpace;return t}
const CT=[cloudTex(3),cloudTex(8),cloudTex(21)];
const cloudG=new T.PlaneGeometry(1,1);
function cloud(x,y,z,sx,sy,k,a,amb=1,fl=0){const m=new T.Mesh(cloudG,mat(`varying vec2 u;varying vec3 w;void main(){u=uv;vec4 p=modelMatrix*vec4(0.,0.,0.,1.);vec4 mv=viewMatrix*p;vec2 s=vec2(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz));mv.xy+=position.xy*s;w=p.xyz;gl_Position=projectionMatrix*mv;}`,
 `varying vec2 u;varying vec3 w;uniform sampler2D ct;uniform float a,amb,fl;void main(){vec2 q=vec2(fl>.5?1.-u.x:u.x,u.y);vec4 t=texture2D(ct,q);float L=distance(cameraPosition,w);float al=smoothstep(.02,.75,t.g)*a*smoothstep(20.,160.,L);if(al<.003)discard;
 float bk=pow(max(0.,dot(normalize(w-cameraPosition),uMoon)),6.);vec3 c=vec3(.030,.045,.092)*amb+vec3(.30,.37,.55)*pow(t.r,1.5)*(.55+.9*bk)*amb+vec3(.75,.78,.85)*bk*(1.-t.g)*.35;gl_FragColor=vec4(c,al);}`,{ct:{value:CT[k%3]},a:{value:a},amb:{value:amb},fl:{value:fl}},{transparent:true,depthWrite:false}));
 m.position.set(x,y,z);m.scale.set(sx,sy,1);m.frustumCulled=false;return m}
const cloudsA=new T.Group(),cloudsB=new T.Group();scene.add(cloudsA,cloudsB);

// ================= SUELO =================
function ground(){
 const m=mat(`varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,`varying vec3 w;uniform sampler2D tFar,tNear,tTown;uniform vec4 uHv[3],uFld;
 void main(){vec2 p=w.xz;float L=distance(w,cameraPosition);
 vec3 a=texture2D(tFar,vec2(p.x/32000.+.5,.5-p.y/32000.)).rgb;
 vec2 n=p/8192.+.5;float en=min(min(n.x,n.y),min(1.-n.x,1.-n.y));vec3 b=texture2D(tNear,vec2(n.x,1.-n.y)).rgb;a=mix(a,b,smoothstep(0.,.04,en));
 vec2 q=(p-vec2(-430.,-120.))/3400.+.5;float et=min(min(q.x,q.y),min(1.-q.x,1.-q.y));vec3 c=texture2D(tTown,vec2(q.x,1.-q.y)).rgb;a=mix(a,c,smoothstep(0.,.03,et));
 float g=dot(a,vec3(.33));float wt=1.-smoothstep(.018,.045,g);wt*=(1.-smoothstep(0.,.03,et))*smoothstep(.95,1.25,(a.b+.002)/(a.g+.002));a=mix(vec3(g),a,.62);a=pow(a,vec3(1.15))*1.35;
 float nd=smoothstep(900.,60.,L);float dt=vn(p*.35)*.5+vn(p*1.7)*.35+vn(p*6.)*.15*smoothstep(80.,15.,L);a*=1.+nd*(dt-.5)*.95;float gb=smoothstep(60.,8.,L);{float fw=length(fwidth(p));gb*=1.-smoothstep(.012,.05,fw);}vec2 pr=mat2(.8,.6,-.6,.8)*p;a*=1.+gb*(vn(pr*21.)*.5+vn(mat2(.35,.94,-.94,.35)*p*43.)*.5-.5)*1.1;
 float rw=sin(dot(p,vec2(.7071,-.7071))*1.6)*.5+.5;float far0=step(1050.,length(p-vec2(-430.,-120.)));float rot=step(.5,h21(floor(vec2(dot(p,vec2(.7071,.7071)),dot(p,vec2(.7071,-.7071)))/620.)));rw=sin(dot(p,mix(vec2(.7071,-.7071),vec2(.7071,.7071),rot))*.9)*.5+.5;float tr=smoothstep(.93,1.,sin(dot(p,mix(vec2(.7071,-.7071),vec2(.7071,.7071),rot))*.21));a*=1.-(.34*rw*smoothstep(520.,150.,L)+.25*tr*smoothstep(1500.,300.,L))*far0*(1.-wt);
 {vec2 o=p-uFld.xy;vec2 o2=vec2(dot(o,vec2(.7071,.7071)),dot(o,vec2(.7071,-.7071)));float mk=(1.-smoothstep(uFld.z-3.,uFld.z,abs(o2.x)))*(1.-smoothstep(uFld.w-3.,uFld.w,abs(o2.y)));vec3 wh=vec3(.62,.43,.17)*(.8+.4*vn(p*.12))*(.86+.28*vn(p*1.3));float cut=step(sin(o2.x*.02)*4.,o2.y);wh*=mix(1.12,.72,cut)*(1.-.22*(sin(o2.y*.75)*.5+.5));a=mix(a,wh,mk);wt*=1.-mk;}
 vec3 li=uMC*.95*uMoon.y+vec3(.040,.058,.115);
 vec3 lm=lamp(p);vec3 col=a*(li+lm*1.5+slg(w,vec3(0,1,0))*2.2);
 for(int i=0;i<3;i++){vec2 d=p-uHv[i].xy;float D=length(d)+.01;float an=dot(d/D,uHv[i].zw);float k=smoothstep(.72,.97,an)*exp(-D/52.)*smoothstep(1.,6.,D)*2.6+exp(-D*D/60.)*.9;col+=a*vec3(1.,.88,.64)*k*1.5;}
 vec3 vd=normalize(w-cameraPosition);vec3 rf=reflect(vd,normalize(vec3((vn(p*.8+uT)-.5)*.05,1.,(vn(p*.9-uT)-.5)*.05)));col=mix(col,vec3(.022,.036,.078)+vec3(.10,.13,.2)*pow(max(0.,dot(rf,uMoon)),20.),wt*.75);gl_FragColor=vec4(fog(col,w),1.);}`,{tFar:{value:F.far},tNear:{value:F.near},tTown:{value:F.town},uFld:{value:new T.Vector4(...(a=>[a[0],a[2]])(al2(1830,-40,0)),330,210)}});
 const g=new T.PlaneGeometry(2,2,150,150);g.rotateX(-Math.PI/2);{const p=g.attributes.position;const f=u=>u*350+Math.sign(u)*Math.pow(Math.abs(u),5)*44650;for(let i=0;i<p.count;i++)p.setXYZ(i,PLZ.x+f(p.getX(i)),0,PLZ.z+f(p.getZ(i)))}const me=new T.Mesh(g,m);me.frustumCulled=false;return me}

// ================= CASAS =================
function buildings(){
 const P=[],N=[],UVs=[],ID=[],r=rng(5);let k=0;
 const push=(a,b,c,n,ua,ub,uc,id)=>{P.push(...a,...b,...c);N.push(...n,...n,...n);UVs.push(...ua,...ub,...uc);ID.push(...id,...id,...id)};
 for(const [h,c] of TW.b){k++;const n=c.length,id0=k*.6180339%1;
  let ar=0;for(let i=0;i<n;i++){const a=c[i],b=c[(i+1)%n];ar+=a[0]*b[1]-b[0]*a[1]}const sg=ar>0?1:-1;
  for(let i=0;i<n;i++){const a=c[i],b=c[(i+1)%n],dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz);if(L<.4)continue;const nn=[dz/L*sg,0,-dx/L*sg];const id=[id0,0,h,L];
   const A=[a[0],0,a[1]],B=[b[0],0,b[1]],C=[b[0],h,b[1]],D=[a[0],h,a[1]];push(A,B,C,nn,[0,0],[L,0],[L,h],id);push(A,C,D,nn,[0,0],[L,h],[0,h],id)}
  const l1=Math.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1]),l2=n>3?Math.hypot(c[2][0]-c[1][0],c[2][1]-c[1][1]):0;const rid=[id0,1,h,0];
  if(n===4&&Math.abs(ar/2)<320&&r()<.6&&Math.min(l1,l2)>3){ // techo a dos aguas
   let q=c.map(p=>[p[0],h,p[1]]);if(l1<l2)q=[q[1],q[2],q[3],q[0]];const w=Math.min(l1,l2),rh=h+w*.19,md=(a,b)=>[(a[0]+b[0])/2,rh,(a[2]+b[2])/2];const e0=md(q[0],q[3]),e1=md(q[1],q[2]);
   const nf=(a,b,c)=>{const v=V(b[0]-a[0],b[1]-a[1],b[2]-a[2]).cross(V(c[0]-a[0],c[1]-a[1],c[2]-a[2])).normalize();if(v.y<0)v.negate();return[v.x,v.y,v.z]};
   let m=nf(q[0],q[1],e1);push(q[0],q[1],e1,m,[0,0],[1,0],[1,1],rid);push(q[0],e1,e0,m,[0,0],[1,1],[0,1],rid);m=nf(q[2],q[3],e0);push(q[2],q[3],e0,m,[0,0],[1,0],[1,1],rid);push(q[2],e0,e1,m,[0,0],[1,1],[0,1],rid);
   const o=V(q[0][0]-q[1][0],0,q[0][2]-q[1][2]).normalize();push(q[0],q[3],e0,[o.x,0,o.z],[0,h],[0,h],[0,h],[id0,0,h,0]);push(q[1],q[2],e1,[-o.x,0,-o.z],[0,h],[0,h],[0,h],[id0,0,h,0]);
  }else{const sh=c.map(p=>new T.Vector2(p[0],p[1]));for(const f of T.ShapeUtils.triangulateShape(sh,[])){const q=f.map(i=>[c[i][0],h,c[i][1]]);push(q[0],q[1],q[2],[0,1,0],[0,0],[0,0],[0,0],rid)}}
 }
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('uv',new T.Float32BufferAttribute(UVs,2));g.setAttribute('aid',new T.Float32BufferAttribute(ID,4));
 const m=mat(`attribute vec4 aid;flat varying vec4 I;varying vec2 u;varying vec3 w,n;void main(){I=aid;u=uv;n=normal;w=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`flat varying vec4 I;varying vec2 u;varying vec3 w,n;
 void main(){float id=I.x;vec3 N=normalize(n);float L=distance(w,cameraPosition);float r1=h11(id*91.),r2=h11(id*37.+2.),r3=h11(id*53.+5.);
 vec3 a;if(I.y>.5){a=r1<.45?vec3(.42,.43,.44):r1<.72?vec3(.33,.13,.075):r1<.9?vec3(.26,.24,.21):vec3(.52,.50,.46);a*=.7+.5*r2;}
 else{a=r1<.4?vec3(.62,.58,.50):r1<.6?vec3(.58,.48,.34):r1<.75?vec3(.36,.17,.11):r1<.88?vec3(.45,.50,.50):vec3(.60,.42,.34);a*=.65+.45*r2;}
 float on=onAt(w.xz,r3);
 vec3 li=uMC*max(0.,dot(N,uMoon))*.30+vec3(.022,.034,.075)*(.6+.4*N.y);
 vec3 lm=I.y>.5?lamp(w.xz)*.30:lamp(w.xz+N.xz*3.5)*exp(-w.y/7.)*1.25;
 vec3 c=a*(li+lm+slg(w,N)*2.);
 if(I.y<.5&&I.w>2.6){float cw=3.3;float nc=floor(I.w/cw);float cl=floor(u.x/(I.w/max(nc,1.)));float fx=(fract(u.x/(I.w/max(nc,1.)))-.5)*cw;float fl=floor(u.y/3.1);float fy=mod(u.y,3.1);
  float rr=h21(vec2(cl+fl*7.,id*917.));vec2 hs=rr<.18?vec2(.5,1.05):vec2(.68,.55);float cy=rr<.18?1.05:1.62;vec2 d=abs(vec2(fx,fy-cy))-hs;float e=max(d.x,d.y);float aa=max(fwidth(u.x),fwidth(u.y))*.8+.01;float win=(1.-smoothstep(-aa,aa,e))*step(1.,nc)*step(u.y,I.z-.2);
  float lit=step(h21(vec2(cl*3.+fl,id*311.)),.50)*max(on,.0);float mull=smoothstep(.02+aa,.05+aa,abs(fx))*.35+.65;
  vec3 wc=mix(vec3(1.,.62,.26),vec3(1.,.80,.52),h21(vec2(cl,id*77.)));if(h21(vec2(id*13.,cl))<.05)wc=vec3(.45,.65,1.);
  c=mix(c,vec3(.012,.018,.035)+uMC*.03,win*(1.-lit));c=mix(c,wc*(1.35+.6*rr)*mull,win*lit);
  // guirnaldas de luces en la cornisa
  if(r2<.30){float x=u.x/.55;float ci=mod(floor(x)+floor(id*50.),4.);float yy=I.z-.18-.10*abs(sin(u.x*1.1));vec2 b=vec2((fract(x)-.5)*.55,u.y-yy);float ds=length(b);float px=fwidth(u.x)+fwidth(u.y);float rad=max(.075,px*.9);float k=smoothstep(rad,rad*.3,ds)*min(1.,.1/rad*1.6);
   vec3 gc=ci<1.?vec3(1.,.10,.06):ci<2.?vec3(.10,1.,.22):ci<3.?vec3(1.,.72,.22):vec3(.18,.42,1.);float tw=.55+.45*sin(uT*5.+floor(x)*2.1+id*40.);c+=gc*k*tw*on*2.6;}}
 gl_FragColor=vec4(fog(c,w),1.);}`,{},{side:T.DoubleSide});
 const me=new T.Mesh(g,m);me.frustumCulled=false;return me}

// ================= ARBOLES, FAROLES, LAGUNA =================
function blob(det,seed){let g=new T.IcosahedronGeometry(1,det);g.deleteAttribute('normal');g.deleteAttribute('uv');g=mergeVertices(g,1e-3);const p=g.attributes.position,v=V();const nz=(x,y,z)=>Math.sin(x*3.1+seed)*Math.sin(y*3.7+seed*2)*Math.sin(z*3.3+1)*.26+Math.sin(x*6.1+seed*3)*Math.sin(y*5.9+1)*Math.sin(z*6.4+seed)*.24+Math.sin(x*12+seed)*Math.sin(y*11.3)*Math.sin(z*12.7)*.09;for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);v.multiplyScalar(1+nz(v.x,v.y,v.z));p.setXYZ(i,v.x,v.y*.92,v.z)}g.computeVertexNormals();return g}
function trees(list,det){const g=blob(det,det+1.3),r=rng(9+det);const m=mat(`varying vec3 w,n;varying float id,yy;void main(){vec4 p=instanceMatrix*vec4(position,1.);w=p.xyz;yy=position.y;id=fract(instanceMatrix[3].x*.137);n=normalize(mat3(instanceMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*p;}`,`varying vec3 w,n;varying float id,yy;void main(){vec3 N=normalize(n);float k=(vn(w.xz*2.3)+vn(w.xy*2.1)+vn(w.zy*2.5))/3.;k=(k-.5)*1.7+.5;float lf=(vn(w.xz*6.)+vn(w.xy*6.5+3.)+vn(w.zy*7.+9.))*.2+(vn(w.xz*15.)+vn(w.xy*14.)+vn(w.zy*16.))*.133;lf=(lf-.5)*1.9+.5;float LL=distance(w,cameraPosition);vec3 VV=(cameraPosition-w)/LL;float ed=abs(dot(N,VV));if(LL<160.&&ed<.55&&lf>.30+ed*1.0)discard;N=normalize(N+(vec3(k,lf,vn(w.zy*4.))-.5)*1.5);k=k*.55+lf*.45;vec3 a=mix(vec3(.028,.046,.020),vec3(.052,.062,.026),id)*(.25+1.5*k);
 vec3 li=uMC*(max(0.,dot(N,uMoon))*1.7)+vec3(.05,.07,.14)*(.55+.45*N.y);vec3 lm=lamp(w.xz)*(.9-.35*yy)*.95;gl_FragColor=vec4(fog(a*(li+lm*1.5+slg(w,N)*2.)*1.5,w),1.);}`);
 const I=new T.InstancedMesh(g,m,list.length),M=new T.Matrix4(),q=new T.Quaternion(),up=V(0,1,0);list.forEach(([x,z,s],i)=>{q.setFromAxisAngle(up,r()*6.28);const h=s*(.95+r()*.35);M.compose(V(x,1.5+h*.95,z),q,V(s,h,s));I.setMatrixAt(i,M)});I.frustumCulled=false;return I}
const simple=(col,e=0)=>mat(`varying vec3 w,n;void main(){vec4 p=vec4(position,1.);vec3 q=normal;
#ifdef USE_INSTANCING
 p=instanceMatrix*p;q=mat3(instanceMatrix)*q;
#endif
 p=modelMatrix*p;n=normalize(mat3(modelMatrix)*q);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,`varying vec3 w,n;uniform vec3 col;uniform float em;void main(){vec3 N=normalize(n);vec3 c=col*(uMC*max(0.,dot(N,uMoon))+vec3(.05,.07,.13)+lamp(w.xz)*.8+slg(w,N)*2.)+col*em;gl_FragColor=vec4(fog(c,w),1.);}`,{col:{value:new T.Color(...col)},em:{value:e}});
function inst(g,m,L){const I=new T.InstancedMesh(g,m,L.length);L.forEach((M,i)=>I.setMatrixAt(i,M));I.frustumCulled=false;return I}
const GLOW=`float d=length(gl_PointCoord-.5)*2.;float k=exp(-d*d*9.)+.22*exp(-d*3.2)*(1.-d);if(d>1.)discard;`;
function points(P,C,Z,o={}){ // P pos, C color, Z [tam, fase, modo]
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setAttribute('z',new T.Float32BufferAttribute(Z,3));
 const m=mat(`uniform float uPx,uGain;attribute vec3 z;varying vec3 c;varying float k0;`+COMMON.replace(/uniform[^\n]*\n?/,'uniform float uT,uFront,uAll,uFogD,uSlP;uniform vec3 uMoon,uMC,uFogC,uSl;uniform vec4 uEnt;uniform sampler2D uLight;').split('vec3 lamp')[0]+`
 void main(){vec4 mv=viewMatrix*vec4(position,1.);float L=-mv.z;float s=z.x*uPx*projectionMatrix[1][1]*.5/L;float mn=2.6*uPx/1920.;float s2=clamp(s,mn,uPx*.09);k0=min(1.,pow(s/mn,.42))*smoothstep(1.,6.,L);float o=z.z<.5?1.:.34+.66*onAt(position.xz,fract(z.y));if(z.z>1.5)o*=.58+.42*sin(uT*(3.+fract(z.y*7.)*4.)+z.y*40.);c=color*o*uGain*exp(-L*uFogD*.8);gl_PointSize=s2;gl_Position=projectionMatrix*mv;}`,`varying vec3 c;varying float k0;void main(){${GLOW}gl_FragColor=vec4(c*k*k0,1.);}`,{uGain:{value:1}},{transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexColors:true,...o});
 const p=new T.Points(g,m);p.frustumCulled=false;return p}

// ================= TRINEO =================
const matM=(sh)=>mat(`varying vec3 w,n;varying vec4 c;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;n=normalize(mat3(modelMatrix)*normal);c=color*vec4(1.);gl_Position=projectionMatrix*viewMatrix*p;}`,`varying vec3 w,n;varying vec4 c;uniform vec3 uKey,uKeyD;uniform float uRim,uFur;void main(){vec3 N=normalize(n),Vv=normalize(cameraPosition-w);vec3 a=c.rgb*c.rgb;float mt=smoothstep(.4,.9,c.a);
 float f=vn(w.xy*42.)*.5+vn(w.zy*60.)*.5;N=normalize(N+(f-.5)*.07*(1.-mt));
 vec3 li=uMC*max(0.,dot(N,uMoon))*1.0+vec3(.055,.08,.16)*(.6+.4*N.y)+uKey*max(0.,dot(N,uKeyD))+lamp(w.xz)*exp(-w.y/9.)*.9;
 vec3 col=a*li;float fr=pow(1.-max(0.,dot(N,Vv)),3.);col+=uMC*fr*uRim*(.35+.65*max(0.,dot(N,uMoon)+.35));
 vec3 h1=normalize(uMoon+Vv),h2=normalize(uKeyD+Vv);float sp=mt>.5?28.:18.;vec3 sc=mix(vec3(.05),a,mt);col+=sc*(uMC*pow(max(0.,dot(N,h1)),sp)*2.2+uKey*pow(max(0.,dot(N,h2)),sp)*1.7)*mix(.35,.9,mt);
 col+=mt*a*vec3(1.,.8,.5)*(.05+.25*max(0.,reflect(-Vv,N).y));gl_FragColor=vec4(col,1.);}`,{uKey:sh.k,uKeyD:sh.d,uRim:sh.r},{vertexColors:true});
const KEY={k:{value:new T.Color(.9,.55,.28)},d:{value:V(0,.6,.8).normalize()},r:{value:.8}};
const rig=new T.Group();scene.add(rig);const DE=[];let sled,armM,noseM,reins,shM;
// ruta del vuelo
function mkPath(pts){const c=new T.CatmullRomCurve3(pts.map(p=>V(...p)),false,'centripetal');c.arcLengthDivisions=1200;const L=c.getLength();return{c,L,at:s=>{if(s<0){const p=c.getPointAt(0),t=c.getTangentAt(0);return p.addScaledVector(t,s)}if(s>L){const p=c.getPointAt(1),t=c.getTangentAt(1);return p.addScaledVector(t,s-L)}return c.getPointAt(s/L)},tg:s=>c.getTangentAt(clamp(s/L))}}
const al2=(d,l,y)=>{const n=V(-DIR.z,0,DIR.x);const p=PLZ.clone().addScaledVector(DIR,d).addScaledVector(n,l);return[p.x,y,p.z]};
const pB=mkPath([al2(4600,0,1250),al2(3900,20,1010),al2(3300,60,700),al2(2700,40,360),al2(2150,-10,112),al2(1600,-60,72),al2(1150,-70,66),al2(700,-60,52),al2(300,-95,46),al2(-100,-120,46),al2(-600,-90,60),al2(-1100,-60,90)]);
const LD=V(.80,0,.60).normalize();const la=(d,l,y)=>[LAND.x+LD.x*d-LD.z*l,y,LAND.z+LD.z*d+LD.x*l];
const pD=mkPath([la(-230,22,74),la(-150,14,52),la(-92,6,34),la(-52,1,19),la(-28,0,8),la(-14,0,2.2),la(-6,0,.35),la(4,0,.02),la(9,0,0),la(24,0,0)]);
const MOONP=()=>cam.position.clone().addScaledVector(MD,95);
function shot(t){return t<2.75?'A':t<10.15?'B':t<12.85?'D':'E'}
const sB=t=>{const K=[[2.75,700],[4.3,2000],[6.0,3200],[7.0,3800],[10.2,4760]];let i=0;while(i<K.length-2&&t>K[i+1][0])i++;/* hermite monotona */const m=j=>j<=0?760:j>=K.length-1?270:.5*((K[j][1]-K[j-1][1])/(K[j][0]-K[j-1][0])+(K[j+1][1]-K[j][1])/(K[j+1][0]-K[j][0]));const h=K[i+1][0]-K[i][0],u=(t-K[i][0])/h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*K[i][1]+(u3-2*u2+u)*h*m(i)+(-2*u3+3*u2)*K[i+1][1]+(u3-u2)*h*m(i+1)};
const D1=12.35;const sD=t=>{const end=pD.L-19,u=seg(t,10.1,D1);return end*(1-Math.pow(1-u,2.15))+18*0};
function pathOf(t){const s=shot(t);if(s==='B')return[pB,sB(t)];return[pD,sD(t)]}
const axA={};
function place(o,p,tg,roll){const f=tg.clone().normalize(),r=V(0,1,0).cross(f).normalize().negate();const u=r.clone().cross(f).normalize();const m=new T.Matrix4();const rr=r.clone().applyAxisAngle(f,roll),uu=u.clone().applyAxisAngle(f,roll);if(uu.y<0){uu.negate();rr.negate()}m.makeBasis(f,uu,f.clone().cross(uu));o.quaternion.setFromRotationMatrix(m);o.position.copy(p)}
const OFFS=[];for(let i=0;i<4;i++)for(const s of[-1,1])OFFS.push([3.7+i*2.35,s*.62]);OFFS.push([3.7+4*2.35-.1,0]);
let SLP=V(0,0,0),SLT=V(1,0,0);
function poseSleigh(t){const s=shot(t);let at,tg;const landed=s==='E'?1:seg(t,D1-.15,D1+.25);
 if(s==='A'){const cr=V(0,1,0).cross(MD).normalize().negate();const up=cr.clone().cross(MD).normalize();const c0=axA.c.clone().addScaledVector(MD,108);const u=(t-.05)/2.6;at=d=>{const x=lerp(-17,19,u)+d;return c0.clone().addScaledVector(cr,x).addScaledVector(up,-1.2+ .10*x+Math.sin(x*.12+1)*.5)};tg=d=>at(d+.2).sub(at(d-.2)).normalize()}
 else{const[P,s0]=pathOf(t);at=d=>{const p=P.at(s0+d);if(s==='B')p.y+=Math.sin(t*2.1-d*.25)*.22;return p};tg=d=>P.tg(s0+d)}
 const wob=s==='B'?.10*Math.sin(t*1.7):0;
 SLP=at(0);SLT=tg(0);if(s!=='A')SLP.y+=.05;place(sled,SLP,SLT,wob);
 const ph=t*2*Math.PI*1.75;
 DE.forEach((m,i)=>{const[o,z]=OFFS[i];const p=at(o),g=tg(o);place(m,p,g,wob*.6);const zz=V(0,0,z).applyQuaternion(m.quaternion);m.position.add(zz);
  const f=ph+i*1.9+(i%2)*1.1;if(landed>.5)m.geometry=MODELS.stand;else{const k=((Math.floor(f/(2*Math.PI)*14)%14)+14)%14;m.geometry=MODELS['deer'+k];m.position.y+=.10*Math.sin(f)*(1-landed)+(s==='B'||s==='A'?.12*Math.sin(t*2.4+i):0)}
  m.rotation.order='YXZ'});
 if(landed>.5)DE.forEach((m,i)=>{m.position.y+=.012*Math.sin(t*2+i);m.rotateY(.05*Math.sin(i*2.3+t*.7))});
 noseM.position.copy(DE[8].position);noseM.quaternion.copy(DE[8].quaternion);
 const wv=s==='E'||s==='D'?seg(t,D1-.2,D1+.2):0;armM.rotation.set(lerp(.5,-.35,wv)+wv*.42*Math.sin(t*8.5),0,lerp(-.9,-.12,wv));
 // riendas
 const P=[];const L=(a,b,sag,r)=>{const n=8;let prev=null;for(let i=0;i<=n;i++){const u=i/n,p=a.clone().lerp(b,u);p.y-=sag*4*u*(1-u);if(prev)P.push([prev,p,r]);prev=p}};
 const hand=V(.52,1.52,.18).applyQuaternion(sled.quaternion).add(sled.position),fr=V(1.35,.75,0).applyQuaternion(sled.quaternion).add(sled.position);
 const on=(i,x,y,z)=>V(x,y,z).applyQuaternion(DE[i].quaternion).add(DE[i].position);
 for(const sd of[0,1]){let a=hand;for(let k=0;k<4;k++){const b=on(k*2+sd,.55,1.36,sd?-.10:.10);L(a,b,.10,.012);a=b}L(a,on(8,.55,1.36,sd?.12:-.12),.08,.012)}
 let c=fr;for(let k=0;k<4;k++){const b=on(k*2,.30,1.0,.62-.0).lerp(on(k*2+1,.30,1.0,-.62),.5);L(c,b,.04,.02);L(b,on(k*2,.3,1.02,.2),0,.014);L(b,on(k*2+1,.3,1.02,-.2),0,.014);c=b}L(c,on(8,-.2,1.0,0),.05,.02);
 const M=new T.Matrix4(),q=new T.Quaternion(),up=V(0,1,0),I=reins;let n=0;for(const[a,b,r]of P){const d=b.clone().sub(a),l=d.length();q.setFromUnitVectors(up,d.normalize());M.compose(a.clone().lerp(b,.5),q,V(r,l,r));if(n<I.instanceMatrix.count)I.setMatrixAt(n++,M)}I.count=n;I.instanceMatrix.needsUpdate=true;
}
// ================= POLVO DORADO =================
const NP=2600;let dust;const pr=rng(77),PR=[];for(let i=0;i<NP;i++)PR.push([pr(),pr(),pr(),pr(),pr(),pr()]);
function dustAt(t){const s=shot(t),A=dust.geometry.attributes,p=A.position.array,c=A.color.array,z=A.z.array;const LIFE=s==='A'?1.1:1.7;
 for(let i=0;i<NP;i++){const r=PR[i];let age=((t/LIFE+r[0])%1)*LIFE;const te=t-age;let o=0,x=0,y=-999,zz=0;
  if(te>=0&&shot(te)===s&&s!=='E'){let P;if(s==='A'){const cr=V(0,1,0).cross(MD).normalize().negate(),up=cr.clone().cross(MD).normalize();const X=lerp(-17,19,(te-.05)/2.6)-1.3;P=axA.c.clone().addScaledVector(MD,108).addScaledVector(cr,X).addScaledVector(up,-1+.10*X+Math.sin(X*.12+1)*.5)}else{const[Q,s0]=pathOf(te);P=Q.at(s0-1.3)}
   const sp=.45+age*(s==='B'?2.2:1.0);x=P.x+(r[1]-.5)*sp*2;y=P.y+.5+(r[2]-.5)*sp*1.6-age*age*(s==='B'?2.6:1.1);zz=P.z+(r[3]-.5)*sp*2;o=Math.pow(1-age/LIFE,1.4)*(.5+.5*Math.sin(t*22+i*2.4))*(s==='D'&&te>D1-.25?0:1)}
  p[i*3]=x;p[i*3+1]=y;p[i*3+2]=zz;const w=r[4];c[i*3]=1.5*o;c[i*3+1]=(.80+.35*w)*o;c[i*3+2]=(.30+.7*w*w)*o;z[i*3]=.10+.16*r[5]*r[5];z[i*3+1]=0;z[i*3+2]=0}
 A.position.needsUpdate=A.color.needsUpdate=A.z.needsUpdate=true}

// ================= COSECHADORAS =================
const HV=[];const hvMat={};
function harvester(){const g=new T.Group(),b=(x,y,z,w,h,d,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m);q.position.set(x,y,z);g.add(q)};const red=simple([.42,.06,.04]),dk=simple([.05,.05,.055]),gls=simple([.5,.75,.95],.35),hd=simple([.35,.30,.10]);
 b(-.6,2.3,0,5.4,2.0,3.0,red);b(-1.2,3.55,0,3.2,.7,2.6,red);b(2.5,2.9,0,1.6,1.7,2.2,gls);b(2.5,3.85,0,1.9,.2,2.5,red);b(3.6,1.3,0,2.0,.8,1.4,dk);b(5.0,.75,0,1.4,1.0,9.6,hd);b(5.6,1.1,0,.5,.5,9.6,dk);
 for(const z of[-1.7,1.7]){const w=new T.Mesh(new T.CylinderGeometry(1.0,1.0,.8,20),dk);w.rotation.x=Math.PI/2;w.position.set(1.6,1,z);g.add(w);const w2=new T.Mesh(new T.CylinderGeometry(.6,.6,.5,16),dk);w2.rotation.x=Math.PI/2;w2.position.set(-2.6,.6,z);g.add(w2)}return g}

// ================= ARMADO =================
async function init(){
 const[far,near,town,light,tj,mj,mb]=await Promise.all([tex('data/far.jpg',1),tex('data/near.jpg',1),tex('data/town.jpg',1),tex('data/light.png',0),fetch('data/town.json').then(r=>r.json()),fetch('data/models.json').then(r=>r.json()),fetch('data/models.bin').then(r=>r.arrayBuffer())]);
 Object.assign(F,{far,near,town});light.wrapS=light.wrapT=T.ClampToEdgeWrapping;U.uLight.value=light;TW=tj;MODELS={};for(const k in mj)MODELS[k]=geom(mj[k],mb);
 F.ground=ground();F.bld=buildings();const dP=(x,z)=>Math.hypot(x-PLZ.x,z-PLZ.z);
 const nearT=TW.t.filter(a=>dP(a[0],a[1])<230),farT=TW.t.filter(a=>dP(a[0],a[1])>=230);{const rr=rng(31);for(let i=0;i<150;i++){const d=650+rr()*3300,l=(rr()-.5)*1500,c=PLZ.clone().addScaledVector(DIR,d).add(V(-DIR.z*l,0,DIR.x*l));if(Math.abs(l)<26||(d>1400&&d<2250&&Math.abs(l+40)<420))continue;const row=rr()<.55,a=rr()<.5?.7071:-.7071,n=row?16+rr()*26:9+rr()*12;for(let k=0;k<n;k++){farT.push(row?[c.x+.7071*k*7+(rr()-.5)*2,c.z+a*k*7+(rr()-.5)*2,2.2+rr()*1.7]:[c.x+(rr()-.5)*46,c.z+(rr()-.5)*46,2.5+rr()*2.4])}}}F.t1=trees(nearT,5);F.t2=trees(farT,2);
 const M=new T.Matrix4(),q0=new T.Quaternion();const trunk=inst(new T.CylinderGeometry(.16,.26,1,8),simple([.10,.07,.05]),nearT.map(([x,z,s])=>new T.Matrix4().compose(V(x,1.1,z),q0,V(1,2.6,1))));
 const lampN=TW.l.filter(a=>dP(a[0],a[1])<420);const pole=inst(new T.CylinderGeometry(.06,.09,1,6),simple([.12,.12,.13]),lampN.map(([x,z,k])=>new T.Matrix4().compose(V(x,k<.7?2:3.4,z),q0,V(1,k<.7?4:6.8,1))));
 // luces
 const P=[],C=[],Z=[],r=rng(4);TW.l.forEach(([x,z,k],i)=>{P.push(x,k<.7?4.1:6.9,z);const w=r();C.push(1.5*k,(.80+.14*w)*k,(.34+.2*w)*k);Z.push(k<.7?2.0:3.0,r()*.99,1)});F.lamps=points(P,C,Z);
 // guirnaldas en arboles de la plaza
 const P2=[],C2=[],Z2=[],pal=[[1.6,.15,.1],[.15,1.4,.3],[1.6,1.05,.3],[.25,.55,1.7],[1.5,1.2,.8]];nearT.filter(a=>dP(a[0],a[1])<150).forEach(([x,z,s],i)=>{if(r()>.55||Math.hypot(x-LAND.x,z-LAND.z)<20)return;const col=pal[Math.floor(r()*5)];for(let k=0;k<46;k++){const a=k*.62+i,y=k/46;const rr=s*1.12*Math.sin(Math.PI*(.12+.80*y));P2.push(x+Math.cos(a)*rr,1.4+s*2.1*y,z+Math.sin(a)*rr);C2.push(...col);Z2.push(.42,r(),2)}});F.gar=points(P2,C2,Z2);
 // arbol de navidad
 F.xt=new T.Group();F.xt.position.copy(TREE);for(let i=0;i<9;i++){const u=i/9,rad=4.6*(1-u)+.5,h=2.7;const g=new T.ConeGeometry(rad,h,40,4,true);const p=g.attributes.position;for(let k=0;k<p.count;k++){const x=p.getX(k),y=p.getY(k),z=p.getZ(k),a=Math.atan2(z,x),e=(h/2-y)/h;const f=1+.13*e*Math.sin(a*11+i*2)+.07*e*Math.sin(a*23+i);p.setXYZ(k,x*f,y-e*e*.35*Math.abs(Math.sin(a*5.5+i)),z*f)}g.computeVertexNormals();const m=new T.Mesh(g,simple([.035,.105,.04]));m.material.side=T.DoubleSide;m.position.y=2.3+u*11.6;F.xt.add(m)}
 const tk=new T.Mesh(new T.CylinderGeometry(.35,.45,2.2,12),simple([.12,.07,.04]));tk.position.y=1;F.xt.add(tk);scene.add(F.xt);
 const P3=[],C3=[],Z3=[];for(let i=0;i<760;i++){const u=Math.pow(i/760,.86),a=i*.245,rad=(4.75*(1-u)+.25);P3.push(TREE.x+Math.cos(a)*rad,1.6+u*13.2,TREE.z+Math.sin(a)*rad);const c=i%7<4?[1.7,1.1,.42]:pal[Math.floor(r()*5)];C3.push(...c);Z3.push(.62,r(),2)}for(let k=0;k<3;k++){P3.push(TREE.x,15.6,TREE.z);C3.push(2.6,1.9,.8);Z3.push(k?3.4:7.5,0,0)}F.xl=points(P3,C3,Z3);
 F.xs=[F.xl.material.uniforms.uGain={value:0}];
 // laguna
 const wat=[[[-453.3,-393.5]]];const LG=new T.Shape();const LP=window.LAGO;LP.forEach((p,i)=>i?LG.lineTo(p[0],-p[1]):LG.moveTo(p[0],-p[1]));const lg=new T.ShapeGeometry(LG);lg.rotateX(-Math.PI/2);
 F.lake=new T.Mesh(lg,mat(`varying vec3 w;void main(){w=position;w.y=.06;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,`varying vec3 w;void main(){vec3 d=normalize(w-cameraPosition);float a=vn(w.xz*vec2(1.3,2.7)+uT*.6),b=vn(w.zx*vec2(1.9,3.1)-uT*.5);vec3 n=normalize(vec3((a-.5)*.045,1.,(b-.5)*.045));vec3 r=reflect(d,n);float fr=.04+.96*pow(1.-max(0.,dot(-d,n)),4.);vec3 s=mix(vec3(.022,.040,.09),vec3(.006,.012,.035),clamp(r.y*1.4,0.,1.));s+=vec3(1.,.95,.8)*pow(max(0.,dot(r,uMoon)),1500.)*1.3+vec3(.05,.06,.085)*pow(max(0.,dot(r,uMoon)),90.)+vec3(.05,.07,.12)*pow(max(0.,dot(r,uMoon)),6.);s+=vec3(1.,.6,.25)*.10*smoothstep(.55,.9,a*b*1.9)*uAll+vec3(1.,.55,.2)*.05*uAll;gl_FragColor=vec4(fog(s*(fr*.9+.15)+lamp(w.xz)*.05,w),1.);}`));F.lake.frustumCulled=false;
 F.world=new T.Group();F.world.add(F.ground,F.bld,F.t1,F.t2,trunk,pole,F.lamps,F.gar,F.lake,F.xl);scene.add(F.world);
 // nubes
 const rc=rng(12);axA.c=V(9000,6000,-9000);
 {const cr=V(0,1,0).cross(MD).normalize().negate();const h=V(MD.x,0,MD.z).normalize();for(let i=0;i<54;i++){const d=260+rc()*2600,x=(rc()-.5)*d*.62,p=axA.c.clone().addScaledVector(h,d).addScaledVector(cr,x);p.y+=d*.20-(.055+rc()*.05)*d-26;const s=(110+rc()*110)*(.5+d/900);cloudsA.add(cloud(p.x,p.y,p.z,s*1.7,s,i,.95,.85,i%2))}cloudsA.children.sort((a,b)=>b.position.distanceTo(axA.c)-a.position.distanceTo(axA.c)).forEach((m,i)=>m.renderOrder=i)}
 for(let i=0;i<64;i++){const d=4700-rc()*2300,l=(rc()-.5)*1900;const p=al2(d,l,0);const s=260+rc()*330;const y=640+(rc())*220;cloudsB.add(cloud(p[0],y,p[2],s*1.7,s,i,.85,.95,i%2))}
 for(let i=0;i<5;i++){const s=pB.at(1000+i*110);cloudsB.add(cloud(s.x+(rc()-.5)*60,s.y-20+(rc()-.5)*50,s.z+(rc()-.5)*60,420,260,i,.8,1.15,i%2))}
 // trineo
 const mm=matM(KEY);sled=new T.Group();sled.add(new T.Mesh(MODELS.sleigh,mm));const sa=new T.Mesh(MODELS.santa,mm);sa.position.set(-.08,.10,0);sled.add(sa);armM=new T.Mesh(MODELS.arm,mm);armM.position.set(-.06,1.36,-.30);sled.add(armM);rig.add(sled);
 for(let i=0;i<9;i++){const m=new T.Mesh(MODELS.deer0,mm);DE.push(m);rig.add(m)}noseM=new T.Mesh(MODELS.nose,new T.MeshBasicMaterial({color:new T.Color(3.2,.22,.12)}));rig.add(noseM);
 reins=new T.InstancedMesh(new T.CylinderGeometry(1,1,1,5),simple([.45,.22,.08],.15),400);reins.frustumCulled=false;rig.add(reins);rig.traverse(o=>o.frustumCulled=false);
 shM=new T.ShaderMaterial({vertexShader:`uniform vec3 md;void main(){vec4 p=modelMatrix*vec4(position,1.);float k=max(0.,p.y)/md.y;p.x-=md.x*k;p.z-=md.z*k;p.y=.02;gl_Position=projectionMatrix*viewMatrix*p;}`,fragmentShader:`void main(){gl_FragColor=vec4(.004,.008,.02,.62);}`,uniforms:{md:{value:V(MD.x,MD.y*1.9,MD.z)}},transparent:true,depthWrite:true,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2});
 F.sh=new T.Group();scene.add(F.sh);
 const zero=n=>new Array(n).fill(0);dust=points(zero(NP*3),zero(NP*3),zero(NP*3));scene.add(dust);F.nose=points([0,0,0],[1.7,.16,.07],[1.15,0,0]);scene.add(F.nose);
 [[1840,-26,1],[1745,-74,1],[2120,58,-1]].forEach(([d,l,s],i)=>{const g=harvester();g.scale.setScalar(1.7);scene.add(g);HV.push({g,p:V(...al2(d,l,0)),a:V(-.7071,0,.7071).multiplyScalar(s)})});
 F.hl=points(zero(3*6*3),[...Array(18)].flatMap(()=>[1.9,1.7,1.25]),[...Array(18)].flatMap((_, i)=>[i%6<4?2.6:1.3,0,0]));scene.add(F.hl);
 F.hd=[];HV.forEach(h=>{const c=cloud(0,0,0,40,20,1,.22,1.9);F.hd.push(c);scene.add(c)});
 await Promise.all(['100px Anton','600 60px Caveat','500 26px "DM Mono"'].map(f=>document.fonts.load(f)));
 F.logo=new Image();F.logo.src='logo.png';await F.logo.decode();
}
// ================= POST =================
const rt=(w,h,s=0)=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:s,depthBuffer:s>0||w===W*SC,colorSpace:T.LinearSRGBColorSpace});
const RT=rt(W*SC,H*SC,4),B1=[],B2=[];for(let i=1;i<=5;i++){const w=Math.round(W*SC/2**i),h=Math.round(H*SC/2**i);B1.push(rt(w,h));B2.push(rt(w,h))}
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const qv=`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const mDown=new T.ShaderMaterial({vertexShader:qv,fragmentShader:`varying vec2 u;uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i%2==0?-1.:1.,i<2?-1.:1.)*px;vec3 s=min(texture2D(t,u+o).rgb,vec3(6.));if(th>0.){float l=max(s.r,max(s.g,s.b));s*=smoothstep(th*.6,th*1.5,l);}c+=s;}gl_FragColor=vec4(c*.25,1.);}`,uniforms:{t:{value:null},px:{value:new T.Vector2()},th:{value:0}}});
const mBl=new T.ShaderMaterial({vertexShader:qv,fragmentShader:`varying vec2 u;uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,u).rgb*.227;c+=(texture2D(t,u+d*1.385).rgb+texture2D(t,u-d*1.385).rgb)*.316;c+=(texture2D(t,u+d*3.231).rgb+texture2D(t,u-d*3.231).rgb)*.070;gl_FragColor=vec4(c,1.);}`,uniforms:{t:{value:null},d:{value:new T.Vector2()}}});
const mFin=new T.ShaderMaterial({vertexShader:qv,fragmentShader:`varying vec2 u;uniform sampler2D t,b0,b1,b2,b3,b4;uniform float uT,ex,fl;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 ac(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture2D(t,u).rgb;c+=texture2D(b0,u).rgb*.16+texture2D(b1,u).rgb*.17+texture2D(b2,u).rgb*.15+texture2D(b3,u).rgb*.13+texture2D(b4,u).rgb*.10;c*=ex;vec2 q=(u-.5)*vec2(.9,1.);c*=1.-.75*dot(q,q);c+=fl*vec3(.75,.82,1.);c=ac(c*1.15);c=pow(c,vec3(1./2.2));c+=(h(u*vec2(1080.,1920.)+fract(uT)*91.)-.5)*.022;gl_FragColor=vec4(c,1.);}`,uniforms:{t:{value:RT.texture},b0:{value:B1[0].texture},b1:{value:B1[1].texture},b2:{value:B1[2].texture},b3:{value:B1[3].texture},b4:{value:B1[4].texture},uT:{value:0},ex:{value:1},fl:{value:0}},depthTest:false});
const pass=(m,t)=>{qm.material=m;R.setRenderTarget(t);R.render(qs,qc)};
function post(t,ex,fl){let src=RT;for(let i=0;i<5;i++){mDown.uniforms.t.value=src.texture;mDown.uniforms.px.value.set(.5/src.width,.5/src.height);mDown.uniforms.th.value=i?0:.75;pass(mDown,B1[i]);mBl.uniforms.t.value=B1[i].texture;mBl.uniforms.d.value.set(1/B1[i].width,0);pass(mBl,B2[i]);mBl.uniforms.t.value=B2[i].texture;mBl.uniforms.d.value.set(0,1/B1[i].height);pass(mBl,B1[i]);src=B1[i]}
 mFin.uniforms.uT.value=t;mFin.uniforms.ex.value=ex;mFin.uniforms.fl.value=fl;pass(mFin,null)}

// ================= CAMARA =================
const look=(p,q,f,roll=0)=>{cam.position.copy(p);cam.up.set(0,1,0);cam.fov=f;cam.lookAt(q);if(roll)cam.rotateZ(roll);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
function camera(t){const s=shot(t);
 if(s==='A'){const c=axA.c;const up=V(0,1,0);const L=MD.clone();L.y-=.035;look(c,c.clone().add(L),lerp(27,24,t/2.7),lerp(.03,-.01,t/2.7));return}
 if(s==='B'){const[P,s0]=pathOf(t);const bk=lerp(17,11.5,ss(seg(t,2.75,7))),hi=lerp(6.6,6.0,seg(t,3,7));const p=P.at(s0-bk);const f=P.tg(s0-2);f.y=0;f.normalize();const r=V(-f.z,0,f.x);const la=lerp(-5.5,5.5,ss(seg(t,3.4,8.8)));p.addScaledVector(r,la);p.y=P.at(s0).y+hi+lerp(0,1.2,ss(seg(t,6,9)));
  const q=P.at(s0+10);q.y=P.at(s0).y+lerp(-1.5,.6,ss(seg(t,3,6.5)));const h=.12;p.x+=h*Math.sin(t*3.1);p.y+=h*Math.sin(t*2.3+1);look(p,q,lerp(62,66,seg(t,3,8)),-.035*Math.sin((t-3)*.9));return}
 const F0=LD,Rr=V(-LD.z,0,LD.x),e=pD.at(sD(20));
 if(s==='D'){const u=ss(seg(t,10.15,12.85));const p=e.clone().addScaledVector(F0,lerp(28,25,u)).addScaledVector(Rr,lerp(2.6,4.0,u));p.y=lerp(1.7,2.3,u);const b=pD.at(sD(t)+6);const q=b.clone().lerp(e.clone().addScaledVector(F0,4),.15+.3*u);q.y+=lerp(1.8,2.3,u);look(p,q,lerp(50,44,u));return}
 const u=seg(t,13.0,17.9);const S0=e.clone().addScaledVector(F0,5.2).addScaledVector(Rr,3.6);S0.y=2.35;const S1=PLZ.clone().addScaledVector(DIR,-270).add(V(8,112,0));
 // sube en curva: primero alto, despues atras
 const k1=ss(seg(u,.20,1));const kk=Math.pow(k1,1.75);const p=S0.clone().lerp(S1,kk);p.y=lerp(S0.y,S1.y,Math.pow(k1,1.45));p.addScaledVector(Rr,Math.sin(k1*Math.PI)*16);
 const q0=e.clone().add(V(0,1.55,0)),q1=PLZ.clone().addScaledVector(DIR,900);q1.y=78;const d0=q0.sub(p).normalize(),d1=q1.sub(p).normalize();const kq=ss(seg(u,.26,.94));const q=p.clone().add(d0.lerp(d1,kq).multiplyScalar(50));look(p,q,lerp(36,58,ss(seg(u,.15,.9))));
}
// ================= TEXTOS =================
const NV='#0D2D5E',PAP='#FFF6E2',AM='#FFD21F';
function tx(s,x,y,px,font,col,a,o={}){if(a<=0)return;g2.save();g2.globalAlpha=a;g2.font=(o.w||'')+' '+px+'px '+font;if(o.ls)g2.letterSpacing=o.ls+'px';g2.textAlign='center';g2.translate(x,y);if(o.r)g2.rotate(o.r);if(o.s)g2.scale(o.s,o.s);g2.shadowColor='rgba(2,6,20,.85)';g2.shadowBlur=o.sb??34;g2.fillStyle=col;g2.fillText(s,0,0);g2.shadowBlur=o.sb2??10;g2.fillText(s,0,0);g2.restore()}
function lines(L,y,px,t,a,b,hl){const o=1-eI(seg(t,b-.28,b));if(t<a||t>b)return;L.forEach((s,i)=>{const p=eO(seg(t,a+i*.13,a+i*.13+.42));tx(s,540,y+i*px*1.16+(1-p)*46,px,'Anton',i===hl?AM:PAP,p*o,{ls:1})})}
function text(t){
 const g=(y0,y1,a)=>{const q=g2.createLinearGradient(0,y0,0,y1);q.addColorStop(0,'rgba(3,7,22,0)');q.addColorStop(.5,`rgba(3,7,22,${a})`);q.addColorStop(1,'rgba(3,7,22,0)');g2.fillStyle=q;g2.fillRect(0,y0,W,y1-y0)};
 lines(['¿VISTE ESO EN EL','CIELO DE HENDERSON?'],1390,112,t,-.35,2.62,1);
 lines(['PASÓ POR ARRIBA','DE LOS QUE TRILLAN'],300,104,t,3.9,6.45,1);
 lines(['POR ARRIBA','DE TU CASA'],300,124,t,6.75,9.9,1);
 lines(['Y BAJÓ EN LA PLAZA'],330,118,t,10.6,12.8,0);
 if(t>15.2){const a=seg(t,15.2,15.8);g(330,960,.38*a);
  const p=eO(seg(t,15.3,15.75));tx('FELIZ NAVIDAD,',540,486+(1-p)*50,122,'Anton',PAP,p,{ls:1});const p2=eO(seg(t,15.55,16.05));tx('HENDERSON',540,692+(1-p2)*50,206,'Anton',AM,p2,{ls:2,s:lerp(1.12,1,p2)});
  const p3=eO(seg(t,16.3,16.8));tx('Mandáselo al que este año',540,800+(1-p3)*24,74,'Caveat','#fff',p3,{w:700,r:-.02});tx('no pudo venir.',540,874+(1-p3)*24,74,'Caveat','#fff',p3,{w:700,r:-.02});
  const l=eO(seg(t,16.7,17.3));if(l>0){g(1150,1500,.5*l);g2.save();g2.globalAlpha=l;g2.shadowColor='rgba(0,0,0,.7)';g2.shadowBlur=20;const w=300,h=w*F.logo.naturalHeight/F.logo.naturalWidth;g2.drawImage(F.logo,540-w/2,1255,w,h);g2.restore();tx('Mapa: © OpenStreetMap · Overture · Copernicus',540,1425,26,'"DM Mono"','rgba(230,236,250,.92)',l,{sb:12})}}
}
// ================= CUADRO =================
function frame(t){
 const s=shot(t);U.uT.value=t;U.uLG.value=s==='B'?1.9:s==='D'?1:lerp(1,1.6,ss(seg(t,14.5,17)));
 cloudsA.visible=s==='A';cloudsB.visible=s==='B'&&t<6.5;F.world.visible=s!=='A';F.xt.visible=s!=='A';
 sky.material.uniforms.uMS.value=s==='A'?.098:s==='B'?.03:.045;sky.material.uniforms.uStar.value=s==='A'?.8:1;
 poseSleigh(t);camera(t);sky.position.copy(cam.position);
 // frente de encendido
 const e=V(ENT.x,0,ENT.z);U.uFront.value=s==='A'?-1e5:s==='B'?V(SLP.x-e.x,0,SLP.z-e.z).dot(DIR.clone().negate())+330:1e5;U.uAll.value=s==='D'||s==='E'?1:0;
 const xm=s==='B'?.0:.25+.75*seg(t,D1-.1,D1+.35)+.9*Math.exp(-Math.pow((t-D1-.25)/.25,2))+1.3*ss(seg(t,14.6,17));F.xs[0].value=s==='B'?.12:xm*1.0;F.lamps.material.uniforms.uGain.value=s==='B'?2.6:s==='D'?1:lerp(1,2.7,ss(seg(t,14.5,17)));F.gar.material.uniforms.uGain.value=s==='B'?.3:.15+.85*seg(t,D1,D1+.6);
 U.uSl.value.copy(SLP).addScaledVector(SLT,3);U.uSl.value.y+=s==='B'?1:3.2;U.uSlP.value=s==='B'?1.5:s==='D'?.75:.55*(1-.75*seg(t,14,16));
 // luz de relleno del trineo
 if(s==='A'){KEY.k.value.setRGB(.10,.075,.05);KEY.d.value.copy(MD).negate().add(V(0,.8,0)).normalize();KEY.r.value=1.7}
 else if(s==='B'){KEY.k.value.setRGB(.42,.30,.19);KEY.d.value.copy(cam.position).sub(SLP).normalize().add(V(0,.35,0)).normalize();KEY.r.value=.5}
 else{KEY.k.value.setRGB(.62,.42,.27);KEY.d.value.copy(cam.position).sub(SLP);KEY.d.value.y=9;KEY.d.value.normalize();if(s==='E'){KEY.d.value.set(LD.x*.8+.1,.75,LD.z*.9+.4).normalize()}KEY.r.value=.55}
 dustAt(t);dust.visible=s!=='E';
 const np=V(1.225,1.475,0).applyQuaternion(DE[8].quaternion).add(DE[8].position);F.nose.geometry.attributes.position.setXYZ(0,np.x,np.y,np.z);F.nose.geometry.attributes.position.needsUpdate=true;
 // sombra en el pasto
 F.sh.clear();if((s==='D'&&SLP.y<9)||(s==='E'&&t<17.6)){const add=m=>{const c=new T.Mesh(m.geometry,shM);c.matrixAutoUpdate=false;m.updateWorldMatrix(true,false);c.matrixWorld.copy(m.matrixWorld);c.matrix.copy(m.matrixWorld);c.frustumCulled=false;F.sh.add(c)};sled.children.forEach(add);DE.forEach(add)}
 // cosechadoras
 const hp=F.hl.geometry.attributes.position;HV.forEach((h,i)=>{const p=h.p.clone().addScaledVector(h.a,(t-4.8)*2.6);h.g.position.copy(p);h.g.rotation.y=Math.atan2(-h.a.z,h.a.x);h.g.visible=s==='B'&&t<7.5;U.uHv.value[i].set(p.x+h.a.x*7,p.z+h.a.z*7,h.a.x,h.a.z);const sd=V(-h.a.z,0,h.a.x);[[3.5,3.95,-1],[3.5,3.95,1],[3.5,3.95,-.4],[3.5,3.95,.4],[-3.2,3.2,-1],[-3.2,3.2,1]].forEach(([f,y,l],k)=>{const q=p.clone().addScaledVector(h.a,f*1.7).addScaledVector(sd,l*1.7);hp.setXYZ(i*6+k,q.x,y*1.7,q.z)});const d=F.hd[i];d.visible=h.g.visible;d.position.copy(p).addScaledVector(h.a,-15);d.position.y=7});hp.needsUpdate=true;F.hl.visible=s==='B'&&t<7.5;
 // el arbol y las casas lejanas no hacen falta en A
 U.uFogD.value=s==='B'?lerp(1/7000,1/5200,seg(t,3,6)):1/4200;
 R.setRenderTarget(RT);R.setClearColor(0x02040c,1);R.clear();R.render(scene,cam);
 let fl=0;if(t<.25)fl=0;fl+=.34*Math.exp(-Math.pow((t-2.75)/.14,2));
 if(s==='B')fl+=.10*Math.exp(-Math.pow((t-3.55)/.35,2));
 fl+=.26*Math.exp(-Math.pow((t-10.15)/.09,2));
 post(t,s==='A'?1.0:s==='B'?1.3:1.12,fl);
 g2.setTransform(1,0,0,1,0,0);g2.globalAlpha=1;g2.drawImage(gl,0,0,W,H);}
function full(t,n){const s=shot(t);if(s==='B'&&n>1&&t>2.9){const sh=.42/30;let k=0;const acc=full.c||(full.c=Object.assign(document.createElement('canvas'),{width:W,height:H}));const x=acc.getContext('2d');for(let i=0;i<n;i++){frame(Math.min(t+sh*(i/(n-1)-.5),10.149));x.globalAlpha=1/(i+1);x.drawImage(out,0,0)}g2.globalAlpha=1;g2.drawImage(acc,0,0)}else frame(t);if(!Q.has('notext'))text(t)}
window.DURATION=DUR;window.renderAt=(t)=>full(t,+(Q.get('mb')||1));window.grab=(q=.95)=>out.toDataURL('image/jpeg',q);
window.dbg={T,scene,cam,R,sled:()=>sled,look,frame,post,RT,V};
window.ready=init().then(()=>{if(!Q.has('export')){let t0=performance.now();const L=()=>{full(((performance.now()-t0)/1000)%DUR);requestAnimationFrame(L)};L()}});

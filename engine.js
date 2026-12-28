import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z), {sin,cos,PI,min,max,abs,floor,sqrt,exp,pow}=Math;
const clamp=(x,a=0,b=1)=>min(b,max(a,x)), lerp=(a,b,t)=>a+(b-a)*t, mix3=(a,b,t)=>a.map((v,i)=>lerp(v,b[i],t));
const hash=n=>{const s=sin(n*127.1+311.7)*43758.5453;return s-floor(s)};
const seg=(x,a,b)=>clamp((x-a)/(b-a));
function bez(x1,y1,x2,y2){return x=>{if(x<=0)return 0;if(x>=1)return 1;let a=0,b=1,t=x;for(let i=0;i<22;i++){t=(a+b)/2;const X=3*(1-t)*(1-t)*t*x1+3*(1-t)*t*t*x2+t*t*t;if(X<x)a=t;else b=t}return 3*(1-t)*(1-t)*t*y1+3*(1-t)*t*t*y2+t*t*t}}
const E={smooth:bez(.36,0,.6,1),slow:bez(.33,0,.78,1),settle:bez(.33,0,.28,1),snap:bez(.52,0,.5,1),out:bez(.1,.6,.3,1),io:bez(.42,0,.58,1),drift:x=>x};
const pop=x=>x<=0?0:x>=1?1:1+2.2*pow(x-1,3)+1.2*pow(x-1,2);
const T=window.TIMING, WORDS=T.words;
const norm=s=>s.toLowerCase().replace(/[^a-z0-9' ]/g,'');
const NW=WORDS.map(w=>norm(w[0]));
function cue(ph,nth=0){const p=norm(ph).split(' ');for(let i=0;i<NW.length;i++){if(p.every((q,k)=>NW[i+k]===q)&&nth--===0)return WORDS[i][1]}throw 'cue '+ph}

// ---------- renderer
const QW=window.QW||1080,QH=window.QH||1920;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setSize(QW,QH,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;
const S=new THREE.Scene(), cam=new THREE.PerspectiveCamera(55,9/16,.05,400);
S.fog=new THREE.Fog(0x141a2a,14,60);S.background=new THREE.Color(0x141a2a);
const sun=new THREE.DirectionalLight(0xfff0d8,3.3);sun.position.set(-9,17,13);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
Object.assign(sun.shadow.camera,{left:-11,right:11,top:12,bottom:-12,near:1,far:50});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;S.add(sun,sun.target);
S.add(new THREE.HemisphereLight(0xbfdcff,0x8a7f78,1.55));
const glow=new THREE.PointLight(0xff7a1a,0,7,1.6);S.add(glow);
// ---------- helpers
const mats={};const M=(c,o={})=>{const k=c+JSON.stringify(o);return mats[k]??=new THREE.MeshLambertMaterial({color:c,...o})};
const B=(c,o={})=>{const k='b'+c+JSON.stringify(o);return mats[k]??=new THREE.MeshBasicMaterial({color:c,...o})};
function outline(th){const m=new THREE.MeshBasicMaterial({color:0x0a0a0c,side:THREE.BackSide});m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normalize(normal)*'+th.toFixed(4)+';')};m.customProgramCacheKey=()=>'o'+th;return m}
const OL=outline(.014);
const rb=(w,h,d,r=.05)=>new RoundedBoxGeometry(w,h,d,3,min(r,w/2.01,h/2.01,d/2.01));
function me(g,m,p,x=0,y=0,z=0,ol=false){const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;if(ol)o.add(new THREE.Mesh(g,OL));p&&p.add(o);return o}
const box=(w,h,d)=>new THREE.BoxGeometry(w,h,d), cyl=(a,b,h,n=20)=>new THREE.CylinderGeometry(a,b,h,n), sph=(r,n=18)=>new THREE.SphereGeometry(r,n,n*.7|0);
const grp=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p&&p.add(g);return g};
function tex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}
function txt(x,s,X,Y,f,c,st,lw){x.font=f;x.textAlign='center';x.textBaseline='middle';if(st){x.lineJoin='round';x.lineWidth=lw;x.strokeStyle=st;x.strokeText(s,X,Y)}x.fillStyle=c;x.fillText(s,X,Y)}
const MF='900 ',FF='Montserrat';
// ---------- faces
const FACE={};
function drawFace(k){return tex(256,256,(x)=>{x.lineCap='round';x.lineJoin='round';
 const eye=(cx,cy,rx,ry,px,py,pr,lid=0)=>{x.save();x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fillStyle='#fff';x.fill();x.clip();x.beginPath();x.arc(cx+px,cy+py,pr,0,7);x.fillStyle='#111';x.fill();x.beginPath();x.arc(cx+px-pr*.3,cy+py-pr*.35,pr*.28,0,7);x.fillStyle='#fff';x.fill();if(lid){x.fillStyle='#e0a070';x.fillRect(cx-rx-4,cy-ry-4,rx*2+8,ry*2*lid+4);x.strokeStyle='#111';x.lineWidth=7;x.beginPath();x.moveTo(cx-rx,cy-ry+ry*2*lid);x.lineTo(cx+rx,cy-ry+ry*2*lid);x.stroke()}x.restore();x.lineWidth=7;x.strokeStyle='#111';x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.stroke()};
 const brow=(x1,y1,x2,y2,w=12)=>{x.lineWidth=w;x.strokeStyle='#3a2415';x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);x.stroke()};
 const mouth=(pts,w=8)=>{x.lineWidth=w;x.strokeStyle='#111';x.beginPath();x.moveTo(pts[0],pts[1]);x.quadraticCurveTo(...pts.slice(2));x.stroke()};
 const open=(cx,cy,rx,ry,teeth=1)=>{x.save();x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fillStyle='#4a0d12';x.fill();x.clip();if(teeth){x.fillStyle='#fff';x.fillRect(cx-rx,cy-ry,rx*2,ry*.42)}x.fillStyle='#ef6a74';x.beginPath();x.ellipse(cx,cy+ry*.8,rx*.7,ry*.5,0,0,7);x.fill();x.restore();x.lineWidth=8;x.strokeStyle='#111';x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.stroke()};
 if(k==='calm'){eye(80,110,25,31,3,3,13);eye(176,110,25,31,-3,3,13);brow(54,64,104,62);brow(152,62,202,64);mouth([96,186,128,204,160,184])}
 if(k==='whistle'){eye(80,110,25,31,6,-6,13);eye(176,110,25,31,6,-6,13);brow(54,58,104,54);brow(152,54,202,58);x.fillStyle='#4a0d12';x.beginPath();x.arc(134,190,13,0,7);x.fill();x.lineWidth=7;x.strokeStyle='#111';x.stroke()}
 if(k==='happy'){eye(80,108,26,33,2,0,15);eye(176,108,26,33,-2,0,15);brow(54,56,104,54);brow(152,54,202,56);open(128,188,44,30)}
 if(k==='cold'){eye(80,112,25,24,0,0,10,.35);eye(176,112,25,24,0,0,10,.35);brow(52,70,104,84);brow(152,84,204,70);x.lineWidth=8;x.strokeStyle='#111';x.fillStyle='#fff';x.beginPath();x.roundRect(88,172,80,32,8);x.fill();x.stroke();x.lineWidth=5;for(let i=1;i<5;i++){x.beginPath();x.moveTo(88+i*16,172);x.lineTo(88+i*16,204);x.stroke()}x.beginPath();x.moveTo(88,188);x.lineTo(168,188);x.stroke()}
 if(k==='scream'){eye(76,96,33,40,0,2,8);eye(180,96,33,40,0,2,8);brow(40,46,104,30);brow(152,30,216,46);open(128,196,48,46)}
 if(k==='worry'){eye(80,110,28,34,4,6,11);eye(176,110,28,34,4,6,11);brow(48,74,106,52);brow(150,52,208,74);x.lineWidth=9;x.strokeStyle='#111';x.beginPath();x.moveTo(90,196);for(let i=0;i<=6;i++)x.lineTo(90+i*13,196+(i%2?-9:6));x.stroke()}
 if(k==='dead'){eye(80,112,27,30,0,2,11,.42);eye(176,112,27,30,0,2,11,.42);brow(50,74,108,74);brow(148,74,206,74);mouth([92,194,128,194,164,194],9)}
 if(k==='brave'){eye(80,112,26,28,0,0,13,.22);eye(176,112,26,28,0,0,13,.22);brow(46,64,108,86,15);brow(148,86,210,64,15);mouth([90,192,136,206,170,180],9)}
 if(k==='smug'){eye(80,112,27,27,8,2,12,.45);eye(176,112,27,27,8,2,12,.45);brow(50,72,108,70);brow(148,52,206,60);mouth([96,190,140,212,176,174],9)}
 if(k==='sad'){eye(80,114,27,32,0,8,14);eye(176,114,27,32,0,8,14);brow(48,82,106,56);brow(150,56,208,82);mouth([92,204,128,176,164,204],9)}
 if(k==='push'){eye(80,112,28,18,0,0,8);eye(176,112,28,18,0,0,8);brow(46,72,108,96,15);brow(148,96,210,72,15);x.lineWidth=8;x.strokeStyle='#111';x.fillStyle='#fff';x.beginPath();x.roundRect(80,168,96,42,12);x.fill();x.stroke();x.lineWidth=5;x.beginPath();x.moveTo(80,189);x.lineTo(176,189);for(let i=1;i<5;i++){x.moveTo(80+i*19,168);x.lineTo(80+i*19,210)}x.stroke()}
 if(k==='dizzy'){for(const cx of[80,176]){x.fillStyle='#fff';x.beginPath();x.arc(cx,106,32,0,7);x.fill();x.lineWidth=7;x.strokeStyle='#111';x.stroke();x.lineWidth=5;x.beginPath();for(let a=0;a<14;a+=.3)x.lineTo(cx+cos(a)*a*1.9,106+sin(a)*a*1.9);x.stroke()}open(128,196,24,18,0)}
})}
const FM={};for(const k of['calm','whistle','happy','cold','scream','worry','dead','brave','smug','sad','push','dizzy']){FACE[k]=drawFace(k);FM[k]=new THREE.MeshBasicMaterial({map:FACE[k],transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2})}
// ---------- characters
const SKIN=0xe8a873;
const rigs=[];
function guy(o){const g=grp(S);const s=o.s||1;g.scale.setScalar(s);const r={g,hip:grp(g,0,.62,0)};
 const jk=M(o.jacket),pt=M(o.pants),sk=M(o.skin||SKIN);
 r.torso=me(rb(.66,.62,.4,.1),jk,r.hip,0,.31,0,true);
 if(o.puffer)for(const y of[-.2,-.02,.16])me(rb(.69,.035,.43,.015),M(o.puffer),r.torso,0,y,0);
 if(o.vest){me(rb(.44,.5,.04,.02),M(0xe0312b),r.torso,0,-.08,.2);me(rb(.12,.07,.02,.01),M(0xffffff),r.torso,.2,.12,.215)}
 r.head=grp(r.hip,0,.66,0);r.skull=me(rb(.54,.5,.5,.12),sk,r.head,0,.25,0,true);
 r.face=me(new THREE.PlaneGeometry(.47,.47),FM.calm,r.head,0,.225,.256);r.face.castShadow=false;
 if(o.beanie){const b=r.beanie=grp(r.head,0,.42,0);const d=me(new THREE.SphereGeometry(.31,20,12,0,7,0,PI/2),M(o.beanie),b,0,.05,0,true);d.scale.set(1,.85,.95);me(rb(.62,.13,.58,.06),M(o.band),b,0,.03,0,true);r.pom=me(sph(.095),M(0xffffff),b,0,.36,0,true)}
 if(o.cap){const b=grp(r.head,0,.44,0);const d=me(new THREE.SphereGeometry(.3,18,10,0,7,0,PI/2),M(o.cap),b,0,0,0,true);d.scale.set(1,.7,.95);me(rb(.46,.04,.3,.02),M(o.cap),b,0,.02,.3,true)}
 if(o.hair){const b=grp(r.head,0,.4,0);me(rb(.6,.24,.56,.1),M(o.hair),b,0,.05,-.02,true);me(rb(.6,.4,.18,.08),M(o.hair),b,0,-.12,-.22,true)}
 if(o.glasses){for(const x of[-.12,.12]){const t=me(new THREE.TorusGeometry(.095,.016,8,20),M(0x111111),r.head,x,.27,.275)}}
 r.arm=[];r.leg=[];for(const sd of[-1,1]){const a=grp(r.hip,sd*.42,.55,0);me(rb(.2,.46,.24,.08),jk,a,0,-.2,0,true);me(rb(.19,.18,.22,.07),o.glove?M(o.glove):sk,a,0,-.5,0,true);r.arm.push(a);const l=grp(g,sd*.17,.64,0);me(rb(.26,.5,.3,.07),pt,l,0,-.24,0,true);me(rb(.28,.16,.4,.06),M(o.shoe||0x2a2a30),l,0,-.55,.04,true);r.leg.push(l)}
 rigs.push(r);
 r.setFace=k=>{r.face.material=FM[k]};
 r.reset=()=>{g.visible=true;g.position.set(0,0,0);g.rotation.set(0,0,0);r.hip.position.set(0,.62,0);r.hip.rotation.set(0,0,0);r.head.rotation.set(0,0,0);r.head.scale.setScalar(1);r.arm.forEach((a,i)=>{a.quaternion.identity();a.scale.set(1,1,1);a.rotation.z=(i?1:-1)*.12});r.leg.forEach(l=>{l.rotation.set(0,0,0);l.position.y=.64});r.setFace('calm')};
 r.reach=(i,w)=>{g.updateMatrixWorld(true);const a=r.arm[i],l=r.hip.worldToLocal(w.clone()).sub(a.position);const d=l.length();a.quaternion.setFromUnitVectors(V(0,-1,0),l.normalize());a.scale.y=clamp(d/.55,.7,1.9)};
 r.walk=(p,amp=.7)=>{r.leg[0].rotation.x=sin(p)*amp;r.leg[1].rotation.x=-sin(p)*amp;r.arm[0].rotation.x=-sin(p)*amp;r.arm[1].rotation.x=sin(p)*amp;r.hip.position.y=.62+abs(cos(p))*.05};
 r.idle=t=>{r.hip.position.y=.62+sin(t*4)*.012;r.head.rotation.z=sin(t*2.3)*.035;r.head.rotation.x=sin(t*3.1)*.02};
 r.sit=()=>{r.leg.forEach(l=>l.rotation.x=-1.45)};
 return r}
const hero=guy({jacket:0xff7a1c,puffer:0xe05f08,pants:0x2f4a7a,beanie:0x16b6b0,band:0x0e8f8b,glove:SKIN});
const pal=guy({jacket:0xf4c52e,pants:0x4a4a55,hair:0x5a2f1a,s:.95});
const kid=guy({jacket:0xe84a8a,pants:0x3a3f8a,hair:0xd9a23a,s:.66});
const att=guy({jacket:0x2f9e4f,vest:1,pants:0x3b3b44,cap:0x2f9e4f,skin:0xa86a44,glasses:1});
// hog
const hog=(()=>{const g=grp(S),r={g};const br=M(0x6e4a33),dk=M(0x3a251a),pk=M(0xc98a78);r.b=grp(g,0,.42,0);me(rb(.56,.52,1,.18),br,r.b,0,0,0,true);
 for(let i=0;i<7;i++){const m=me(rb(.09,.17,.11,.03),dk,r.b,0,.3-.012*abs(i-2),.42-i*.13);m.rotation.x=-.3}
 r.h=grp(r.b,0,.1,.5);me(rb(.48,.46,.46,.13),br,r.h,0,0,.14,true);r.sn=me(cyl(.14,.17,.24,18),pk,r.h,0,-.08,.45,true);r.sn.rotation.x=PI/2;
 for(const s of[-1,1]){const n=me(sph(.03,10),dk,r.h,s*.05,-.08,.575);const tk=me(new THREE.ConeGeometry(.036,.17,10),M(0xfff6e0),r.h,s*.17,-.06,.47,true);tk.rotation.z=-s*.35;const e=me(sph(.072,14),B(0xffffff),r.h,s*.13,.1,.35,true);const p=me(sph(.036,10),M(0x111111),r.h,s*.125,.1,.408);const er=me(new THREE.ConeGeometry(.1,.2,4),br,r.h,s*.2,.27,.08,true);er.rotation.z=-s*.5;const w=me(rb(.15,.035,.05,.012),dk,r.h,s*.13,.2,.38);w.rotation.z=s*.25}
 r.leg=[];for(const [x,z]of[[-.17,.33],[.17,.33],[-.17,-.33],[.17,-.33]]){const l=grp(g,x,.26,z);me(rb(.15,.28,.17,.05),dk,l,0,-.12,0,true);r.leg.push(l)}
 r.tail=me(cyl(.018,.03,.28,8),dk,r.b,0,.1,-.58);r.tail.rotation.x=-.7;
 r.shades=grp(r.h,0,.1,.42);for(const s of[-1,1])me(rb(.19,.13,.05,.03),M(0x0c0c10),r.shades,s*.12,0,0);me(rb(.12,.03,.04,.01),M(0x0c0c10),r.shades,0,.03,0);
 r.phone=me(rb(.09,.2,.03,.015),M(0x15151a),r.h,.31,0,.15,true);
 r.bag=grp(r.h,0,-.16,.66);
 r.stick=grp(r.h,.17,-.12,.42);r.stick.rotation.y=.1;const st=me(cyl(.013,.013,.62,6),M(0x8a5a34),r.stick,.04,.13,.22);st.rotation.x=1.1;r.mm=me(cyl(.07,.07,.12,14),M(0xfffaf0),r.stick,.08,.3,.48,true);r.mm.rotation.x=1.1;
 r.reset=()=>{g.visible=false;g.position.set(0,0,0);g.rotation.set(0,0,0);g.scale.setScalar(1);r.h.rotation.set(0,0,0);r.b.position.y=.42;r.b.rotation.set(0,0,0);r.leg.forEach(l=>l.rotation.set(0,0,0));r.shades.visible=r.phone.visible=r.bag.visible=r.stick.visible=false};
 r.put=(x,z,ry=0,y=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.y=ry};r.walk=p=>{r.leg.forEach((l,i)=>l.rotation.x=sin(p+(i%3?PI:0))*.7);r.b.position.y=.42+abs(sin(p))*.03};return r})();
const chipTex=(a,b)=>tex(256,320,(x,w,h)=>{x.fillStyle=a;x.fillRect(0,0,w,h);x.fillStyle=b;x.beginPath();x.ellipse(128,150,108,70,-.2,0,7);x.fill();txt(x,'CHIPS',128,152,'italic 900 62px '+FF,'#fff','#222',10);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(0,0,w,18);x.fillRect(0,h-18,w,18)});
function chips(p,a,b){const g=grp(p);const m=new THREE.MeshLambertMaterial({map:chipTex(a,b)});me(rb(.3,.38,.13,.06),m,g,0,.19,0,true);const f=me(new THREE.PlaneGeometry(.28,.36),m,g,0,.19,.068);f.castShadow=false;return g}
const bag1=chips(S,'#e0312b','#ffc21c'),bag2=chips(S,'#2456d6','#ff8a1c');{const b=chips(hog.bag,'#e0312b','#ffc21c');b.position.set(0,-.2,.0);b.rotation.z=.25}
const soda=grp(S);me(cyl(.1,.075,.28,16),M(0xe0312b),soda,0,.14,0,true);me(cyl(.105,.105,.03,16),M(0xffffff),soda,0,.29,0,true);me(cyl(.012,.012,.2,6),M(0xffffff),soda,.02,.38,0);
// ---------- fx
const fg2=new THREE.LatheGeometry([[0,0],[.3,.08],[.42,.28],[.38,.5],[.24,.78],[.1,1.02],[0,1.25]].map(p=>new THREE.Vector2(...p)),12);
const FMAT=[0xff4a12,0xff8a18,0xffd23c,0xfff6c0].map((c,i)=>new THREE.MeshBasicMaterial({color:c,fog:false,side:i<3?THREE.BackSide:THREE.FrontSide}));
function Fire(n){const g=grp(S);const f=[];for(let i=0;i<n;i++)for(let k=0;k<4;k++){const m=new THREE.Mesh(fg2,FMAT[k]);g.add(m);f.push([m,i,k])}const sm=[];for(let i=0;i<7;i++){const m=new THREE.Mesh(sph(.2,10),new THREE.MeshLambertMaterial({color:0x4a4a50,transparent:true,opacity:.5,depthWrite:false}));g.add(m);sm.push(m)}
 return{g,up(t,pos,s,smoke=1,lean=0){g.visible=s>.001;if(!g.visible)return;g.position.set(...pos);g.scale.setScalar(s);f.forEach(([m,i,k])=>{const sp=1.5+hash(i)*.9,p=(t*sp+hash(i+7))%1,a=hash(i+3)*7+floor(t*sp+hash(i+7))*2.4;const rr=.17*(1-p)*(.4+hash(i));const q=sin(PI*pow(p,.55));m.position.set(cos(a)*rr+lean*p+sin(t*11+i)*.03*p,p*.62-.05+k*.012,sin(a)*rr+k*.004);m.scale.setScalar(max(.001,q*(.44-.105*k)*(.7+.5*hash(i+11))));m.scale.y*=1.35-.12*k;m.rotation.z=sin(t*13+i*2)*.18});
 sm.forEach((m,i)=>{const p=(t*.45+i/7)%1;m.position.set(sin(i*3+t)*.15+lean*p*1.6,.7+p*1.7,cos(i*5)*.1);m.scale.setScalar(.35+p*1.5);m.material.opacity=.42*smoke*sin(PI*p)})}}}
const fire=Fire(12),fire2=Fire(12),fire3=Fire(9),fire4=Fire(9),fire5=Fire(9);const fires=[fire,fire2,fire3,fire4,fire5];
const boltM=new THREE.MeshBasicMaterial({color:0xfff27a,fog:false}),boltB=new THREE.MeshBasicMaterial({color:0x58c8ff,fog:false});
const bolts=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.BufferGeometry(),boltM);m.visible=false;S.add(m);bolts.push(m)}let bi=0;
function bolt(a,b,t,th=.018,blue=0,amp=.16){if(bi>=10)return;const m=bolts[bi++];const sd=floor(t*20)+bi*17;const pts=[];const L=a.distanceTo(b);for(let i=0;i<=7;i++){const p=a.clone().lerp(b,i/7);if(i&&i<7)p.add(V((hash(sd+i)-.5),(hash(sd+i*3+1)-.5),(hash(sd+i*5+2)-.5)).multiplyScalar(L*amp*2));pts.push(p)}const cp=new THREE.CurvePath();for(let i=0;i<7;i++)cp.add(new THREE.LineCurve3(pts[i],pts[i+1]));m.geometry.dispose();m.geometry=new THREE.TubeGeometry(cp,28,th,5);m.material=blue?boltB:boltM;m.visible=true}
function arcs(g,t,n,s=.5,y=1,blue=1){for(let i=0;i<n;i++){const sd=floor(t*12)*3+i*7,a=hash(sd)*7,b=a+.8;const c=g.position;bolt(V(c.x+cos(a)*s,c.y+y+(hash(sd+1)-.5)*1.2,c.z+sin(a)*s),V(c.x+cos(b)*s*1.25,c.y+y+(hash(sd+2)-.5)*1.2,c.z+sin(b)*s*1.25),t+i,.012,blue)}}
const starT=tex(256,256,(x)=>{x.translate(128,128);x.beginPath();for(let i=0;i<24;i++){const r=i%2?52:i%4?92:124;x.lineTo(cos(i/24*2*PI)*r,sin(i/24*2*PI)*r)}x.closePath();x.fillStyle='#fff27a';x.fill();x.beginPath();for(let i=0;i<24;i++){const r=i%2?30:i%4?54:74;x.lineTo(cos(i/24*2*PI)*r,sin(i/24*2*PI)*r)}x.closePath();x.fillStyle='#fff';x.fill()});
const star=new THREE.Sprite(new THREE.SpriteMaterial({map:starT,depthTest:false,fog:false}));S.add(star);
const conf=new THREE.InstancedMesh(new THREE.PlaneGeometry(.08,.05),new THREE.MeshBasicMaterial({side:THREE.DoubleSide}),160);conf.frustumCulled=false;for(let i=0;i<160;i++)conf.setColorAt(i,new THREE.Color([0xff3b6b,0xffd23c,0x34d17a,0x3b9bff,0xff8a1c][i%5]));S.add(conf);
const puffs=[];for(let i=0;i<6;i++){const m=new THREE.Mesh(sph(.06,10),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.5,depthWrite:false}));S.add(m);puffs.push(m)}
function breath(t,p,d=[0,0,1]){puffs.forEach((m,i)=>{const q=(t*.9+i/6*.35)%1;m.visible=q<.7;m.position.set(p[0]+d[0]*q*.5,p[1]+q*.12,p[2]+d[2]*q*.5);m.scale.setScalar(.5+q*2.2);m.material.opacity=.45*(1-q/.7)})}
const mtx=new THREE.Object3D();
function confetti(s,on){conf.visible=on;if(!on)return;for(let i=0;i<160;i++){const a=hash(i)*7,sp=1+hash(i+1)*2.4,q=s;mtx.position.set(cos(a)*sp*(1-exp(-2*q))*.7-.1,.5+(3+hash(i+2)*2.4)*(1-exp(-2.2*q))/1.4-1.1*q*q*.7,.5+sin(a)*sp*(1-exp(-2*q))*.7);mtx.rotation.set(q*6+i,q*5+i*2,i);mtx.scale.setScalar(1);mtx.updateMatrix();conf.setMatrixAt(i,mtx.matrix)}mtx.rotation.set(0,0,0);conf.instanceMatrix.needsUpdate=true}
const lines=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.2+i*.14,.018,6,20,1.3),B(0xffffff,{fog:false}));S.add(m);lines.push(m)}
// ---------- per-frame state. ov.draw(X,t): extra 2D under the captions. ov.sun: light offset override
const ov={flash:0,tag:null,badge:null,shake:0,draw:null,sun:null};const cfg={base:()=>{},sun:[-4,9,8]};
function reset(t){[...rigs].forEach(r=>{r.reset();r.g.visible=false});hog.reset();fires.forEach(f=>f.g.visible=false);bolts.forEach(b=>b.visible=false);bi=0;star.visible=conf.visible=false;puffs.forEach(p=>p.visible=false);lines.forEach(l=>l.visible=false);bag1.visible=bag2.visible=soda.visible=false;glow.intensity=0;spkN=0;spkI.visible=false;dustM.forEach(m=>m.visible=false);Object.assign(ov,{flash:0,tag:null,badge:null,shake:0,draw:null,sun:null})}
// generic instanced sparks, dust and 2D stickers
const spkI=new THREE.InstancedMesh(box(.02,.16,.02),new THREE.MeshBasicMaterial({color:0xffd23c,fog:false}),240);spkI.frustumCulled=false;S.add(spkI);let spkN=0;const _q=new THREE.Quaternion();
function sparks(t,o,dir,n=80,sp=3,g=6,sz=1){for(let i=0;i<n&&spkN<240;i++){const life=.35+hash(i)*.25,a=((t/life+hash(i+9))%1)*life;const v=V(dir[0]+(hash(i+2)-.5)*1.1,dir[1]+(hash(i+3)-.5)*1.1,dir[2]+(hash(i+4)-.5)*1.1).multiplyScalar(sp*(.5+hash(i+5)));mtx.position.set(o[0]+v.x*a,o[1]+v.y*a-g*a*a/2,o[2]+v.z*a);v.y-=g*a;mtx.quaternion.setFromUnitVectors(V(0,1,0),v.normalize());mtx.scale.setScalar(sz*(1.3*(1-a/life)+.2));mtx.updateMatrix();spkI.setMatrixAt(spkN++,mtx.matrix)}spkI.count=spkN;spkI.visible=spkN>0;spkI.instanceMatrix.needsUpdate=true;mtx.quaternion.identity()}
const dustM=[];for(let i=0;i<14;i++){const m=new THREE.Mesh(sph(.14,10),new THREE.MeshBasicMaterial({color:0xe9e2d6,transparent:true,opacity:.6,depthWrite:false}));S.add(m);dustM.push(m)}
function dust(s,o,w=1){if(s<0||s>.7)return;dustM.forEach((m,i)=>{const a=i/14*2*PI,q=s/.7;m.visible=true;m.position.set(o[0]+cos(a)*w*(.4+E.out(q)*.8),o[1]+.08+q*.25*hash(i),o[2]+sin(a)*w*(.4+E.out(q)*.6));m.scale.setScalar((.5+hash(i)*.8)*(.5+q*1.4));m.material.opacity=.65*(1-q)})}
function mark(X,ok,k){if(k<=0)return;X.save();X.translate(540,300);X.scale(k,k);X.rotate(-.05);X.fillStyle='#0b0b0d';X.beginPath();X.arc(0,0,122,0,7);X.fill();X.fillStyle=ok?'#1fb65a':'#e81c1c';X.beginPath();X.arc(0,0,106,0,7);X.fill();X.strokeStyle='#fff';X.lineWidth=34;X.lineCap='round';X.lineJoin='round';X.beginPath();if(ok){X.moveTo(-50,4);X.lineTo(-14,42);X.lineTo(54,-40)}else{X.moveTo(-42,-42);X.lineTo(42,42);X.moveTo(42,-42);X.lineTo(-42,42)}X.stroke();X.restore()}
const wig=(t,a=.03,f=30)=>sin(t*f)*a;const D=.07;const SH=[];
const shot=(at,type,cam,fn,o={})=>SH.push({at,type,cam,fn,...o});
// ---------- camera
function camAt(sh,u){const k=sh.cam;let i=0;while(i<k.length-2&&u>k[i+1][0])i++;const a=k[i],b=k[i+1];const q=(E[b[4]]||E.io)(clamp((u-a[0])/(b[0]-a[0])));return{p:mix3(a[1],b[1],q),l:mix3(a[2],b[2],q),f:lerp(a[3],b[3],q)}}
const WO=.13,WI=.3;
function whipYaw(i,t){let y=0,z=0;const s=SH[i],n=SH[i+1];if(s.type==='whip'){const x=(t-s.at)/WI;if(x<1){const e=1-E.out(clamp(x));y+=-1.15*e*(i%2?1:-1);y+=.035*sin(PI*clamp((x-.45)/.55))*(i%2?1:-1)}}if(n&&n.type==='whip'){const x=(t-(n.at-WO))/WO;if(x>0)y+=1.0*x*x*((i+1)%2?1:-1)}return y}
function frameState(t){let i=0;while(i<SH.length-1&&t>=SH[i+1].at)i++;const sh=SH[i];SH.cur=sh;const s=t-sh.at,d=sh.end-sh.at,u=clamp(s/d);cfg.base(t);sh.fn(s,u,d,t);const c=camAt(sh,u);
 const still=sh.still;const hh=still?0:1;const p=V(...c.p),l=V(...c.l);p.x+=hh*(sin(t*1.3)*.014+sin(t*2.9)*.006)+ov.shake*sin(t*71);p.y+=hh*(sin(t*1.7+1)*.012)+ov.shake*sin(t*83+2);l.y+=ov.shake*.5*sin(t*67);
 cam.fov=c.f;cam.updateProjectionMatrix();cam.position.copy(p);cam.lookAt(l);const y=whipYaw(i,t);if(y)cam.rotateOnWorldAxis(V(0,1,0),y);if(ov.shake)cam.rotateZ(ov.shake*.4*sin(t*59));
 const f=V(...c.l),so=ov.sun||cfg.sun;sun.target.position.copy(f);sun.position.set(f.x+so[0],f.y+so[1],f.z+so[2]);frameState.y=y;return abs(y)>.03}
// ---------- 2D
const out=document.createElement('canvas');out.width=1080;out.height=1920;document.body.appendChild(out);const X=out.getContext('2d');
const CH=(()=>{const c=[];let g=[];const flush=()=>{if(g.length)c.push(g);g=[]};WORDS.forEach((w,i)=>{g.push(i);const e=/[.,!?:]$/.test(w[0])||/\.\.\.$/.test(w[0]);const len=g.map(k=>WORDS[k][0]).join(' ').length;const nx=WORDS[i+1];if(e||g.length>=3||len>=15||(nx&&len+nx[0].length>17))flush()});flush();return c})();
const clean=w=>w.replace(/[.,!?:]+$/,'').replace(/^$/,'');
function caption(t){let k=CH.findIndex((g,i)=>{const n=CH[i+1];return t<(n?WORDS[n[0]][1]-.03:1e9)});if(k<0||t<WORDS[CH[k][0]][1]-.06)return;const g=CH[k];const t0=WORDS[g[0]][1]-.03;const sc=lerp(.78,1,pop(seg(t,t0,t0+.13)));
 const ws=g.map(i=>clean(WORDS[i][0]));X.save();X.translate(540,1185);X.scale(sc,sc);X.font='italic 900 96px '+FF;X.textBaseline='middle';X.textAlign='left';X.lineJoin='round';const sp=26,wd=ws.map(w=>X.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);const fit=min(1,960/tot);X.scale(fit,fit);let x=-tot/2;g.forEach((i,j)=>{const act=t>=WORDS[i][1]-.03&&(j===g.length-1||t<WORDS[g[j+1]][1]-.03);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=10;X.shadowOffsetY=7;X.lineWidth=20;X.strokeStyle='#0b0b0d';X.strokeText(ws[j],x,0);X.shadowColor='transparent';X.fillStyle=act?'#ffe11f':'#fff';X.fillText(ws[j],x,0);x+=wd[j]+sp});X.restore()}
function overlay(t){if(ov.flash>0){X.fillStyle=`rgba(255,255,235,${ov.flash})`;X.fillRect(0,0,1080,1920)}
 if(ov.tag&&ov.tag[2]>0){const[a,c,k]=ov.tag;X.save();X.translate(540,300);X.rotate(-.06);X.scale(k,k);X.font='900 104px '+FF;const w=X.measureText(a).width+90;X.fillStyle='#0b0b0d';X.beginPath();X.roundRect(-w/2-10,-86,w+20,172,40);X.fill();X.fillStyle=c;X.beginPath();X.roundRect(-w/2,-76,w,152,32);X.fill();X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(a,0,6);X.restore()}
 if(ov.badge&&ov.badge[1]>0){X.save();X.translate(540,300);X.scale(ov.badge[1],ov.badge[1]);X.fillStyle='#0b0b0d';X.beginPath();X.arc(0,0,112,0,7);X.fill();X.fillStyle='#1fb65a';X.beginPath();X.arc(0,0,98,0,7);X.fill();X.font='900 150px '+FF;X.textAlign='center';X.textBaseline='middle';X.fillStyle='#fff';X.fillText(ov.badge[0],0,10);X.restore()}
 if(ov.draw)ov.draw(X,t);caption(t)}
const tc=document.createElement('canvas');tc.width=1080;tc.height=1920;const TX=tc.getContext('2d');
window.draw=(f,q=.92,n=5)=>{const t=f/30;const w=frameState(t);X.globalAlpha=1;
 if(!w||n<2){R.render(S,cam);X.drawImage(R.domElement,0,0,1080,1920)}
 else{const J=6;let m=0;for(let k=0;k<n;k++){const tt=t+(k/n)*.5/30;if(SH.findIndex(s=>s.at>t&&s.at<=tt)>=0)break;frameState(tt);const y0=frameState.y;R.render(S,cam);const F=1080/(2*Math.tan(Math.atan(Math.tan(cam.fov*PI/360)*.5625)));
   let y1=y0;{const t2=tt+.1/30;if(SH.findIndex(s=>s.at>t&&s.at<=t2)<0){let i=0;while(i<SH.length-1&&t2>=SH[i+1].at)i++;y1=whipYaw(i,t2)}else{let i=0;while(i<SH.length-1&&tt>=SH[i+1].at)i++;y1=y0+(y0-whipYaw(i,tt-.1/30))}}
   const dx=(y1-y0)*F;for(let j=0;j<J;j++){const x=dx*j/J;TX.globalAlpha=1;TX.setTransform(1,0,0,1,0,0);TX.globalAlpha=1/(j+1);TX.drawImage(R.domElement,x,0,1080,1920);if(abs(x)>=1){const e=abs(x);x>0?TX.drawImage(R.domElement,0,0,2*QW/1080,QH,0,0,e,1920):TX.drawImage(R.domElement,QW-2,0,2,QH,1080-e,0,e,1920)}}
   m++;X.globalAlpha=1/m;X.drawImage(tc,0,0)}X.globalAlpha=1;frameState(t)}
 overlay(t);return out.toDataURL('image/jpeg',q).split(',')[1]};


// ---------- start: call once after every shot() is registered
function start(o){Object.assign(cfg,o);SH.sort((a,b)=>a.at-b.at);SH.forEach((s,i)=>s.end=i<SH.length-1?SH[i+1].at:T.dur);window.SHOTS=SH.map(s=>[+s.at.toFixed(2),s.type,+(s.end-s.at).toFixed(2)]);window.ready=true}
export{THREE,V,sin,cos,PI,min,max,abs,floor,sqrt,exp,pow,clamp,lerp,mix3,hash,seg,bez,E,pop,T,WORDS,cue,R,S,cam,sun,glow,M,B,outline,OL,rb,me,box,cyl,sph,grp,tex,txt,FF,FM,SKIN,guy,hero,pal,kid,att,hog,chips,bag1,bag2,soda,Fire,fire,fire2,fire3,bolt,arcs,star,confetti,breath,lines,puffs,mtx,ov,cfg,reset,wig,sparks,dust,mark,D,SH,shot,start};

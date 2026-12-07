// La Lampara — pizza 3D che si compone con lo scroll (three.js, tutto procedurale)
import * as THREE from '../vendor/three.module.min.js';

const canvas = document.getElementById('pizza3d');

function rnd(seed){let s=seed;return()=>{s=(s*16807)%2147483647;return(s-1)/2147483646}}
const R = rnd(7);
const lerp=(a,b,t)=>a+(b-a)*t, clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const win=(p,a,b)=>clamp((p-a)/(b-a));

function tex(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}

function init(){
  const renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.05;
  renderer.outputColorSpace=THREE.SRGBColorSpace;
  const scene=new THREE.Scene();
  const cam=new THREE.PerspectiveCamera(34,1,.1,50);

  // luci: chiave calda, riempimento freddo, e il "forno"
  scene.add(new THREE.HemisphereLight(0xfff1dc,0x1a2430,1.1));
  const key=new THREE.DirectionalLight(0xffe2b8,2.6);key.position.set(2.5,4,2.2);scene.add(key);
  const rim=new THREE.DirectionalLight(0x9fc4ff,.9);rim.position.set(-3,2,-2.5);scene.add(rim);
  const oven=new THREE.PointLight(0xff7a2a,0,8,1.6);oven.position.set(0,1.1,.4);scene.add(oven);

  const pizza=new THREE.Group();scene.add(pizza);

  // --- impasto (lathe con cornicione gonfio e irregolare) ---
  const prof=[[0,0],[.5,0],[.95,.004],[1.03,.03],[1.06,.075],[1.04,.12],[.99,.145],[.94,.13],[.9,.085],[.87,.048],[.84,.04],[.5,.04],[0,.04]].map(p=>new THREE.Vector2(p[0],p[1]));
  const lg=new THREE.LatheGeometry(prof,160);
  const pos=lg.attributes.position,v=new THREE.Vector3();
  for(let i=0;i<pos.count;i++){v.fromBufferAttribute(pos,i);const r=Math.hypot(v.x,v.z);if(r<.8)continue;const a=Math.atan2(v.z,v.x);
    const n=1+.022*Math.sin(a*5+1.3)+.014*Math.sin(a*11+.4)+.008*Math.sin(a*23);
    const bump=1+.18*Math.max(0,Math.sin(a*7+2))*(v.y>.06?1:0);
    v.x*=n;v.z*=n;v.y*=bump;pos.setXYZ(i,v.x,v.y,v.z)}
  lg.computeVertexNormals();
  const doughMap=tex(1024,512,(g,w,h)=>{
    g.fillStyle='#e6bd7c';g.fillRect(0,0,w,h);
    for(let i=0;i<5000;i++){g.fillStyle=`rgba(${120+R()*80|0},${70+R()*50|0},${20+R()*30|0},${R()*.14})`;g.fillRect(R()*w,R()*h,R()*3+1,R()*3+1)}
    // bruciature del forno a legna sul cornicione (v alta = parte esterna del profilo)
    for(let i=0;i<260;i++){const x=R()*w,y=h*(.2+R()*.5),r=2+R()*9;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(40,20,8,.85)');gr.addColorStop(1,'rgba(60,30,10,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
    for(let i=0;i<120;i++){const x=R()*w,y=h*(.2+R()*.5),r=8+R()*18;const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(170,95,35,.5)');gr.addColorStop(1,'rgba(170,95,35,0)');g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  });
  doughMap.wrapS=THREE.RepeatWrapping;
  const doughMat=new THREE.MeshStandardMaterial({map:doughMap,roughness:.86,color:0xffffff});
  const dough=new THREE.Mesh(lg,doughMat);pizza.add(dough);

  // --- pomodoro ---
  const sg=new THREE.CircleGeometry(.87,128);
  const sp=sg.attributes.position;
  for(let i=1;i<sp.count;i++){v.fromBufferAttribute(sp,i);const r=Math.hypot(v.x,v.y);if(r>.85){const a=Math.atan2(v.y,v.x);const n=1-.04*Math.abs(Math.sin(a*6+.7))-.025*Math.abs(Math.sin(a*13));v.x*=n;v.y*=n;sp.setXYZ(i,v.x,v.y,0)}}
  const sauceMap=tex(512,512,(g,w,h)=>{
    g.fillStyle='#a8231a';g.fillRect(0,0,w,h);
    for(let i=0;i<900;i++){const x=R()*w,y=R()*h,r=4+R()*26;const c=R()<.5?'rgba(200,52,30,.18)':'rgba(110,14,10,.2)';g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
    for(let i=0;i<500;i++){g.fillStyle='rgba(255,140,90,.25)';g.fillRect(R()*w,R()*h,1.5,1.5)}
  });
  const sauce=new THREE.Mesh(sg,new THREE.MeshPhysicalMaterial({map:sauceMap,roughness:.42,clearcoat:.35,clearcoatRoughness:.5}));
  sauce.rotation.x=-Math.PI/2;sauce.position.y=.047;pizza.add(sauce);

  // --- ingredienti ---
  const items=[];
  function place(mesh,target,tRot,phase){
    const a=R()*Math.PI*2, rad=1.55+R()*.75;
    const start=new THREE.Vector3(Math.cos(a)*rad,.55+R()*1.25,Math.sin(a)*rad);
    const sRot=new THREE.Euler(R()*6,R()*6,R()*6);
    mesh.position.copy(start);pizza.add(mesh);
    items.push({mesh,start,target,sRot,tRot,phase,delay:R()*.35,spin:(R()-.5)*1.6,bob:R()*6});
  }
  function spots(n,rmin,rmax,minD,existing=[]){const out=[];let guard=0;while(out.length<n&&guard++<4000){const a=R()*Math.PI*2,r=Math.sqrt(lerp(rmin*rmin,rmax*rmax,R()));const p=new THREE.Vector2(Math.cos(a)*r,Math.sin(a)*r);if([...out,...existing].every(q=>q.distanceTo(p)>minD))out.push(p)}return out}

  // mozzarella / bufala: blob irregolari
  const mozzMat=new THREE.MeshPhysicalMaterial({color:0xf7f2e6,roughness:.5,sheen:.6,sheenColor:new THREE.Color(0xfff6e0),clearcoat:.15});
  const mz=spots(10,.06,.68,.27);
  mz.forEach(p=>{
    const g=new THREE.SphereGeometry(.115,32,20);const ps=g.attributes.position;const s1=R()*9,s2=R()*9;
    for(let i=0;i<ps.count;i++){v.fromBufferAttribute(ps,i);const k=1+.16*Math.sin(v.x*18+s1)*Math.cos(v.z*15+s2)+.06*Math.sin(v.y*30);v.multiplyScalar(k);ps.setXYZ(i,v.x,v.y,v.z)}
    g.computeVertexNormals();
    const m=new THREE.Mesh(g,mozzMat);const sc=.85+R()*.45;m.scale.set(sc*1.35,sc*.3,sc*1.2);
    place(m,new THREE.Vector3(p.x,.07,p.y),new THREE.Euler(0,R()*6,0),'mozz')});

  // pomodorini tagliati a metà
  const cutMap=tex(256,256,(g,w,h)=>{const c=w/2;g.fillStyle='#c6281d';g.fillRect(0,0,w,h);
    const gr=g.createRadialGradient(c,c,10,c,c,c);gr.addColorStop(0,'#f06a4d');gr.addColorStop(.55,'#d8382a');gr.addColorStop(.9,'#b01e15');gr.addColorStop(1,'#8e140e');g.fillStyle=gr;g.beginPath();g.arc(c,c,c,0,7);g.fill();
    for(let k=0;k<3;k++){const a=k*2.094+.5;g.save();g.translate(c+Math.cos(a)*52,c+Math.sin(a)*52);g.rotate(a);g.fillStyle='rgba(255,170,120,.55)';g.beginPath();g.ellipse(0,0,38,26,0,0,7);g.fill();
      for(let s=0;s<7;s++){g.fillStyle='#f4dca0';g.beginPath();g.ellipse((R()-.5)*44,(R()-.5)*26,5,3,R()*3,0,7);g.fill()}g.restore()}
    g.strokeStyle='rgba(255,200,170,.6)';g.lineWidth=5;for(let k=0;k<3;k++){const a=k*2.094+1.55;g.beginPath();g.moveTo(c,c);g.lineTo(c+Math.cos(a)*104,c+Math.sin(a)*104);g.stroke()}});
  const skinMat=new THREE.MeshPhysicalMaterial({color:0xc8261a,roughness:.22,clearcoat:.9,clearcoatRoughness:.15});
  const cutMat=new THREE.MeshStandardMaterial({map:cutMap,roughness:.35});
  spots(7,.12,.7,.2,mz).forEach(p=>{
    const t=new THREE.Group();const r=.085;
    const dome=new THREE.Mesh(new THREE.SphereGeometry(r,28,14,0,Math.PI*2,0,Math.PI/2),skinMat);dome.scale.y=.8;
    const face=new THREE.Mesh(new THREE.CircleGeometry(r,28),cutMat);face.rotation.x=Math.PI/2;face.position.y=-.001;
    t.add(dome,face);
    place(t,new THREE.Vector3(p.x,.05,p.y),new THREE.Euler(0,R()*6,0),'pomo')});

  // basilico: foglia con nervature, leggermente curva
  const leafMap=tex(256,512,(g,w,h)=>{const gr=g.createLinearGradient(0,0,w,0);gr.addColorStop(0,'#1f5e22');gr.addColorStop(.5,'#3f9a3a');gr.addColorStop(1,'#1f5e22');g.fillStyle=gr;g.fillRect(0,0,w,h);
    g.strokeStyle='rgba(170,230,140,.55)';g.lineWidth=5;g.beginPath();g.moveTo(w/2,h);g.lineTo(w/2,0);g.stroke();g.lineWidth=2.5;
    for(let k=1;k<7;k++){const y=h-k*h/7.5;g.beginPath();g.moveTo(w/2,y);g.quadraticCurveTo(w*.7,y-30,w*.95,y-70);g.moveTo(w/2,y);g.quadraticCurveTo(w*.3,y-30,w*.05,y-70);g.stroke()}});
  const leafShape=new THREE.Shape();leafShape.moveTo(0,0);leafShape.bezierCurveTo(.2,.08,.24,.42,0,.62);leafShape.bezierCurveTo(-.24,.42,-.2,.08,0,0);
  const leafMat=new THREE.MeshPhysicalMaterial({map:leafMap,roughness:.38,clearcoat:.4,side:THREE.DoubleSide});
  spots(6,.18,.66,.26,mz).forEach(p=>{
    const g=new THREE.ShapeGeometry(leafShape,24);const lp=g.attributes.position,uv=g.attributes.uv;
    for(let i=0;i<lp.count;i++){const x=lp.getX(i),y=lp.getY(i);uv.setXY(i,(x+.24)/.48,y/.62);lp.setZ(i,.12*Math.pow(x/.24,2)*.5+.05*Math.sin(y*5))}
    g.computeVertexNormals();g.translate(0,-.31,0);
    const m=new THREE.Mesh(g,leafMat);const s=.56+R()*.14;m.scale.setScalar(s);
    place(m,new THREE.Vector3(p.x,.095,p.y),new THREE.Euler(-Math.PI/2+.08,0,R()*6),'basil')});

  // ombra morbida
  const sh=new THREE.Mesh(new THREE.PlaneGeometry(3.4,3.4),new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,map:tex(256,256,(g,w,h)=>{const gr=g.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);gr.addColorStop(0,'rgba(0,0,0,.55)');gr.addColorStop(.55,'rgba(0,0,0,.2)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,w,h)})}));
  sh.rotation.x=-Math.PI/2;sh.position.y=-.02;scene.add(sh);

  // scintille del forno
  const N=160,sparkG=new THREE.BufferGeometry(),sparkP=new Float32Array(N*3),sparkS=[];
  for(let i=0;i<N;i++){sparkS.push({a:R()*6.28,r:.3+R()*1.2,y:R()*2,sp:.2+R()*.6});}
  sparkG.setAttribute('position',new THREE.BufferAttribute(sparkP,3));
  const sparkM=new THREE.PointsMaterial({color:0xffb25a,size:.028,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending});
  scene.add(new THREE.Points(sparkG,sparkM));

  // stato
  let P=0, target=0, drag=0, dragV=0, down=false, lx=0;
  window.__pizza={set:p=>{target=clamp(p)},ok:true};
  canvas.addEventListener('pointerdown',e=>{down=true;lx=e.clientX;canvas.setPointerCapture(e.pointerId)});
  canvas.addEventListener('pointermove',e=>{if(!down)return;dragV=(e.clientX-lx)*.008;lx=e.clientX});
  canvas.addEventListener('pointerup',()=>down=false);

  function resize(){const r=canvas.getBoundingClientRect();if(!r.width)return;renderer.setSize(r.width,r.height,false);cam.aspect=r.width/r.height;
    const narrow=cam.aspect<.75;cam.fov=narrow?46:34;cam.updateProjectionMatrix()}
  new ResizeObserver(resize).observe(canvas);resize();

  let visible=true;new IntersectionObserver(e=>visible=e[0].isIntersecting).observe(canvas);
  const baseCrust=new THREE.Color(0xffffff),baked=new THREE.Color(0xe2b98f),mozzBase=new THREE.Color(0xf7f2e6),mozzBaked=new THREE.Color(0xf3dfae);
  const clock=new THREE.Clock();
  (function loop(){requestAnimationFrame(loop);if(!visible)return;
    const t=clock.getElapsedTime();P+=(target-P)*.08;
    drag+=dragV;dragV*=.92;
    pizza.rotation.y=t*.18+drag;
    // impasto
    const d=ease(win(P,0,.14));dough.scale.setScalar(lerp(.72,1,d));dough.position.y=lerp(.25,0,d);
    // pomodoro che si stende
    const s=ease(win(P,.14,.3));sauce.scale.setScalar(Math.max(.001,s));sauce.visible=s>.002;
    const W={mozz:[.3,.5],pomo:[.5,.66],basil:[.66,.82]};
    items.forEach(it=>{const [a,b]=W[it.phase];const k=ease(win(P,a+it.delay*(b-a)*.6,b));
      const fl=1-k;const by=Math.sin(t*1.3+it.bob)*.06*fl;
      it.mesh.position.set(lerp(it.start.x,it.target.x,k),lerp(it.start.y,it.target.y,k)+by+Math.sin(k*Math.PI)*.35,lerp(it.start.z,it.target.z,k));
      it.mesh.rotation.set(lerp(it.sRot.x+t*it.spin*fl,it.tRot.x,k),lerp(it.sRot.y+t*it.spin*.7*fl,it.tRot.y,k),lerp(it.sRot.z,it.tRot.z,k))});
    // forno
    const f=ease(win(P,.82,1));
    oven.intensity=f*7;doughMat.color.copy(baseCrust).lerp(baked,f*.6);mozzMat.color.copy(mozzBase).lerp(mozzBaked,f*.7);
    sparkM.opacity=f*.9;
    for(let i=0;i<N;i++){const S=sparkS[i];const y=(S.y+t*S.sp)%2.2;sparkP[i*3]=Math.cos(S.a+t*.2)*S.r*(1+y*.3);sparkP[i*3+1]=y-.1;sparkP[i*3+2]=Math.sin(S.a+t*.2)*S.r*(1+y*.3)}
    sparkG.attributes.position.needsUpdate=true;
    // camera: dall'alto al tre quarti
    const narrow=cam.aspect<.75, dist=narrow?4.3:3.45+Math.max(0,1-cam.aspect)*3.2;
    const el=lerp(.95,.62,ease(win(P,.0,1)));
    cam.position.set(0,Math.sin(el)*dist,Math.cos(el)*dist);cam.lookAt(0,narrow?.25:.18,0);
    renderer.render(scene,cam)})();
}

if (canvas) init();

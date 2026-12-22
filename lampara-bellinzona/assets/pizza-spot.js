/* La Lampara — "spot" della pizza vista dall'alto, composta dal vivo a strati.
   Livelli: tavolo, pala, pizza (cruda → pomodoro → cotta), mozzarella e basilico che cadono,
   luce e fiamme del forno, faville, fumo. Tutto guidato dallo scorrimento (set(p), p da 0 a 1). */
(function(){
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), L=(a,b,t)=>a+(b-a)*t;
const E=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;            // ease in-out
const EO=t=>1-Math.pow(1-t,3);                              // ease out
const W=(p,a,b)=>C((p-a)/(b-a));

/* tempi (p da 0 a 1) */
const T={sauce:[.05,.17], mozz:[.17,.33], basil:[.29,.40], into:[.42,.52], bake:[.52,.74], out:[.74,.84], smoke:[.76,1]};

window.PizzaSpot=function(canvas,base){
  const g=canvas.getContext('2d');
  const img={},ok=i=>i&&i.complete&&i.naturalWidth;
  let scene=null,P=0,ready=false,onReady=null,tbl=null;
  const load=(k,src)=>new Promise(r=>{const i=new Image();i.decoding='async';i.onload=()=>r();i.onerror=()=>r();i.src=base+src;img[k]=i});
  const sauce=document.createElement('canvas'),sg=sauce.getContext('2d');let sauceAt=-1;

  fetch(base+'scena.json').then(r=>r.json()).then(async s=>{
    scene=s;
    const L1=['p1','p2','pala','pala-ombra','pizza-ombra'].map(k=>load(k,k+'.webp'));
    await Promise.all(L1);ready=true;draw();
    const L2=[...s.mozz.map(m=>m.n),...s.basil.map(b=>b.n),'p3','p4','fuoco-lato','faville','fumo'].map(k=>load(k,k+'.webp'));
    await Promise.all(L2);draw();onReady&&onReady();
  });
  const tex=new Image();tex.src=base+'../img/legno.webp';tex.onload=()=>{tbl=null;draw()};

  function size(){const r=canvas.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);canvas.width=Math.round(r.width*d);canvas.height=Math.round(r.height*d);tbl=null;draw()}

  /* tavolo: legno scuro + vignettatura, calcolato una volta per misura */
  function table(cw,ch){
    if(tbl&&tbl.width===cw&&tbl.height===ch)return tbl;
    tbl=document.createElement('canvas');tbl.width=cw;tbl.height=ch;const t=tbl.getContext('2d');
    t.fillStyle='#120c08';t.fillRect(0,0,cw,ch);
    if(tex.naturalWidth){const s=Math.max(cw,ch)/tex.naturalWidth*1.05;t.globalAlpha=.9;t.drawImage(tex,(cw-tex.naturalWidth*s)/2,(ch-tex.naturalHeight*s)/2,tex.naturalWidth*s,tex.naturalHeight*s);t.globalAlpha=1}
    const v=t.createRadialGradient(cw*.45,ch*.42,Math.min(cw,ch)*.15,cw*.5,ch*.5,Math.hypot(cw,ch)*.62);
    v.addColorStop(0,'rgba(255,214,160,.10)');v.addColorStop(.55,'rgba(10,6,4,.15)');v.addColorStop(1,'rgba(6,4,3,.85)');t.fillStyle=v;t.fillRect(0,0,cw,ch);
    return tbl;
  }
  /* pomodoro che si stende dal centro, bordo irregolare e morbido */
  function sauceLayer(s){
    const im=img.p2,n=im.naturalWidth;if(sauce.width!==n){sauce.width=sauce.height=n;sauceAt=-1}
    if(Math.abs(s-sauceAt)<.002)return sauce;sauceAt=s;
    sg.clearRect(0,0,n,n);sg.globalCompositeOperation='source-over';
    const R=n/2*L(.04,1.05,s),c=n/2;
    for(let k=6;k>=0;k--){sg.globalAlpha=k===0?1:.14;sg.beginPath();
      for(let i=0;i<=120;i++){const a=i/120*Math.PI*2,w=1+.045*Math.sin(a*5+1.1+s*3)+.028*Math.sin(a*11+.3)+.015*Math.sin(a*23+2),r=R*w+k*n*.004;
        i?sg.lineTo(c+Math.cos(a)*r,c+Math.sin(a)*r):sg.moveTo(c+Math.cos(a)*r,c+Math.sin(a)*r)}
      sg.fill()}
    sg.globalAlpha=1;sg.globalCompositeOperation='source-in';sg.drawImage(im,0,0);sg.globalCompositeOperation='source-over';
    return sauce;
  }
  function piece(it,U,q,isB,tm){ // ingrediente che cade e si posa (coordinate locali della pizza)
    const im=img[it.n];if(!ok(im)||q<=0)return;
    const h=Math.pow(1-EO(q),1.6), w=it.w*U*(1+h*.85), hh=w*im.naturalHeight/im.naturalWidth;
    const x=it.x*U+h*U*.10*Math.cos(it.r*3), y=it.y*U-h*U*.55;
    const rot=it.r+(isB?0:0)+h*(isB?1.6:2.2)*(it.x>0?1:-1);
    const land=q>.86?Math.sin((q-.86)/.14*Math.PI)*.035:0;
    g.save();g.translate(x,y);g.rotate(rot);g.scale(1+land,1-land*.6);
    g.shadowColor='rgba(8,4,2,'+(.55-h*.25)+')';g.shadowBlur=U*(.012+h*.09);g.shadowOffsetX=U*(.008+h*.10);g.shadowOffsetY=U*(.014+h*.16);
    g.globalAlpha=C(q*5);
    const ax=isB?it.cx:.5,ay=isB?it.cy:.5;
    g.drawImage(im,-w*ax,-hh*ay,w,hh);g.restore();
  }

  function draw(now){
    if(!ready)return;const cw=canvas.width,ch=canvas.height;if(!cw)return;
    const p=P,t=(now||performance.now())/1000;
    g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';
    g.drawImage(table(cw,ch),0,0);

    const inO=E(W(p,...T.into)), outO=E(W(p,...T.out)), oven=inO*(1-outO);   // dentro al forno
    const bake=E(W(p,...T.bake));
    const U=Math.min(cw*.36,ch*.34)*L(1,.9,oven)*L(1,1.02,W(p,.84,1));            // metà lato pizza
    const cx=cw*.5-U*.12, cy=ch*.5-U*.14-oven*ch*.05;
    const spin=(-10+p*34)*Math.PI/180+Math.sin(t*.35)*.004;

    // ombre in spazio schermo (luce fissa in alto a sinistra)
    const pa=img.pala,sc=scene.pala;
    const ps=(.98*1.14*U)/(sc.r*pa.naturalWidth);                              // scala pala
    const pw=pa.naturalWidth*ps,ph=pa.naturalHeight*ps;
    function group(dx,dy,fn){g.save();g.translate(cx+dx,cy+dy);g.rotate(spin+Math.PI/2);fn();g.restore()}
    group(U*.05,U*.08,()=>{g.globalAlpha=.75;g.drawImage(img['pala-ombra'],-pw*sc.cx,-ph*sc.cy,pw,ph);g.globalAlpha=1});
    group(0,0,()=>{g.drawImage(pa,-pw*sc.cx,-ph*sc.cy,pw,ph)});
    // pizza (gruppo ruotato; la pizza segue la stessa rotazione della pala)
    g.save();g.translate(cx,cy);g.rotate(spin);
    const pr=U*1.0;
    g.globalAlpha=.6;g.drawImage(img['pizza-ombra'],-pr*1.04+U*.02,-pr*1.04+U*.035,pr*2.08,pr*2.08);g.globalAlpha=1;
    const rise=1+bake*.012;g.scale(rise,rise);
    g.drawImage(img.p1,-U,-U,2*U,2*U);
    const sp=W(p,...T.sauce);
    if(sp>=1)g.drawImage(img.p2,-U,-U,2*U,2*U);else if(sp>0)g.drawImage(sauceLayer(EO(sp)),-U,-U,2*U,2*U);
    // cottura: prima il cornicione (p3), poi mozzarella e basilico si fondono nella foto finale (p4)
    const b1=C(bake/.65), b2=E(W(bake,.3,.95));
    if(b1>0&&ok(img.p3)){g.globalAlpha=b1;g.drawImage(img.p3,-U,-U,2*U,2*U);g.globalAlpha=1}
    // ingredienti
    const mz=scene.mozz,bs=scene.basil;
    mz.forEach((it,i)=>{const a=T.mozz[0]+i/mz.length*(T.mozz[1]-T.mozz[0])*.62,q=W(p,a,a+(T.mozz[1]-T.mozz[0])*.38);
      if(q<=0)return;g.save();const melt=W(bake,.25,.85);if(melt>0){g.globalAlpha=1-E(melt);const s=1+melt*.28;g.scale(1,1);it=Object.assign({},it,{w:it.w*s})}
      if(g.globalAlpha>.01)piece(it,U,q,false,t);g.restore()});
    bs.forEach((it,i)=>{const a=T.basil[0]+i/bs.length*(T.basil[1]-T.basil[0])*.55,q=W(p,a,a+(T.basil[1]-T.basil[0])*.45);
      if(q<=0)return;g.save();const f=W(bake,.4,.95);if(f>0)g.globalAlpha=1-E(f);if(g.globalAlpha>.01)piece(it,U,q,true,t);g.restore()});
    if(b2>0&&ok(img.p4)){g.globalAlpha=b2;g.drawImage(img.p4,-U,-U,2*U,2*U);g.globalAlpha=1}
    g.restore();

    // ---------- luce ----------
    const fl=1+.10*Math.sin(t*9.1)+.07*Math.sin(t*17.3+1)+.05*Math.sin(t*4.2);
    if(oven>.001){
      // tinta calda del forno sulla scena
      g.globalCompositeOperation='multiply';g.fillStyle='rgba(255,'+Math.round(L(255,170,oven))+','+Math.round(L(255,110,oven))+',1)';g.fillRect(0,0,cw,ch);
      // buio ai bordi
      g.globalCompositeOperation='source-over';
      const v=g.createRadialGradient(cx,cy,U*.9,cx,cy,Math.hypot(cw,ch)*.6);v.addColorStop(0,'rgba(8,3,1,0)');v.addColorStop(1,'rgba(8,3,1,'+(.85*oven)+')');g.fillStyle=v;g.fillRect(0,0,cw,ch);
      // bagliore del fuoco (da sinistra, tremolante)
      g.globalCompositeOperation='screen';
      const gx=cw*-.05,gy=ch*.45,gr=g.createRadialGradient(gx,gy,10,gx,gy,Math.max(cw,ch)*.95);
      gr.addColorStop(0,'rgba(255,140,50,'+(.55*oven*fl)+')');gr.addColorStop(.45,'rgba(255,100,30,'+(.2*oven*fl)+')');gr.addColorStop(1,'rgba(255,90,20,0)');g.fillStyle=gr;g.fillRect(0,0,cw,ch);
      // fiamme sfocate che entrano dal lato, come nella volta del forno
      const F=img['fuoco-lato'];if(ok(F)){const fw=cw*.42*(1+.05*Math.sin(t*6.3)),fh=ch*1.2;g.globalAlpha=oven;
        g.drawImage(F,-fw*.12+Math.sin(t*2.1)*cw*.006,(ch-fh)/2+Math.sin(t*1.3)*ch*.01,fw,fh);}
      // faville che salgono
      const B=img.faville;if(ok(B)){const bw=cw*1.15,bh=bw*.375,cyc=(t*.05)%1;
        for(let k=0;k<2;k++){const y=ch*.8-((cyc+k*.5)%1)*ch*1.2;g.globalAlpha=.38*oven*Math.sin(((cyc+k*.5)%1)*Math.PI);g.drawImage(B,-cw*.07,y-bh/2,bw,bh)}}
      g.globalAlpha=1;
      g.globalCompositeOperation='source-over';
    }
    // fumo che sale dalla pizza appena sfornata
    const sm=W(p,...T.smoke)*(1-W(p,.97,1)*.0);
    if(sm>0&&ok(img.fumo)){const a=Math.sin(Math.min(1,sm*1.4)*Math.PI*.5)*(1-W(p,.9,1)*.6);
      g.save();g.globalCompositeOperation='screen';g.globalAlpha=.5*a;const fw=U*2.2,fh=fw*.5625;
      g.translate(cx,cy-sm*U*.35);g.rotate(-.25+Math.sin(t*.4)*.03);g.drawImage(img.fumo,-fw/2,-fh*.55,fw,fh);g.restore()}
    // luce da studio: riflesso morbido in alto a sinistra
    g.globalCompositeOperation='soft-light';g.globalAlpha=.35*(1-oven);
    const st=g.createRadialGradient(cw*.3,ch*.25,10,cw*.3,ch*.25,Math.max(cw,ch)*.8);st.addColorStop(0,'#fff6e8');st.addColorStop(1,'#5a3a24');g.fillStyle=st;g.fillRect(0,0,cw,ch);
    g.globalAlpha=1;g.globalCompositeOperation='source-over';
  }
  let raf=0,last=-1;
  function loop(now){raf=requestAnimationFrame(loop);const inO=W(P,T.into[0]-.02,T.out[1]+.02);const anim=(inO>0&&inO<1)||(P>T.smoke[0]&&P<1);if(anim||P!==last){last=P;draw(now)}}
  return{set(p){P=C(p)},start(){if(!raf)raf=requestAnimationFrame(loop)},stop(){cancelAnimationFrame(raf);raf=0},resize:size,ready:f=>onReady=f,draw};
};
})();

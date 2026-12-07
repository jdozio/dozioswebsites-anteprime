(function(){
  const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
  const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
  const hdr=$('.hdr'), hero=$('.hero'), helm=$('.helm'), mbar=$('.mbar');
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const G=window.gsap, ST=window.ScrollTrigger;
  const mob=innerWidth<700;

  /* scorrimento morbido */
  let lenis=null;
  if(G&&ST){G.registerPlugin(ST);
    if(window.Lenis&&!reduce){lenis=new Lenis({lerp:.11,wheelMultiplier:1});lenis.on('scroll',ST.update);G.ticker.add(t=>lenis.raf(t*1000));G.ticker.lagSmoothing(0)}
  }
  function go(hash){const el=$(hash);if(!el)return;if(lenis)lenis.scrollTo(el,{offset:hash==='#top'?0:-60,duration:1.4});else el.scrollIntoView({behavior:'smooth'})}
  $$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const h=a.getAttribute('href');if(h.length>1&&$(h)){e.preventDefault();document.body.classList.remove('menu-open');go(h)}}));

  /* menu mobile */
  const burger=$('.burger');
  if(burger){burger.addEventListener('click',()=>document.body.classList.toggle('menu-open'));
    $$('.nav a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('menu-open')));}

  /* scroll: header, timone che gira, barra mobile */
  const wheels=$$('[data-spin]');
  const ring=helm?$('circle',helm):null;
  function onScroll(){
    const y=scrollY, h=document.documentElement.scrollHeight-innerHeight;
    const lim=hero?hero.offsetHeight-90:40;
    hdr&&hdr.classList.toggle('solid',y>lim||!hero);
    helm&&helm.classList.toggle('on',y>innerHeight*.6);
    mbar&&mbar.classList.toggle('on',y>innerHeight*.5);
    const rot=y*.18;
    wheels.forEach(w=>w.style.transform='rotate('+rot+'deg)');
    if(ring) ring.style.strokeDashoffset=194.8*(1-Math.min(1,y/h));
  }
  addEventListener('scroll',onScroll,{passive:true});onScroll();
  helm&&helm.addEventListener('click',()=>lenis?lenis.scrollTo(0,{duration:1.6}):scrollTo({top:0,behavior:'smooth'}));

  /* HERO: la lampara — la luce resta ferma sul fuoco della barca, e tremola come una fiamma */
  if(hero){
    const ph=$('.ph.lit',hero), hz=$('.hz',hero);
    let IW,IH,FX,FY,fx=0,fy=0; // posizione del fuoco nella foto
    function place(){if(!ph)return;const v=innerWidth<=640;IW=v?941:1536;IH=v?1672:1024;FX=v?.247:.541;FY=v?.235:.392;const W=ph.offsetWidth,H=ph.offsetHeight;const s=Math.max(W/IW,H/IH),dw=IW*s,dh=IH*s;
      const bp=getComputedStyle(ph).backgroundPosition.split(' ').map(v=>parseFloat(v)/100);
      fx=(W-dw)*bp[0]+FX*dw;fy=(H-dh)*bp[1]+FY*dh;
      hero.style.setProperty('--x',fx+'px');hero.style.setProperty('--y',fy+'px');
      hero.style.setProperty('--gx',fx+'px');hero.style.setProperty('--gy',(fy+hz.offsetTop)+'px');}
    place();addEventListener('resize',place);addEventListener('load',place);
    const base=mob?170:280;const t0=performance.now();
    (function loop(now){const t=(now-t0)/1000;
      const f=1+.05*Math.sin(t*7.3)+.035*Math.sin(t*13.1+1)+.025*Math.sin(t*3.1);
      hero.style.setProperty('--rad',(base*f).toFixed(1)+'px');
      if(!reduce) requestAnimationFrame(loop);})(performance.now());
  }

  /* apertura */
  function intro(){
    document.body.classList.remove('loading');
    if(!G||!hero||!hero.classList.contains('hero2'))return;
    const tl=G.timeline({delay:.35});
    tl.to('.hero2 h1 .ln>span',{y:0,duration:1.3,ease:'expo.out',stagger:.12})
      .to('.hero2 .h-rise',{opacity:1,y:0,duration:1,ease:'power3.out',stagger:.1},'-=.9')
      .from('.hero2 .hz',{scale:1.12,duration:2.4,ease:'power2.out'},0);
  }
  if($('.loader')){let done=false;const f=()=>{if(!done){done=true;intro()}};addEventListener('load',()=>setTimeout(f,350));setTimeout(f,3200)}

  /* reveal semplici */
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  $$('.rv').forEach(el=>{el.style.transitionProperty='opacity,transform';el.style.transitionDuration='1.1s';el.style.transitionTimingFunction='cubic-bezier(.2,.7,.2,1)';io.observe(el)});

  if(G&&ST){
    /* hero: la barca si allontana */
    if($('.hero2')) G.to('.hero2 .hz',{yPercent:14,ease:'none',scrollTrigger:{trigger:'.hero2',start:'top top',end:'bottom top',scrub:true}});

    /* titoli: parole che salgono */
    $$('.wsplit').forEach(h=>{
      const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.appendChild(document.createTextNode(w));return}const o=document.createElement('span');o.className='wd';const i=document.createElement('span');i.textContent=w;o.appendChild(i);f.appendChild(o)});c.replaceWith(f)}else walk(c)})};
      walk(h);
      G.to($$('.wd>span',h),{y:0,duration:1.1,ease:'expo.out',stagger:.06,scrollTrigger:{trigger:h,start:'top 85%'}});
    });

    /* manifesto: le parole si accendono una a una */
    const lu=$('.lightup');
    if(lu){const words=lu.textContent.trim().split(/\s+/);lu.innerHTML=words.map(w=>'<span class="w">'+w+'</span>').join(' ');
      const ws=$$('.w',lu);
      ST.create({trigger:lu,start:'top 78%',end:'bottom 42%',scrub:true,onUpdate:s=>{const n=Math.round(s.progress*ws.length);ws.forEach((w,i)=>{w.classList.toggle('lit',i<n);w.classList.toggle('hot',i<n&&i>=n-3)})}});
    }

    /* parallax */
    $$('[data-par]').forEach(el=>{const v=+el.dataset.par;G.fromTo(el.querySelector('img')||el,{yPercent:-v},{yPercent:v,ease:'none',scrollTrigger:{trigger:el,start:'top bottom',end:'bottom top',scrub:true}})});

    /* GIORNATA: il cielo passa dall'alba alla notte */
    const day=$('.day2');
    if(day){
      const frames=$$('.fr',day), chs=$$('.ch',day), hh=$('.hh',day), mm=$('.mm',day), sun=$('.sun',day), path=$('.arc-path',day), L=path.getTotalLength();
      frames[0].classList.add('first');
      const K=[[0,'#f0c29c','#f6e2c8'],[.3,'#f3e9d8','#eadcc6'],[.58,'#d9824a','#4a2418'],[.8,'#141b22','#0f0c0a'],[1,'#0b0d10','#070505']];
      const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)), mix=(a,b,t)=>{a=hex(a);b=hex(b);return'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(',')+')'};
      function sky(p){for(let i=0;i<K.length-1;i++){if(p<=K[i+1][0]){const t=(p-K[i][0])/(K[i+1][0]-K[i][0]);day.style.setProperty('--s1',mix(K[i][1],K[i+1][1],t));day.style.setProperty('--s2',mix(K[i][2],K[i+1][2],t));return}}}
      const B=[0,.26,.52,.76];
      function upd(p){
        sky(p);day.style.setProperty('--st',clamp((p-.66)/.2));
        day.classList.toggle('night',p>.47);
        const mins=Math.round((7*60+p*17*60)/30)*30, H=Math.floor(mins/60);
        hh.textContent=String(H).padStart(2,'0');mm.textContent=String(mins%60).padStart(2,'0');
        const pt=path.getPointAtLength(L*p);sun.setAttribute('cx',pt.x);sun.setAttribute('cy',pt.y);
        sun.style.fill=p>.66?'#F3ECE0':'';
        let k=0;B.forEach((b,i)=>{if(p>=b)k=i});chs.forEach((c,i)=>c.classList.toggle('on',i===k));
        frames.forEach((f,i)=>{const im=f.querySelector('img');if(!i){im.style.transform='scale('+(1.12-.12*clamp(p/.26))+')';return}
          const loc=clamp((p-(B[i]-.1))/.14);f.style.clipPath='inset('+((1-loc)*100)+'% 0 0 0)';im.style.transform='scale('+(1.12-.12*clamp((p-B[i]+.1)/.3))+')'});
      }
      upd(0);
      ST.create({trigger:day,start:'top top',end:'+=320%',pin:true,scrub:true,onUpdate:s=>upd(s.progress)});
    }

    /* scorrimento orizzontale dei piatti */
    const hs=$('.hscroll');
    if(hs){const tr=$('.hs-track',hs);const dist=()=>Math.max(0,tr.scrollWidth-innerWidth);
      G.to(tr,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:hs,start:'top top',end:()=>'+='+dist(),pin:true,scrub:true,invalidateOnRefresh:true}})}

    /* PIZZA: sequenza di fotogrammi legata allo scorrimento */
    const fo=$('.forno');
    if(fo){
      const cv=$('#forno-seq',fo), g=cv.getContext('2d'), steps=$$('.steps li',fo), bar=$('.bar span',fo), ld=$('.loading-seq',fo);
      const N=110, dir=(innerWidth<700?'seq/s/':'seq/'), imgs=new Array(N);let target=0,pos=0,loaded=0;
      const src=i=>dir+'p_'+String(i+1).padStart(3,'0')+'.webp';
      const ok=k=>imgs[k]&&imgs[k].complete&&imgs[k].naturalWidth;
      function near(i){let k=i;while(k>0&&!ok(k))k--;return ok(k)?imgs[k]:null}
      function size(){const r=cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);cv.width=r.width*d;cv.height=r.height*d;paint(pos)}
      function put(im,a){const cw=cv.width,ch=cv.height,iw=im.naturalWidth,ih=im.naturalHeight;g.globalAlpha=a;
        if(cw/ch<1){const s=cw/(iw*.64),w=iw*s,h=ih*s;g.drawImage(im,(cw-w)/2,ch*.36-h/2,w,h)}
        else if(innerWidth<1020){const s=Math.max(cw/iw,ch/ih),w=iw*s,h=ih*s;g.drawImage(im,(cw-w)*.5,(ch-h)*.5,w,h)}
        else{const s=Math.min(ch*.92/ih,cw*.62/iw),w=iw*s,h=ih*s,x=cw-w-cw*.04,y=(ch-h)*.55;g.drawImage(im,x,y,w,h);
          if(a===1||a>.99){}}g.globalAlpha=1}
      function frameRect(im){const cw=cv.width,ch=cv.height,iw=im.naturalWidth,ih=im.naturalHeight,s=Math.min(ch*.92/ih,cw*.62/iw),w=iw*s,h=ih*s;return[cw-w-cw*.04,(ch-h)*.55,w,h]}
      function paint(p){const i=Math.floor(p),f=p-i,A=near(i),B=ok(i+1)?imgs[i+1]:null;if(!A)return;
        const cw=cv.width,ch=cv.height;g.fillStyle='#0a0705';g.fillRect(0,0,cw,ch);put(A,1);if(B&&f>.02)put(B,f);
        if(cw/ch>=1&&innerWidth>=1020){const [x,y,w,h]=frameRect(A),c='10,7,5',e=Math.min(w,h)*.16;
          let gr=g.createLinearGradient(x,0,x+e,0);gr.addColorStop(0,'rgba('+c+',1)');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(x-1,y,e,h);
          gr=g.createLinearGradient(x+w,0,x+w-e,0);gr.addColorStop(0,'rgba('+c+',1)');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(x+w-e,y,e+1,h);
          gr=g.createLinearGradient(0,y,0,y+e);gr.addColorStop(0,'rgba('+c+',1)');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(x,y-1,w,e);
          gr=g.createLinearGradient(0,y+h,0,y+h-e);gr.addColorStop(0,'rgba('+c+',1)');gr.addColorStop(1,'rgba('+c+',0)');g.fillStyle=gr;g.fillRect(x,y+h-e,w,e+1)}
        if(cw/ch<1){const h=cw/(A.naturalWidth*.64)*A.naturalHeight,y0=ch*.36-h/2;const gr=g.createLinearGradient(0,y0,0,y0+h);gr.addColorStop(0,'rgba(10,7,5,1)');gr.addColorStop(.12,'rgba(10,7,5,0)');gr.addColorStop(.88,'rgba(10,7,5,0)');gr.addColorStop(1,'rgba(10,7,5,1)');g.fillStyle=gr;g.fillRect(0,y0-1,cw,h+2)}}
      function load(i){if(imgs[i])return;const im=new Image();im.decoding='async';im.onload=()=>{loaded++;if(Math.abs(i-pos)<2)paint(pos);if(loaded>=N*.98&&ld)ld.style.opacity=0};im.src=src(i);imgs[i]=im}
      load(0);
      new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){for(let s=8;s>=1;s=s>>1)for(let i=0;i<N;i+=s)load(i);o.disconnect()}},{rootMargin:'150% 0px'}).observe(fo);
      addEventListener('resize',size);size();
      (function tick(){const d=target-pos;if(Math.abs(d)>.01){pos+=d*.16;paint(pos)}requestAnimationFrame(tick)})();
      const WS=[0,.05,.155,.36,.47,.74];
      ST.create({trigger:fo,start:'top top',end:'+='+(mob?320:380)+'%',pin:true,scrub:true,onUpdate:s=>{const p=s.progress;target=p*(N-1);
        let k=0;WS.forEach((w,i)=>{if(p>=w)k=i});
        steps.forEach((li,i)=>{li.classList.toggle('on',i===k);li.classList.toggle('done',i<k)});bar.style.transform='scaleX('+p+')'}});
    }
    addEventListener('load',()=>ST.refresh());
  }

  /* braci che salgono nella griglia */
  const cv=$('.embers');
  if(cv&&!reduce){const g=cv.getContext('2d');let W,H,parts=[],vis=false;
    const rs=()=>{W=cv.width=cv.offsetWidth;H=cv.height=cv.offsetHeight};rs();addEventListener('resize',rs);
    new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(cv);
    for(let i=0;i<(mob?40:90);i++)parts.push({x:Math.random(),y:Math.random(),r:Math.random()*1.8+.4,s:Math.random()*.0016+.0006,w:Math.random()*6.28,l:Math.random()});
    (function f(){requestAnimationFrame(f);if(!vis)return;g.clearRect(0,0,W,H);
      parts.forEach(p=>{p.y-=p.s;p.w+=.02;if(p.y<-.02){p.y=1.02;p.x=Math.random()}
        const x=(p.x+Math.sin(p.w)*.01)*W,y=p.y*H,a=Math.max(0,Math.min(1,p.y*1.4)*(.5+.5*Math.sin(p.w*3+p.l*6)));
        g.beginPath();g.arc(x,y,p.r,0,7);g.fillStyle='rgba(255,'+(140+p.l*80|0)+',60,'+a.toFixed(2)+')';g.shadowColor='rgba(255,140,50,.9)';g.shadowBlur=8;g.fill()})})();
  }

  /* rotta: due luci che arrivano a Bellinzona */
  const map=$('.rotta-map');
  if(map){
    const paths=$$('.route',map), dots=$$('.trav',map);let started=false;
    const mo=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!started){started=true;run()}},{threshold:.4});mo.observe(map);
    function run(){const s=performance.now();(function f(n){const k=Math.min(1,(n-s)/3800),e=1-Math.pow(1-k,3);
      paths.forEach((p,i)=>{const L=p.getTotalLength(),pt=p.getPointAtLength(L*e);dots[i].setAttribute('cx',pt.x);dots[i].setAttribute('cy',pt.y)});
      if(k<1)requestAnimationFrame(f);else map.classList.add('arrived')})(s)}
  }

  /* prenotazione */
  const form=$('#prenota-form');
  if(form){
    const d=$('#f-data',form);const t=new Date();d.min=t.toISOString().slice(0,10);d.value=d.min;
    let pax=2;
    $$('.pax button',form).forEach(b=>b.addEventListener('click',()=>{$$('.pax button',form).forEach(x=>x.classList.remove('on'));b.classList.add('on');pax=b.dataset.p}));
    function testo(){
      const dt=new Date($('#f-data',form).value+'T12:00');
      const giorno=isNaN(dt)?'':dt.toLocaleDateString('it-CH',{weekday:'long',day:'numeric',month:'long'});
      return 'Buongiorno, vorrei prenotare un tavolo alla Lampara.\n\n'+
        'Data: '+giorno+'\nOra: '+($('#f-ora',form).value||'—')+'\nPersone: '+pax+
        ($('#f-spazio',form).value?'\nPreferenza: '+$('#f-spazio',form).value:'')+
        '\nNome: '+($('#f-nome',form).value||'—')+'\nTelefono: '+($('#f-tel',form).value||'—')+
        ($('#f-note',form).value?'\nNote: '+$('#f-note',form).value:'')+'\n\nGrazie!';
    }
    form.addEventListener('submit',e=>{e.preventDefault();
      if(!form.reportValidity())return;
      location.href='mailto:'+form.dataset.mail+'?subject='+encodeURIComponent('Prenotazione tavolo – '+$('#f-data',form).value+' '+$('#f-ora',form).value+' – '+pax+' pers.')+'&body='+encodeURIComponent(testo());
    });
  }

  /* menu: tab attiva */
  const tabs=$$('.tabs a');
  if(tabs.length){
    const secs=tabs.map(a=>$(a.getAttribute('href')));
    const so=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=secs.indexOf(e.target);tabs.forEach(t=>t.classList.remove('on'));tabs[i].classList.add('on');const w=tabs[i].parentNode;w.scrollTo({left:tabs[i].offsetLeft-w.clientWidth/2+tabs[i].offsetWidth/2,behavior:'smooth'})}}),{rootMargin:'-45% 0px -50% 0px'});
    secs.forEach(s=>s&&so.observe(s));
  }
})();

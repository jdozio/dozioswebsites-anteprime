(function(){
  const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
  const hdr=$('.hdr'), hero=$('.hero'), helm=$('.helm'), mbar=$('.mbar');
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;

  /* menu mobile */
  const burger=$('.burger');
  if(burger){burger.addEventListener('click',()=>document.body.classList.toggle('menu-open'));
    $$('.nav a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('menu-open')));}

  /* scroll: header, timone, barra mobile */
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
  helm&&helm.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));

  /* HERO: la lampara — la luce segue il cursore e, da sola, va alla deriva */
  if(hero){
    const m0=innerWidth<700;let tx=m0?46:62,ty=m0?20:44,cx=tx,cy=ty,last=0,t0=performance.now();
    hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();tx=(e.clientX-r.left)/r.width*100;ty=(e.clientY-r.top)/r.height*100;last=performance.now();const h=$('.hint',hero);h&&(h.style.opacity=0)});
    const mob=innerWidth<700;
    hero.style.setProperty('--rad',mob?'230px':'360px');
    (function loop(now){
      if(now-last>2200){ // deriva come una barca sull'acqua
        const t=(now-t0)/1000;
        tx=(mob?46:64)+Math.sin(t*.35)*(mob?14:12)+Math.sin(t*.9)*3;
        ty=(mob?20:42)+Math.cos(t*.27)*(mob?6:12);
      }
      cx+=(tx-cx)*.06;cy+=(ty-cy)*.06;
      hero.style.setProperty('--x',cx+'%');hero.style.setProperty('--y',cy+'%');
      if(!reduce) requestAnimationFrame(loop);
    })(performance.now());
  }

  /* reveal */
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  $$('.rv').forEach(el=>io.observe(el));

  /* rotta: due luci che arrivano a Bellinzona */
  const map=$('.rotta-map');
  if(map){
    const paths=$$('.route',map), dots=$$('.trav',map);let started=false;
    const mo=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!started){started=true;run()}},{threshold:.4});mo.observe(map);
    function run(){const s=performance.now();(function f(n){const k=Math.min(1,(n-s)/3800),e=1-Math.pow(1-k,3);
      paths.forEach((p,i)=>{const L=p.getTotalLength(),pt=p.getPointAtLength(L*e);dots[i].setAttribute('cx',pt.x);dots[i].setAttribute('cy',pt.y)});
      if(k<1)requestAnimationFrame(f);else map.classList.add('arrived')})(s)}
  }

  /* galleria: frecce + trascinamento */
  const reel=$('.reel');
  if(reel){
    $$('[data-reel]').forEach(b=>b.addEventListener('click',()=>reel.scrollBy({left:(+b.dataset.reel)*reel.clientWidth*.6,behavior:'smooth'})));
    let down=false,sx=0,sl=0;
    reel.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;sx=e.clientX;sl=reel.scrollLeft;reel.style.scrollSnapType='none';reel.style.cursor='grabbing'});
    addEventListener('pointerup',()=>{if(!down)return;down=false;reel.style.scrollSnapType='';reel.style.cursor=''});
    addEventListener('pointermove',e=>{if(down)reel.scrollLeft=sl-(e.clientX-sx)});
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

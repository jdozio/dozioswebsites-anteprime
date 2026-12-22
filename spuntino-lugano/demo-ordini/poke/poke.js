/* Spuntino 2.0 — poke realistico: ciotola fotografata + pezzi veri che cadono nel loro spicchio.
   Uso: const st=PokeStage(elemento,'poke/'); st.set({base:'riso',prot:[...],top:[...],sal:[...]});
   Foto: ChatGPT (sorgenti in _interno/spuntino/poke/src, ritagli fatti con prep.py). */
(function(){
const PZ={"salfresco":12,"salaff":8,"pollo":12,"ceci":9,"avocado":10,"edamame":9,"wakame":8,"cavolo":8,"zucca":12,"cetriolo":12,"mango":12,"mais":8,"semi":41,"wasabi":1,"pepe":1,"sesamo":1,"soya":1};
// grandezza (% della ciotola), quanti pezzi nello spicchio, fan = a ventaglio
const LOOK={salfresco:{w:11.5,n:12},salaff:{w:16,n:7},pollo:{w:13,n:10},ceci:{w:13,n:7},avocado:{w:25,n:5,fan:1},edamame:{w:12,n:8},
 wakame:{w:17,n:6},cavolo:{w:17,n:6},zucca:{w:10.5,n:11},cetriolo:{w:11.5,n:9},mango:{w:10,n:11},mais:{w:13,n:7},semi:{w:2.1,n:34,all:1},
 wasabi:{w:70,sauce:1},pepe:{w:70,sauce:1},sesamo:{w:70,sauce:1},soya:{w:70,sauce:1}};
const CSS=`.pk-st{position:relative;width:100%;aspect-ratio:1}
.pk-st>img{position:absolute;inset:0;width:100%;height:100%}
.pk-st .pk-b{filter:drop-shadow(0 18px 22px rgba(0,0,0,.55))}
.pk-st .pk-f{opacity:0;transition:opacity .5s}.pk-st .pk-f.on{opacity:1;animation:pkpour .7s cubic-bezier(.2,.8,.2,1)}
@keyframes pkpour{from{clip-path:circle(0% at 50% 50%)}to{clip-path:circle(60% at 50% 50%)}}
.pk-pcs{position:absolute;inset:0;clip-path:circle(45.5% at 50% 50%)}
.pk-pc{position:absolute;transform:translate(-50%,-50%) rotate(var(--r));filter:drop-shadow(0 3px 3px rgba(0,0,0,.38)) drop-shadow(0 1px 1px rgba(0,0,0,.3));transition:left .5s,top .5s}
.pk-pc.semi{filter:drop-shadow(0 1px 1px rgba(0,0,0,.35))}
.pk-pc.in{animation:pkfall .62s cubic-bezier(.25,1.35,.5,1) both}
@keyframes pkfall{0%{transform:translate(-50%,-260%) rotate(calc(var(--r) - 40deg)) scale(1.35);opacity:0}55%{opacity:1}100%{transform:translate(-50%,-50%) rotate(var(--r)) scale(1)}}
.pk-pc.out{animation:pklift .35s ease-in both}@keyframes pklift{to{transform:translate(-50%,-150%) rotate(var(--r)) scale(1.2);opacity:0}}
.pk-sauce{position:absolute;inset:0;transform:rotate(var(--r))}.pk-sauce img{position:absolute;left:50%;transform:translate(-50%,-50%);filter:drop-shadow(0 2px 2px rgba(0,0,0,.3));animation:pkdrz 1s ease-out both}
@keyframes pkdrz{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}`;
function rng(str){let h=2166136261;for(const c of str)h=Math.imul(h^c.charCodeAt(0),16777619);return()=>{h=Math.imul(h^(h>>>15),2246822507);h=Math.imul(h^(h>>>13),3266489909);return((h^=h>>>16)>>>0)/4294967296}}
const file=(id,k)=>id+(k%PZ[id]+1)+'.webp';
window.POKE_PZ=PZ;window.pokePiece=(base,id)=>base+file(id,0);
window.PokeStage=function(el,base){
 if(!document.getElementById('pk-css')){const s=document.createElement('style');s.id='pk-css';s.textContent=CSS;document.head.appendChild(s)}
 el.classList.add('pk-st');
 el.innerHTML=`<img class="pk-b" src="${base}vuota.webp" alt="">`+['riso','insalata','misto'].map(b=>`<img class="pk-f" data-b="${b}" src="${base}${b}.webp" alt="">`).join('')+`<div class="pk-pcs"></div>`;
 const pcs=el.querySelector('.pk-pcs');let shown={},cur={base:null,prot:[],top:[],sal:[]};
 // precarica
 setTimeout(()=>Object.keys(PZ).forEach(id=>{for(let k=0;k<Math.min(PZ[id],4);k++){const i=new Image();i.src=base+file(id,k)}}),300);
 function setBase(b){if(b==cur.base)return;cur.base=b;el.querySelectorAll('.pk-f').forEach(e=>{const on=e.dataset.b==b;if(on){e.classList.remove('on');void e.offsetWidth}e.classList.toggle('on',on)})}
 function layout(st){
  const items=[...st.prot,...st.top].filter(id=>LOOK[id]&&!LOOK[id].all),N=items.length,want={};
  items.forEach((id,i)=>{const a0=-Math.PI/2-Math.PI/N+i/N*Math.PI*2,a1=a0+Math.PI*2/N,L=LOOK[id],R=rng(id+':'+N+':'+i),pos=[],n=N==1?Math.round(L.n*1.6):L.n;
   for(let k=0;k<n;k++){let best=null;
    for(let t=0;t<30;t++){const a=a0+.16+(a1-a0-.32)*R(),r=(N==1?0:7)+R()*(N==1?31:29),x=50+Math.cos(a)*r,y=50+Math.sin(a)*r;
     const d=Math.min(99,...pos.map(p=>Math.hypot(p.x-x,p.y-y)));if(!best||d>best.d)best={x,y,a,d};if(d>L.w*.5)break}
    pos.push(best)}
   want[id]=pos.map((p,k)=>({...p,f:file(id,k),rot:L.fan?(p.a*180/Math.PI+90+(R()-.5)*30):(R()*360),w:L.w*(.9+R()*.2)}))});
  // sesamo: sparso su tutta la ciotola, sopra gli altri
  st.top.filter(id=>LOOK[id]&&LOOK[id].all).forEach(id=>{const L=LOOK[id],R=rng(id);want[id]=Array.from({length:L.n},(_,k)=>{const a=R()*6.283,r=Math.sqrt(R())*38;return{x:50+Math.cos(a)*r,y:50+Math.sin(a)*r,f:file(id,k),rot:R()*360,w:L.w*(.85+R()*.3)}})});
  Object.keys(shown).forEach(id=>{if(!want[id]){shown[id].forEach(e=>{e.classList.add('out');setTimeout(()=>e.remove(),360)});delete shown[id]}});
  Object.entries(want).forEach(([id,pos])=>{const isNew=!shown[id];if(isNew)shown[id]=[];
   pos.forEach((p,k)=>{let e=shown[id][k];
    if(!e){e=document.createElement('img');e.className='pk-pc'+(id=='semi'?' semi':'');e.src=base+p.f;e.alt='';pcs.appendChild(e);shown[id][k]=e;if(isNew){e.classList.add('in');e.style.animationDelay=(k*(id=='semi'?18:55))+'ms'}}
    e.style.left=p.x+'%';e.style.top=p.y+'%';e.style.width=p.w+'%';e.style.setProperty('--r',p.rot.toFixed(0)+'deg')});
   shown[id].slice(pos.length).forEach(e=>e.remove());shown[id].length=pos.length});
  if(shown.semi)shown.semi.forEach(e=>pcs.appendChild(e));
  // salse: una striscia grande al centro e due più piccole ai lati
  pcs.querySelectorAll('.pk-sauce').forEach(g=>{if(!st.sal.includes(g.dataset.id))g.remove()});
  st.sal.forEach((id,i)=>{if(!LOOK[id]||pcs.querySelector(`.pk-sauce[data-id="${id}"]`))return;const g=document.createElement('div');g.className='pk-sauce';g.dataset.id=id;g.style.setProperty('--r',(-28+i*56)+'deg');
   [[0,LOOK[id].w,0],[-17,LOOK[id].w*.62,250],[17,LOOK[id].w*.62,450]].forEach(([dy,w,dl])=>{const e=document.createElement('img');e.src=base+file(id,0);e.alt='';e.style.cssText=`width:${w}%;top:${50+dy}%;animation-delay:${dl}ms`;g.appendChild(e)});pcs.appendChild(g)});
  pcs.querySelectorAll('.pk-sauce').forEach(g=>pcs.appendChild(g));
 }
 return{set(st){if(st.base)setBase(st.base);else if(st.prot.length||st.top.length)setBase('riso');layout(st)}};
};
})();

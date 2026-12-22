/* Uvarara — bozza: header, footer, carrello, ricerca (dati reali dal sito uvarara.ch) */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const V=window.VINI||[];
const TEL='+41 91 940 19 87',TELH='tel:+41919401987';
const FACE=`<svg class="face" viewBox="0 0 100 168" aria-hidden="true"><rect x="2" y="2" width="96" height="164" rx="48" fill="#ebe8e0" stroke="#bdb6a9" stroke-width="2.6"/><path d="M22 52h17M61 52h17" stroke="#9c9a98" stroke-width="4" stroke-linecap="round"/><path d="M50 61v40" stroke="#9c9a98" stroke-width="4" stroke-linecap="round"/><g class="grape-mark">${grapeDots(50,116,7.6)}</g></svg>`;
function grapeDots(cx,top,r){const rows=[4,3,2,1];let s='',y=top;const g=r*2.15;rows.forEach(n=>{for(let i=0;i<n;i++){s+=`<circle cx="${(cx-(n-1)*g/2+i*g).toFixed(1)}" cy="${y.toFixed(1)}" r="${r}"/>`}y+=g*0.92});return s}
window.GRAPE=(size=16,cls='')=>`<svg class="gr ${cls}" viewBox="0 0 40 40" width="${size}" height="${size}" aria-hidden="true"><g fill="#b5123d">${grapeDots(20,8,3.6)}</g></svg>`;
window.grapeDots=grapeDots;
const I={
 search:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
 user:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
 bag:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 menu:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 down:'<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 4l4 4 4-4"/></svg>',
 plus:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>',
 truck:'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 8h16v14H3zM19 13h6l4 5v4h-10"/><circle cx="9" cy="24" r="2.5"/><circle cx="23" cy="24" r="2.5"/></svg>',
 pct:'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="10" cy="10" r="3.5"/><circle cx="22" cy="22" r="3.5"/><path d="M24 8L8 24"/></svg>',
 phone:'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M27 22v3a2.5 2.5 0 0 1-2.7 2.5A24.7 24.7 0 0 1 4.5 7.7 2.5 2.5 0 0 1 7 5h3a2.5 2.5 0 0 1 2.5 2.1c.2 1.2.5 2.3.9 3.4a2.5 2.5 0 0 1-.6 2.6l-1.3 1.3a20 20 0 0 0 7.5 7.5l1.3-1.3a2.5 2.5 0 0 1 2.6-.6c1.1.4 2.2.7 3.4.9A2.5 2.5 0 0 1 27 22z"/></svg>',
 card:'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="4" y="8" width="24" height="17" rx="2.5"/><path d="M4 13h24M8 20h6"/></svg>'
};
window.ICON=I;
const page=document.body.dataset.page||'';
// ---------- header ----------
const hdr=`
<div class="draft">Bozza di riprogettazione preparata da Jacopo Dozio · testi, foto e prezzi dal sito uvarara.ch · carrello dimostrativo</div>
<div class="topbar"><div class="wrap"><span>Spedizione in Svizzera e Liechtenstein · <b>gratuita da CHF 300</b></span><span class="sep">◆</span><span>Più acquisti, più risparmi: <b>sconto fino al 12%</b></span><span class="sep">◆</span><span>Consigli al telefono: <b>${TEL}</b></span><span class="sep">◆</span><span>Spedizione in Svizzera e Liechtenstein · <b>gratuita da CHF 300</b></span><span class="sep">◆</span><span>Più acquisti, più risparmi: <b>sconto fino al 12%</b></span></div></div>
<header class="hdr" id="hdr"><div class="wrap">
 <button class="tool burger" id="burger" aria-label="Apri il menu">${I.menu}</button>
 <a class="brand" href="index.html" aria-label="Uvarara, vini rari · pagina iniziale">${FACE}<span class="wm"><b>UVARARA</b><small>VINI RARI</small></span></a>
 <ul class="nav">
  <li><a href="vini.html" class="${page==='vini'?'on':''}">I vini ${I.down}</a>
   <div class="mega"><div><h5>Per tipo</h5><a href="vini.html?t=bollicine">Bollicine</a><a href="vini.html?t=rossi">Vini rossi</a><a href="vini.html?t=bianchi">Vini bianchi</a><a href="vini.html?t=rosati">Vini rosati</a><a href="vini.html">Tutti i vini</a></div>
   <div><h5>Per paese</h5><a href="vini.html?p=Francia">Francia</a><a href="vini.html?p=Italia">Italia</a><a href="vini.html?p=Svizzera">Svizzera</a><h5 style="margin-top:18px">Occasioni</h5><a href="vini.html?promo=1">In promozione</a></div>
   <a class="pic" href="racconti.html"><img src="img/champagne-vigne.webp" alt="Vigneti della Champagne"><span>Racconti di Vigna:<br>la Champagne</span></a></div></li>
  <li><a href="produttori.html" class="${page==='produttori'?'on':''}">Produttori</a></li>
  <li><a href="racconti.html" class="${page==='racconti'?'on':''}">Racconti di Vigna</a></li>
  <li><a href="chi-siamo.html" class="${page==='chi'?'on':''}">Chi siamo</a></li>
 </ul>
 <div class="tools">
  <button class="tool" id="openSearch" aria-label="Cerca un vino">${I.search}</button>
  <a class="tool" href="servizio.html#account" aria-label="Il mio account">${I.user}</a>
  <button class="tool" id="openCart" aria-label="Carrello">${I.bag}<span class="badge" id="badge">0</span></button>
 </div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Menu">
 <div class="top"><a class="brand" href="index.html">${FACE}<span class="wm"><b>UVARARA</b><small>VINI RARI</small></span></a><button class="tool" id="closeM" aria-label="Chiudi" style="font-size:30px">×</button></div>
 <a class="big" href="vini.html">I vini</a>
 <div class="subl"><a class="chip" href="vini.html?t=bollicine">Bollicine</a><a class="chip" href="vini.html?t=rossi">Rossi</a><a class="chip" href="vini.html?t=bianchi">Bianchi</a><a class="chip" href="vini.html?t=rosati">Rosati</a><a class="chip" href="vini.html?promo=1">In promozione</a></div>
 <a class="big" href="produttori.html">Produttori</a><a class="big" href="racconti.html"><em>Racconti di Vigna</em></a><a class="big" href="chi-siamo.html">Chi siamo</a><a class="big" href="servizio.html">Servizio clienti</a>
 <div class="contact">Hai bisogno di un consiglio?<br><a href="${TELH}" style="font:500 24px/1.6 var(--serif);color:var(--ink)">${TEL}</a><br>Lunedì–venerdì · 8.30–12.00 · 13.30–17.00</div>
</nav>
<div class="search" id="search" role="dialog" aria-label="Cerca"><form onsubmit="return false"><label class="sr" for="q">Cerca</label><input id="q" placeholder="Cerca un vino, un produttore, una regione…" autocomplete="off">
 <div class="hint">Ricerche frequenti</div><div class="chips"><a class="chip" href="vini.html?t=bollicine">Champagne</a><a class="chip" href="vini.html?q=Barolo">Barolo</a><a class="chip" href="vini.html?q=Bourgogne">Borgogna</a><a class="chip" href="vini.html?q=Montalcino">Montalcino</a><a class="chip" href="vini.html?p=Svizzera">Vini svizzeri</a><a class="chip" href="vini.html?promo=1">Promozioni</a></div>
 <div class="res" id="res"></div></form></div>
<div class="ovl" id="ovl"></div>
<aside class="drawer" id="drawer" aria-label="Carrello"><div class="dh"><h3>Il tuo carrello</h3><button class="x" id="closeCart" aria-label="Chiudi">×</button></div><div class="items" id="items"></div><div class="df" id="df"></div></aside>
<div class="toast" id="toast" role="status"><span id="toastT"></span><a href="#" id="toastA">Vedi carrello</a></div>`;
document.body.insertAdjacentHTML('afterbegin',hdr);

const ftr=`<footer class="ftr"><div class="wrap"><div class="cols">
 <div><a class="brand" href="index.html">${FACE}<span class="wm"><b>UVARARA</b><small style="color:#d9b98a">VINI RARI</small></span></a>
  <p style="margin-top:22px;max-width:34ch">Uvarara SA rappresenta e importa oltre 70 cantine e più di 500 etichette, per appassionati, ristoratori e commercianti.</p>
  <p style="margin-top:18px">Via Ponteggia 21<br>CH-6814 Cadempino</p></div>
 <div><h4>I vini</h4><a href="vini.html?t=bollicine">Bollicine</a><a href="vini.html?t=rossi">Vini rossi</a><a href="vini.html?t=bianchi">Vini bianchi</a><a href="vini.html?t=rosati">Vini rosati</a><a href="produttori.html">Produttori</a><a href="racconti.html">Racconti di Vigna</a></div>
 <div><h4>Servizio clienti</h4><a href="servizio.html#spedizione">Spedizione</a><a href="servizio.html#pagamento">Modalità di pagamento</a><a href="servizio.html#sconti">Sconti</a><a href="servizio.html#contatto">Contatto</a><a href="https://www.uvarara.ch/static/agb/cg/">Condizioni generali</a><a href="https://www.uvarara.ch/static/disclaimer/">Protezione dei dati</a><a href="https://www.uvarara.ch/static/df2.impressum/">Impressum</a></div>
 <div><h4>Parliamone</h4><a href="${TELH}" style="font:500 24px/1.3 var(--serif);color:var(--cream)">${TEL}</a><span style="display:block;margin:4px 0 12px">Lunedì–venerdì<br>8.30–12.00 · 13.30–17.00</span><a href="mailto:info@uvarara.ch">info@uvarara.ch</a><a href="https://www.instagram.com/uvarara_sa/">Instagram</a><a href="https://www.facebook.com/UvararaSA">Facebook</a>
  <div class="pay"><span>TWINT</span><span>VISA</span><span>Mastercard</span><span>PostFinance</span></div></div>
</div><div class="bot"><span>© Uvarara SA · Vendita di alcolici vietata ai minori di 18 anni</span><span><a href="chi-siamo.html#lavora" style="display:inline">Lavora con noi</a> · <a href="chi-siamo.html#team" style="display:inline">Team</a></span></div></div></footer>`;
document.body.insertAdjacentHTML('beforeend',ftr);

// ---------- helpers ----------
const chf=n=>Number(n).toFixed(2);
window.CHF=chf;
window.byId=s=>V.find(v=>v.sku===s);
const country=v=>(v.origin||'').split('/')[0].trim();
window.country=country;
// i vini usano la bottiglia scontornata, accessori e box la foto normale
const SC=v=>v.kind!=='acc'&&v.kind!=='box';window.IMG=v=>SC(v)?'img/bottiglie/m/'+v.sku+'.webp':'img/vini/'+v.img;
window.cardHTML=v=>{const promo=!!v.old;const av=v.avail==='disponibile'?'<span class="av">Disponibile</span>':v.avail==='limitata'?'<span class="av lim">Disponibilità limitata</span>':'<span class="av req">Su richiesta</span>';
 return `<article class="pc rv"><a class="ph" href="vino.html?sku=${v.sku}" aria-label="${v.producer} ${v.name}">${promo?`<span class="tag">${v.disc}</span>`:''}${v.vint?`<span class="vint">${v.vint}</span>`:''}<img ${SC(v)?'class="b" ':''}src="${IMG(v)}" alt="${v.producer} · ${v.name}" loading="lazy"></a>
 <div class="bd"><span class="pr">${v.producer}</span><h3><a href="vino.html?sku=${v.sku}">${v.name}</a></h3><span class="sub">${v.sub}</span><span class="org">${v.origin.replace(' / ',' · ')}</span>
 <div class="foot"><div class="price ${promo?'promo':''}">${promo?`<s>CHF ${v.old}</s>`:''}<b><small>CHF</small>${v.price}</b>${av}</div><button class="add" data-add="${v.sku}" aria-label="Aggiungi ${v.name} al carrello">${I.plus}<span>Aggiungi</span></button></div></div></article>`};

// ---------- cart ----------
let cart={};try{cart=JSON.parse(localStorage.getItem('uv-cart')||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem('uv-cart',JSON.stringify(cart))}catch(e){}};
function count(){return Object.values(cart).reduce((a,b)=>a+b,0)}
function render(){const b=$('#badge');const n=count();b.textContent=n;b.classList.toggle('on',n>0);
 const it=$('#items'),df=$('#df');const keys=Object.keys(cart).filter(k=>cart[k]>0&&byId(k));
 if(!keys.length){it.innerHTML=`<div class="empty">${GRAPE(46)}<p style="margin-top:14px;font:500 24px/1.3 var(--serif);color:var(--ink)">Il carrello è vuoto</p><p>Scopri i nostri vini o chiamaci per un consiglio.</p><p style="margin-top:18px"><a class="btn btn-line" href="vini.html">Vai ai vini</a></p></div>`;df.innerHTML='';return}
 let sub=0,vini=0;it.innerHTML=keys.map(k=>{const v=byId(k);const t=v.price*cart[k];sub+=t;if(v.kind!=='box')vini+=t;return `<div class="ci"><img src="${IMG(v)}" alt=""><div><b>${v.name}</b><small>${v.producer}${v.vint?' · '+v.vint:''}</small><br><span class="qty"><button data-q="${k}" data-d="-1" aria-label="Meno">−</button><output>${cart[k]}</output><button data-q="${k}" data-d="1" aria-label="Più">+</button></span><a href="#" class="rm" data-rm="${k}">Rimuovi</a></div><div class="p">CHF ${chf(t)}</div></div>`}).join('');
 const soloBox=vini===0;const ship=soloBox||sub>=300?0:15; // le box hanno la spedizione inclusa
 const left=Math.max(0,300-sub);
 const next=sub<500?[500,'5%']:sub<1001?[1001,'7%']:sub<2001?[2001,'10%']:sub<7001?[7001,'12%']:null;
 df.innerHTML=`${soloBox?`<div class="note" style="color:#4f6b45"><b>Spedizione inclusa nella box</b> ✓</div>`:left>0?`<div class="note">Ti mancano <b>CHF ${chf(left)}</b> per la spedizione gratuita</div>`:`<div class="note" style="color:#4f6b45"><b>Spedizione gratuita</b> ✓</div>`}${soloBox?'':`<div class="prog"><i style="width:${Math.min(100,sub/3)}%"></i></div>`}
 ${next?`<div class="note" style="margin-bottom:10px">Da CHF ${next[0]} di spesa: sconto del ${next[1]} su gran parte dei vini.</div>`:''}
 <div class="row"><span>Subtotale</span><span>CHF ${chf(sub)}</span></div><div class="row"><span>Spedizione</span><span>${ship?'CHF '+chf(ship):soloBox?'Inclusa':'Gratuita'}</span></div><div class="row tot"><span>Totale</span><span>CHF ${chf(sub+ship)}</span></div>
 <div class="note">IVA inclusa · eventuali sconti quantità calcolati alla cassa</div>
 <a class="btn btn-grape" href="#" id="checkout">Vai alla cassa</a><a class="btn btn-line" href="#" id="keep" style="border-color:var(--line)">Continua gli acquisti</a>`;
 $('#checkout').onclick=e=>{e.preventDefault();alert('Bozza: sul sito vero questo pulsante porta alla cassa di Dataforce (/basket/).')};
 $('#keep').onclick=e=>{e.preventDefault();closeCart()}}
function openCart(){render();$('#drawer').classList.add('on');$('#ovl').classList.add('on')}
function closeCart(){$('#drawer').classList.remove('on');$('#ovl').classList.remove('on');$('#mnav').classList.remove('on')}
window.addToCart=(sku,q=1)=>{cart[sku]=(cart[sku]||0)+q;save();render();const b=$('#badge');b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');
 const v=byId(sku);const t=$('#toast');$('#toastT').textContent=`${q>1?q+' × ':''}${v.name} aggiunto al carrello`;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),4200)};
document.addEventListener('click',e=>{
 const a=e.target.closest('[data-add]');if(a){e.preventDefault();addToCart(a.dataset.add,+(a.dataset.qty||1));a.classList.add('done');const s=a.querySelector('span');const o=s&&s.textContent;if(s)s.textContent='Aggiunto';setTimeout(()=>{a.classList.remove('done');if(s)s.textContent=o},1600)}
 const q=e.target.closest('[data-q]');if(q){const k=q.dataset.q;cart[k]=Math.max(0,(cart[k]||0)+ +q.dataset.d);if(!cart[k])delete cart[k];save();render()}
 const r=e.target.closest('[data-rm]');if(r){e.preventDefault();delete cart[r.dataset.rm];save();render()}
});
$('#openCart').onclick=openCart;$('#closeCart').onclick=closeCart;$('#ovl').onclick=closeCart;$('#toastA').onclick=e=>{e.preventDefault();$('#toast').classList.remove('on');openCart()};
$('#burger').onclick=()=>{$('#mnav').classList.add('on')};$('#closeM').onclick=()=>$('#mnav').classList.remove('on');
document.addEventListener('keydown',e=>{if(e.key==='Escape'){closeCart();$('#search').classList.remove('on')}});
render();
// ---------- search ----------
const S=$('#search');$('#openSearch').onclick=()=>{S.classList.add('on');setTimeout(()=>$('#q').focus(),50)};
S.addEventListener('click',e=>{if(e.target===S)S.classList.remove('on')});
const norm=s=>(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
$('#q').addEventListener('input',e=>{const q=norm(e.target.value.trim());const R=$('#res');if(q.length<2){R.innerHTML='';return}
 const hits=V.filter(v=>v.kind!=='box'&&norm([v.name,v.producer,v.origin,v.sub,v.grape,v.vint].join(' ')).includes(q)).slice(0,8);
 R.innerHTML=hits.length?hits.map(v=>`<a href="vino.html?sku=${v.sku}"><img src="${IMG(v)}" alt=""><span><b>${v.name}</b><small>${v.producer} · ${v.origin.replace(' / ',' · ')} · CHF ${v.price}</small></span></a>`).join('')+`<a href="vini.html?q=${encodeURIComponent(e.target.value)}" style="justify-content:center;color:var(--grape)">Vedi tutti i risultati →</a>`:`<p style="color:var(--mute);padding:10px">Nessun vino trovato in questa selezione di esempio. Prova «Champagne», «Barolo» o «Borgogna».</p>`});
$('#q').addEventListener('keydown',e=>{if(e.key==='Enter')location.href='vini.html?q='+encodeURIComponent(e.target.value)});
// ---------- header shadow + reveal ----------
addEventListener('scroll',()=>$('#hdr').classList.toggle('sh',scrollY>10),{passive:true});
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.08,rootMargin:'0px 0px -30px'});
window.observe=()=>$$('.rv:not(.in)').forEach(el=>io.observe(el));observe();
})();

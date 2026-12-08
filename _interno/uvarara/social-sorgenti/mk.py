import sys
from playwright.sync_api import sync_playwright
U='http://localhost:8790/dozioswebsites-anteprime/uvarara/'
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/ig/out'
import os;os.makedirs(OUT,exist_ok=True)

def dots(cx,top,r):
    s='';y=top;g=r*2.15
    for n in [4,3,2,1]:
        for i in range(n): s+=f'<circle cx="{cx-(n-1)*g/2+i*g:.1f}" cy="{y:.1f}" r="{r}"/>'
        y+=g*.92
    return s
FACE=f'<svg class="face" viewBox="0 0 100 168"><rect x="2" y="2" width="96" height="164" rx="48" fill="#e9e7e4"/><path d="M22 52h17M61 52h17M50 61v40" stroke="#9c9a98" stroke-width="4" stroke-linecap="round"/><g fill="#a50d3b">{dots(50,116,7.6)}</g></svg>'
GR=f'<svg class="gr" viewBox="0 0 40 40"><g fill="currentColor">{dots(20,8,3.6)}</g></svg>'

CSS='''
*{margin:0;padding:0;box-sizing:border-box}
:root{--night:#14100e;--cream:#f3ede3;--paper:#faf7f1;--ink:#231d1a;--grape:#a50d3b;--gold:#d9b98a;--em:#e0bf8f}
body{width:1080px;height:var(--h);overflow:hidden;background:var(--night);color:var(--cream);font-family:Jost;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1080px;height:var(--h);overflow:hidden}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sh{position:absolute;inset:0}
.grain{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.k{font:500 25px/1 Jost;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);display:flex;align-items:center;gap:16px}
.k .gr{width:30px;height:30px}
h1{font:500 112px/.98 'Cormorant Garamond';letter-spacing:-.01em;margin-top:30px}
h1 em{font-style:italic;font-weight:500;color:var(--em)}
.sub{font:400 25px/1.3 Jost;letter-spacing:.2em;text-transform:uppercase;opacity:.8;margin-top:28px}
.p{font:400 33px/1.45 Jost;color:rgba(243,237,227,.82);margin-top:26px;max-width:860px}
.ft{position:absolute;left:84px;right:84px;display:flex;align-items:center;justify-content:space-between;border-top:1.5px solid rgba(243,237,227,.22);padding-top:30px}
.brand{display:flex;align-items:center;gap:20px}
.brand .face{height:66px}
.wm b{display:block;font:500 34px/1 'Cormorant Garamond';letter-spacing:.34em}
.wm small{display:block;font:500 13px/1 Jost;letter-spacing:.52em;color:var(--gold);margin-top:9px}
.url{font:500 24px/1 Jost;letter-spacing:.22em;text-transform:uppercase}
.txt{position:absolute;left:84px;right:84px}
.light{background:var(--paper);color:var(--ink)}
.light .k{color:var(--grape)} .light h1 em{color:var(--grape)} .light .p{color:#5b524b} .light .sub{opacity:.7}
.light .ft{border-color:rgba(35,29,26,.16)} .light .wm small{color:var(--grape)}
.seal{position:absolute;border-radius:50%;background:var(--grape);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.btn{display:inline-flex;align-items:center;gap:14px;background:var(--grape);color:#fff;border-radius:999px;padding:0 44px;height:84px;font:500 25px/1 Jost;letter-spacing:.16em;text-transform:uppercase}
'''
def page(h,body,cls=''):
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="--h:{h}px"><svg width="0" height="0" style="position:absolute"><filter id="tone" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="table" tableValues="0 .26 .52 .75 .92"/><feFuncG type="table" tableValues="0 .24 .48 .69 .84"/><feFuncB type="table" tableValues="0 .21 .42 .6 .73"/></feComponentTransfer></filter></svg><div class="c {cls}">{body}<div class="grain"></div></div></body></html>'
def foot(bottom,light=False,url='uvarara.ch'):
    return f'<div class="ft" style="bottom:{bottom}px"><div class="brand">{FACE}<div class="wm"><b>UVARARA</b><small>VINI RARI</small></div></div><div class="url">{url}</div></div>'

T={}
# 1 Racconti di Vigna
def racconti(h,st):
    b=340 if st else 84; t= 'top' 
    body=f'''<img class="bg" src="{U}img/champagne-vigne.webp" style="object-position:{'23%' if st else '0%'} 50%">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.55) 0%,rgba(20,16,14,0) 22%,rgba(20,16,14,0) 40%,rgba(20,16,14,.88) 70%,#14100e 100%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Racconti di Vigna · N° 08</div>
<h1>Nicolas<br><em>Maillart</em></h1><div class="sub">Écueil · Montagne de Reims</div>
<p class="p">Un Premier Cru coltivato come un giardino, a mano, filare per filare.</p></div>{foot(b)}'''
    return page(h,body)
T['01-racconti']=racconti
# 2 Appena arrivato (light)
def arrivo(h,st):
    b=340 if st else 84
    imgtop=330 if st else 40; imgh=860 if st else 700
    body=f'''<img src="{U}img/vini/3611-RO01.webp" style="position:absolute;left:50%;transform:translateX(-50%);top:{imgtop}px;height:{imgh}px;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(#000 88%,transparent 97%)">
<div class="txt" style="top:{96 if not st else 270}px"><div class="k">{GR}Appena arrivato</div></div>
<div class="txt" style="bottom:{b+130}px"><h1 style="font-size:92px">Chambolle-Musigny<br><em>Vieilles Vignes</em></h1>
<div style="display:flex;align-items:flex-end;justify-content:space-between;margin-top:26px"><div class="sub" style="margin:0">Marchand Frères · Bourgogne · 2022</div>
<div style="font:500 64px/1 'Cormorant Garamond';color:var(--grape)">CHF 60.–</div></div></div>{foot(b,True)}'''
    return page(h,body,'light')
T['02-appena-arrivato']=arrivo
# 3 Promozione (fine stock rifatto)
def promo(h,st):
    b=340 if st else 84
    ph=560 if not st else 820
    body=f'''<img class="bg" src="{U}img/tessere/promozione.webp" style="height:{ph+120}px;object-position:50% 62%">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.35) 0%,rgba(20,16,14,0) 25%,rgba(20,16,14,.2) {int(ph*0.55/h*100)}%,#14100e {int((ph+110)/h*100)}%)"></div>
<div class="seal" style="width:250px;height:250px;right:84px;top:{ph-160}px;transform:rotate(-8deg)"><div style="font:500 66px/1 'Cormorant Garamond'">8·9·10</div><div style="font:500 22px/1 Jost;letter-spacing:.26em;margin-top:12px">OTTOBRE</div></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Vendita di fine stock</div>
<h1>Fino al <em>40%</em><br>di sconto</h1>
<div style="display:grid;grid-template-columns:auto auto;gap:12px 48px;margin-top:34px;font:400 31px/1.2 Jost;color:rgba(243,237,227,.85);width:max-content">
<span>Giovedì</span><span>14:00 – 19:00</span><span>Venerdì</span><span>09:00 – 18:00</span><span>Sabato</span><span>09:00 – 18:00</span></div>
<div class="sub" style="margin-top:30px">Via Ponteggia 21 · Cadempino</div></div>{foot(b)}'''
    return page(h,body)
T['03-promozione']=promo
# 4 Evento
def evento(h,st):
    b=340 if st else 84
    body=f'''<img class="bg" src="{U}img/tessere/bollicine.webp" style="object-position:50% {'40%' if st else '30%'}">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,0) 30%,rgba(20,16,14,.85) 62%,#14100e 88%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Degustazione in cantina</div>
<h1>Champagne di<br><em>piccoli vignaioli</em></h1>
<div style="display:flex;gap:0;margin-top:38px;border:1.5px solid rgba(243,237,227,.3);border-radius:18px;width:max-content;overflow:hidden">
<div style="padding:22px 34px;background:var(--grape);color:#fff;text-align:center"><div style="font:500 20px/1 Jost;letter-spacing:.26em">GIOVEDÌ</div><div style="font:500 64px/1 'Cormorant Garamond';margin-top:6px">22.01</div></div>
<div style="padding:22px 34px;font:400 30px/1.45 Jost;color:rgba(243,237,227,.88)">ore 18:30 · 6 Champagne<br>CHF 45 · posti limitati</div></div>
<div class="sub" style="margin-top:30px">Prenota su uvarara.ch</div></div>{foot(b)}'''
    return page(h,body)
T['04-evento']=evento
# 5 Consiglio di Romolo
def romolo(h,st):
    b=340 if st else 84
    body=f'''<img class="bg" src="{U}img/romolo-cantina.webp" style="object-position:38% 30%">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.2) 0%,rgba(20,16,14,0) 30%,rgba(20,16,14,.9) 64%,#14100e 90%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Il consiglio di Romolo</div>
<p style="font:italic 500 70px/1.1 'Cormorant Garamond';margin-top:30px">«Per la cena di Natale aprirei questo: un Pinot Noir che non stanca mai.»</p>
<div style="display:flex;align-items:center;gap:22px;margin-top:36px;background:rgba(243,237,227,.08);border:1.5px solid rgba(243,237,227,.2);border-radius:18px;padding:18px 28px 18px 18px;width:max-content">
<div style="width:74px;height:74px;border-radius:12px;background:#faf7f1;display:flex;align-items:center;justify-content:center"><img src="{U}img/vini/3611-RO01.webp" style="height:70px;mix-blend-mode:multiply"></div>
<div><div style="font:500 34px/1.1 'Cormorant Garamond'">Chambolle-Musigny VV 2022</div><div style="font:400 23px/1.3 Jost;letter-spacing:.14em;opacity:.75;margin-top:4px">MARCHAND FRÈRES · CHF 60.–</div></div></div></div>{foot(b)}'''
    return page(h,body)
T['05-romolo']=romolo
# 6 Christmas Box
def natale(h,st):
    b=340 if st else 84
    bh=520 if not st else 640; btop=110 if not st else 300
    bot=''.join(f'<img src="{U}img/natale/{n}.png" style="position:absolute;bottom:0;left:{x}%;height:{hh}px;transform:translateX(-50%) rotate({r}deg);transform-origin:bottom;filter:drop-shadow(0 18px 24px rgba(0,0,0,.6))">' for n,x,r,hh in [('monfortino',30,-6,bh*.92),('arnoux',50,0,bh),('marroneto',70,6,bh*.92)])
    body=f'''<img class="bg" src="{U}img/natale/sfondo-box.webp" style="object-position:50% 50%;filter:brightness(.8)">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.1) 0%,rgba(20,16,14,.15) {int((btop+bh-80)/h*100)}%,rgba(20,16,14,.92) {int((btop+bh+60)/h*100)}%,#14100e 100%)"></div>
<div style="position:absolute;left:0;right:0;top:{btop}px;height:{bh}px">{bot}</div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Lucky Christmas Box 2026</div>
<h1 style="font-size:100px">Tre grandi vini<br><em>in palio</em> con la tua box</h1>
<div style="display:flex;gap:40px;margin-top:32px;font:500 26px/1 Jost;letter-spacing:.16em;text-transform:uppercase"><span>CHF 149</span><span style="opacity:.5">·</span><span>Solo 99 box</span><span style="opacity:.5">·</span><span style="color:var(--em)">Entro il 16.12</span></div></div>{foot(b)}'''
    return page(h,body)
T['06-christmas-box']=natale

G=U+'img/ig/'
def shadow(cx,base,w):
    return f'<div style="position:absolute;left:{cx-w/2}px;top:{base-14}px;width:{w}px;height:28px;border-radius:50%;background:rgba(0,0,0,.75);filter:blur(10px)"></div>'
def bottle(src,cx,base,hh,rot=0,light='left'):
    from PIL import Image as _I
    w,h0=_I.open(src.replace('http://localhost:8790/','/home/claude/')).size; ww=hh*w/h0
    m=f"-webkit-mask-image:url({src});-webkit-mask-size:100% 100%;position:absolute;inset:0"
    if light=='left':
        shade="linear-gradient(90deg,rgba(255,240,215,1) 0%,rgba(250,230,205,1) 35%,rgba(185,150,125,1) 75%,rgba(110,82,64,1) 100%)"
        rim="linear-gradient(90deg,rgba(255,170,80,.55) 0%,rgba(255,170,80,0) 16%)"
    else:
        shade="linear-gradient(90deg,rgba(255,225,190,1) 0%,rgba(235,210,185,1) 25%,rgba(215,190,168,1) 50%,rgba(235,210,185,1) 75%,rgba(255,225,190,1) 100%)"
        rim="linear-gradient(90deg,rgba(255,165,80,.5) 0%,rgba(255,165,80,0) 14%,rgba(255,165,80,0) 86%,rgba(255,165,80,.5) 100%)"
    vert="linear-gradient(180deg,rgba(150,120,100,1) 0%,rgba(255,255,255,1) 20%,rgba(255,255,255,1) 85%,rgba(140,110,92,1) 100%)"
    return f'''<div style="position:absolute;left:{cx}px;top:{base-hh}px;width:{ww:.0f}px;height:{hh}px;transform:translateX(-50%) rotate({rot}deg);transform-origin:bottom;filter:drop-shadow(16px 4px 14px rgba(0,0,0,.55))">
<img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;filter:url(#tone)">
<div style="{m};background:{shade};mix-blend-mode:multiply"></div>
<div style="{m};background:{vert};mix-blend-mode:multiply"></div>
<div style="{m};background:{rim};mix-blend-mode:screen"></div></div>'''
def refl(src,cx,base,hh,rot=0):
    return f'<img src="{src}" style="position:absolute;left:{cx}px;top:{base}px;height:{hh}px;transform:translateX(-50%) scaleY(-1) rotate({-rot}deg);transform-origin:center;opacity:.22;filter:brightness(.7) sepia(.3) blur(1.5px);-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.9),transparent 30%)">'
def arrivo2(h,st):
    b=340 if st else 84
    base=1000 if st else 790; hh=690 if st else 600; cx=600
    body=f'''<img class="bg" src="{G}{'pietra-916' if st else 'pietra-45'}.png"><div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.55) 0%,rgba(20,16,14,0) {22 if st else 16}%)"></div>
{shadow(cx,base,170)}{bottle(G+'chambolle.png',cx,base,hh)}
<div class="txt" style="top:{96 if not st else 270}px"><div class="k">{GR}Appena arrivato</div></div>
<div class="txt" style="bottom:{b+150}px"><h1 style="font-size:84px;margin-top:0">Chambolle-Musigny <em>VV</em></h1>
<div style="display:flex;align-items:flex-end;justify-content:space-between;margin-top:22px"><div class="sub" style="margin:0">Marchand Frères · Bourgogne · 2022</div>
<div style="font:500 64px/1 'Cormorant Garamond';color:var(--em)">CHF 60.–</div></div></div>{foot(b)}'''
    return page(h,body)
def evento2(h,st):
    b=340 if st else 84
    body=f'''<img class="bg" src="{G}{'degustazione-916' if st else 'degustazione-45'}.png">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,0) {58 if st else 48}%,rgba(20,16,14,.8) {68 if st else 62}%,#14100e {80 if st else 78}%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Degustazione in cantina</div>
<h1 style="font-size:90px;margin-top:24px">Champagne di<br><em>piccoli vignaioli</em></h1>
<div style="display:flex;margin-top:30px;border:1.5px solid rgba(243,237,227,.3);border-radius:18px;width:max-content;overflow:hidden">
<div style="padding:20px 32px;background:var(--grape);color:#fff;text-align:center"><div style="font:500 20px/1 Jost;letter-spacing:.26em">GIOVEDÌ</div><div style="font:500 60px/1 'Cormorant Garamond';margin-top:6px">22.01</div></div>
<div style="padding:20px 32px;font:400 29px/1.45 Jost;color:rgba(243,237,227,.88)">ore 18:30 · 6 Champagne · CHF 45<br>Posti limitati: prenota su uvarara.ch</div></div></div>{foot(b)}'''
    return page(h,body)
def natale2(h,st):
    b=340 if st else 84
    off=170 if st else 0
    base=730+off; bh=540
    bot=''.join(refl(f'{U}img/natale/{n}.png',x,base,hh,r)+shadow(x,base,w)+bottle(f'{U}img/natale/{n}.png',x,base,hh,r,'both') for n,x,r,hh,w in [('monfortino',330,-5,bh*.93,150),('arnoux',540,0,bh,160),('marroneto',750,5,bh*.93,150)])
    body=f'''<img src="{G}natale-45.png" style="position:absolute;left:0;top:{off}px;width:1080px;height:1350px;-webkit-mask-image:linear-gradient(transparent 0,#000 {14 if st else 0}%)">
{bot}
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,0) {int((800+off)/h*100)}%,#14100e {int((1150+off)/h*100)}%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Lucky Christmas Box 2026</div>
<h1 style="font-size:88px;margin-top:24px">Tre grandi vini<br><em>in palio</em> con la tua box</h1>
<div style="display:flex;gap:36px;margin-top:28px;font:500 26px/1 Jost;letter-spacing:.16em;text-transform:uppercase"><span>CHF 149</span><span style="opacity:.5">·</span><span>Solo 99 box</span><span style="opacity:.5">·</span><span style="color:var(--em)">Entro il 16.12</span></div></div>{foot(b)}'''
    return page(h,body)
T['02-appena-arrivato']=arrivo2
T['02b-appena-arrivato-chiaro']=arrivo
T['04-evento']=evento2
T['06-christmas-box']=natale2

def darkphoto(img,pos_post,pos_st,kicker,title,sub,p=None,reel=False):
    def f(h,st):
        b=340 if st else 84
        pp=f'<p class="p">{p}</p>' if p else ''
        body=f'''<img class="bg" src="{U}img/{img}" style="object-position:{pos_st if st else pos_post}">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,.35) 0%,rgba(20,16,14,0) 20%,rgba(20,16,14,0) 42%,rgba(20,16,14,.88) 70%,#14100e 100%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}{kicker}</div><h1>{title}</h1><div class="sub">{sub}</div>{pp}</div>{foot(b)}'''
        return page(h,body)
    return f
def selezione(h,st):
    b=340 if st else 84
    base=720 if not st else 980; bh=520 if not st else 600
    items=[('b1-sermiers','François Secondé','Sermiers 1er Cru',290),('b2-guiborat','Guiborat','Téthys.22',540),('b3-integral','François Secondé','Intégral Zéro Dosage',790)]
    bot=''.join(f'<div style="position:absolute;left:{x-110}px;top:{base-bh+40}px;width:220px;height:{bh-40}px;border-radius:110px 110px 18px 18px;background:#f0e9dd"></div><img src="{U}img/natale/{n}.png" style="position:absolute;left:{x}px;top:{base-bh}px;height:{bh}px;transform:translateX(-50%);filter:drop-shadow(0 14px 16px rgba(35,29,26,.25))"><div style="position:absolute;left:{x-150}px;width:300px;top:{base+26}px;text-align:center"><div style="font:500 20px/1.2 Jost;letter-spacing:.2em;text-transform:uppercase;color:#7a6f66">{p}</div><div style="font:500 34px/1.15 \'Cormorant Garamond\';margin-top:8px">{w}</div></div>' for n,p,w,x in items)
    body=f'''<div class="txt" style="top:{96 if not st else 270}px"><div class="k">{GR}La selezione di dicembre</div></div>{bot}
<div class="txt" style="bottom:{b+130}px"><h1 style="font-size:92px">Champagne di<br><em>piccoli vignaioli</em></h1></div>{foot(b,True)}'''
    return page(h,body,'light')
T['07-selezione']=selezione
T['08-dietro-le-quinte']=darkphoto('botti.webp','30% 50%','40% 50%','Dietro le quinte','Dove nasce<br><em>un grande vino</em>','Il tempo, il legno, la pazienza')
T['09-racconti-guiborat']=darkphoto('vite-antica.webp','40% 50%','45% 50%','Racconti di Vigna · N° 07','Guiborat','Cramant · Côte des Blancs','Chardonnay di Grand Cru su terreni di gesso: freschezza e precisione.')
T['10-weekend']=darkphoto('tessere/rossi.webp','50% 40%','50% 40%','Per il weekend','Brasato e<br><em>Barolo</em>','Il nostro consiglio su uvarara.ch')
T['11-novita']=darkphoto('vini-riflessi.webp','62% 50%','62% 50%','Novità in cantina','Arrivi<br><em>d\'autunno</em>','Nuove etichette su uvarara.ch')

def brindisi(h,st):
    b=340 if st else 84
    body=f'''<img class="bg" src="{G}{'brindisi-916' if st else 'brindisi-45'}.png">
<div class="sh" style="background:linear-gradient(180deg,rgba(20,16,14,0) {46 if st else 50}%,rgba(20,16,14,.5) {60 if st else 62}%,rgba(20,16,14,.75) 100%)"></div>
<div class="txt" style="bottom:{b+150}px"><div class="k">{GR}Aspettando le feste</div>
<h1 style="font-size:{96 if st else 90}px;margin-top:24px">Le feste iniziano<br>con un <em>brindisi</em></h1>
<div style="display:flex;margin-top:32px;border:1.5px solid rgba(243,237,227,.3);border-radius:18px;width:max-content;overflow:hidden">
<div style="padding:20px 32px;background:var(--grape);color:#fff;text-align:center"><div style="font:500 20px/1 Jost;letter-spacing:.26em">LUNEDÌ</div><div style="font:500 60px/1 'Cormorant Garamond';margin-top:6px">21.12</div></div>
<div style="padding:20px 32px;font:400 29px/1.45 Jost;color:rgba(243,237,227,.88)">dalle 8:00 alle 18:00<br>Via Ponteggia 21 · Cadempino</div></div>
<p class="p" style="font-size:{31 if st else 29}px;margin-top:26px">Un brindisi insieme, gli ultimi regali, i pacchetti confezionati e un consiglio per i vini delle feste.</p></div>{foot(b)}'''
    return page(h,body)
T['12-brindisi']=brindisi
def brindisi2(h,st):
    import re as _re
    out=brindisi(h,st).replace('brindisi-916.png','brindisi2-916.png').replace('brindisi-45.png','brindisi2-45.png')
    if not st: out=_re.sub(r'<p class="p"[^>]*>.*?</p>','',out)
    return out
T['12b-brindisi-elegante']=brindisi2

T=dict(sorted(T.items()))
only=sys.argv[2:] 
with sync_playwright() as p:
    br=p.chromium.launch()
    for name,f in T.items():
        if only and name not in only: continue
        for st,h,suf in [(False,1350,'post'),(True,1920,'storia')]:
            pg=br.new_page(viewport={'width':1080,'height':h})
            open('/home/claude/ig/_t.html','w').write(f(h,st)); pg.goto('http://localhost:8790/ig/_t.html',wait_until='networkidle'); pg.wait_for_timeout(300)
            pg.screenshot(path=f'{OUT}/{name}-{suf}.png'); pg.close()
    br.close()

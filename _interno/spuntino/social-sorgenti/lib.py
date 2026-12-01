# Le 3 composizioni (A cerchio, B editoriale, C pellicola) applicate a Gennaro, fondue, brunch, vino.
import os
D = 'file://' + os.getcwd() + '/'
def page(img, body, dark=False, pos='center', grade=''):
  col = '#3b1a0b' if dark else '#f3ebdf'
  sh = 'none' if dark else '0 2px 20px rgba(30,12,4,.55)'
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>
.t{{position:absolute;color:{col};text-shadow:{sh}}}
.rg{{font-family:'Righteous';text-transform:uppercase;line-height:.86}}
.fr{{font-family:'Fraunces';font-weight:300;letter-spacing:-.02em;line-height:1}}
.sc{{font-family:'Sacramento';line-height:.85}}
.lab{{font:600 30px/1 'Josefin Sans';letter-spacing:.32em;text-transform:uppercase}}
.inf{{font:400 26px/1.55 'Josefin Sans';letter-spacing:.22em;text-transform:uppercase}}
.blob{{position:absolute;transform:rotate(-6deg);filter:drop-shadow(0 4px 16px rgba(0,0,0,.3))}}
.bigd{{color:#2a130a!important;text-shadow:none!important;font-weight:400!important}}
.vert{{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}}
.rule{{border-top:1.5px solid {col}}}
.row{{display:flex;justify-content:space-between}}
.row[style*="bottom"]{{right:250px!important}}
.frame{{position:absolute;inset:56px;border:2px solid {col};opacity:.85}}
.edge{{position:absolute;left:56px;right:56px;display:flex;justify-content:space-between;font:600 20px/1 'Josefin Sans';letter-spacing:.3em;color:{'#8c3c20' if dark else '#d8a64c'}}}
</style></head><body><div class="bg" style="background-image:url({img});background-position:{pos}"></div>
<div class="grade" style="background:{grade or 'transparent'}"></div>{body}<img class="stamp" src="logo.png" style="width:124px;right:84px;bottom:84px"><div class="grain" style="opacity:.14"></div></body></html>'''
def blob(l,t,w,h): return f'<img class="blob" src="cerchio-oro.png" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px">'
def edges(top, bot):
  f = lambda a: ''.join(f'<span>{x}</span>' for x in a)
  return f'<div class="frame"></div><div class="edge" style="top:20px">{f(top)}</div><div class="edge" style="bottom:20px">{f(bot)}</div>'
TOPG = 'linear-gradient(160deg,rgba(20,10,5,.55),transparent 55%)'
BOTG = 'linear-gradient(0deg,rgba(15,8,4,.85),rgba(15,8,4,.4) 30%,transparent 50%)'

def U(w, c):
  return f'<svg width="{w}" height="30" viewBox="0 0 {w} 30"><path d="M4 22 C {w*.3:.0f} 8, {w*.65:.0f} 6, {w-4} 12" stroke="{c}" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>'
def HP(img, t, scr, sw, hrs, ad, dark=False, grade='linear-gradient(165deg,rgba(20,10,5,.4),transparent 60%)', extra=''):
  col = '#3b1a0b' if dark else '#f3ebdf'
  sh = 'none' if dark else '0 2px 18px rgba(40,15,5,.5)'
  return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="post.css"><style>
.ttl{{top:{t['tt']}px;left:80px;font-size:{t['ts']}px;color:{col}}}
.scr2{{position:absolute;left:84px;font:400 {t.get('ss',112)}px/.82 'Sacramento';transform:rotate(-5deg);transform-origin:left top}}
.scr2 svg{{display:block;margin:4px 0 0 -10px}}
.hrs{{position:absolute;left:84px;font:600 {t.get('hs',50)}px/1 'Josefin Sans';letter-spacing:.03em}}
.hrs span{{font-size:30px;letter-spacing:.14em;margin-right:18px;opacity:.9}}
.ad{{position:absolute;left:84px;font:400 28px/1.5 'Josefin Sans';letter-spacing:.16em;text-transform:uppercase;opacity:.92}}
.ttl,.scr2,.hrs,.ad{{color:{col};text-shadow:{sh}}}
</style></head><body>
<div class="bg" style="background-image:url({img})"></div><div class="grade" style="background:{grade}"></div>
<div class="ttl">Spuntino<br>2.0</div>
<div class="scr2" style="top:{t['st']}px">{scr}{U(sw, col)}</div>
<div class="hrs" style="{t['hp']}">{hrs}</div>
<div class="ad" style="{t['ap']}">{ad}</div>{extra}
<img class="stamp" src="logo.png" style="width:124px;right:84px;bottom:84px"><div class="grain" style="opacity:.14"></div></body></html>'''

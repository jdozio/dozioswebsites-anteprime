# Prepara i livelli della pizza "da spot" per il sito: python3 prep.py <cartella sorgente> <cartella uscita>
import sys, os, json, math
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
GLO = '/home/claude/dozioswebsites-anteprime/_interno/lampara/gpt2/'   # originali 1254 per le misure
def load(n):
    p = os.path.join(SRC, n + '.png')
    if not os.path.exists(p): p = GLO + n + '.png'
    return Image.open(p).convert('RGB')
def arr(im): return np.asarray(im).astype(np.float32) / 255

# ---------- pizze (stessa inquadratura) ----------
CX, CY, HALF = 618.0, 626.0, 608.0   # nelle coordinate 1254
PIZ_OUT = 2048
for i, n in enumerate(['01-impasto', '02-pomodoro', '03-cotta-pomodoro', '04-margherita']):
    im = load(n); k = im.width / 1254
    box = tuple(int(round(v * k)) for v in (CX - HALF, CY - HALF, CX + HALF, CY + HALF))
    c = im.crop(box); a = arr(c)
    m = a.max(-1) > 0.11
    m = nd.binary_opening(m, iterations=max(1, int(2 * k)))
    lab, kk = nd.label(m); sz = nd.sum(m, lab, range(1, kk + 1)); m = lab == (np.argmax(sz) + 1)
    m = nd.binary_fill_holes(m); m = nd.binary_erosion(m, iterations=max(1, int(1.5 * k)))
    al = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1 * k))
    c.putalpha(al)
    side = min(PIZ_OUT, c.width)
    c = c.resize((side, side), Image.LANCZOS)
    c.save(f'{OUT}/p{i + 1}.webp', quality=90, method=6)
    print('pizza', n, c.size)

# ---------- posizioni di mozzarella e basilico nella pizza finita ----------
a4 = arr(load('04-margherita').resize((1254, 1254), Image.LANCZOS))
mx = a4.max(-1); mn = a4.min(-1); S = (mx - mn) / np.maximum(mx, 1e-3)
yy, xx = np.mgrid[:1254, :1254]; d = np.hypot(xx - 619, yy - 625)
def blobs(m, minsz, close):
    m = nd.binary_opening(nd.binary_closing(m, iterations=close), iterations=2); m = nd.binary_fill_holes(m)
    lab, k = nd.label(m); out = []
    for j in range(1, k + 1):
        pm = lab == j
        if pm.sum() < minsz: continue
        out.append(pm)
    return out
def pca(pm):
    ys, xs = np.nonzero(pm); cx, cy = xs.mean(), ys.mean()
    X = np.stack([xs - cx, ys - cy]); w, v = np.linalg.eigh(np.cov(X)); u = v[:, 1]
    t = u @ X; tip = 1 if abs(t.max()) > abs(t.min()) else -1
    ang = math.atan2(u[1] * tip, u[0] * tip)          # direzione verso la punta
    return cx, cy, t.max() - t.min(), ang, pm.sum()
toLocal = lambda x, y: ((x - CX) / HALF, (y - CY) / HALF)  # unità: metà lato dell'immagine pizza
mz_t = []
for pm in blobs((S < 0.32) & (mx > 0.78) & (d < 470), 3000, 4):
    cx, cy, L, ang, A = pca(pm); x, y = toLocal(cx, cy); mz_t.append({'x': x, 'y': y, 'area': A / HALF ** 2})
bs_t = []
for pm in blobs((a4[..., 1] > a4[..., 0] * 1.15) & (a4[..., 1] > a4[..., 2] * 1.2) & (mx > 0.12) & (d < 520), 2500, 8):
    pm2 = nd.binary_opening(pm, iterations=6)
    cx, cy, L, ang, A = pca(pm2 if pm2.sum() > 500 else pm); x, y = toLocal(cx, cy)
    bs_t.append({'x': x, 'y': y, 'len': L / HALF, 'ang': ang})
print('mozz', len(mz_t), 'basil', len(bs_t))

# ---------- ritagli dei singoli pezzi ----------
def cut_sheet(n, prefix, thr, opening_for_axis):
    im = load(n); k = im.width / 1254; a = arr(im)
    m = a.max(-1) > thr
    m = nd.binary_opening(m, iterations=max(1, int(2 * k)))
    lab, kk = nd.label(m); pieces = []
    for j in range(1, kk + 1):
        pm = lab == j
        if pm.sum() < 4000 * k * k: continue
        pm = nd.binary_fill_holes(pm)
        ys, xs = np.nonzero(pm); pad = int(8 * k)
        x0, y0, x1, y1 = max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)
        sub = pm[y0:y1, x0:x1]
        er = nd.binary_erosion(sub, iterations=max(1, int(1.2 * k)))
        al = Image.fromarray((er * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.9 * k))
        c = im.crop((x0, y0, x1, y1)); c.putalpha(al)
        lim = 700
        if max(c.size) > lim:
            s = lim / max(c.size); c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
        name = f'{prefix}{len(pieces) + 1}'
        c.save(f'{OUT}/{name}.webp', quality=90, method=6)
        sm = sub.astype(float)
        if opening_for_axis:
            o = nd.binary_opening(sub, iterations=int(7 * k)); sm = o if o.sum() > 100 else sub
        cx, cy, L, ang, A = pca(sm.astype(bool))
        pieces.append({'n': name, 'w': c.width, 'h': c.height, 'area': float(A) / (x1 - x0) / (y1 - y0),
                       'len': L / (x1 - x0), 'ang': ang, 'cx': (cx) / (x1 - x0), 'cy': (cy) / (y1 - y0)})
    print(prefix, len(pieces))
    return pieces
raw = cut_sheet('05-mozzarella-cruda', 'm', 0.16, False)
bas = cut_sheet('06-basilico', 'b', 0.10, True)

# accoppiamento per dimensione: pezzo crudo più grande -> macchia fusa più grande
mz_t.sort(key=lambda t: -t['area']); raw.sort(key=lambda p: -p['area'] * p['w'] * p['h'])
place_m = []
for t, p in zip(mz_t, raw):
    # area del pezzo crudo ≈ 55% della macchia fusa
    wnorm = 1.5 * math.sqrt(0.55 * t['area'] / p['area']) * math.sqrt(p['w'] / p['h'])   # larghezza in unità pizza
    place_m.append({'n': p['n'], 'x': t['x'], 'y': t['y'], 'w': wnorm, 'r': (len(place_m) * 2.399) % 6.283})
bs_t.sort(key=lambda t: -t['len']); bas.sort(key=lambda p: -p['len'] * p['w'])
place_b = []
for t, p in zip(bs_t, bas):
    wnorm = 1.15 * t['len'] / p['len']
    rot = t['ang'] - p['ang']
    place_b.append({'n': p['n'], 'x': t['x'], 'y': t['y'], 'w': wnorm, 'r': rot, 'cx': p['cx'], 'cy': p['cy']})

# ---------- pala ----------
pl = load('11-pala'); k = pl.width / 1254; a = arr(pl)
m = a.max(-1) > 0.1; m = nd.binary_opening(m, iterations=max(1, int(2 * k)))
lab, kk = nd.label(m); sz = nd.sum(m, lab, range(1, kk + 1)); m = lab == (np.argmax(sz) + 1)
holes = nd.binary_fill_holes(m) & ~m; hl, hk = nd.label(holes)
for j in range(1, hk + 1):
    if (hl == j).sum() < 3000 * k * k: m |= (hl == j)
dt = nd.distance_transform_edt(m); py, px = np.unravel_index(np.argmax(dt), dt.shape); pr = dt[py, px]
er = nd.binary_erosion(m, iterations=max(1, int(1.5 * k)))
al = Image.fromarray((er * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0 * k))
pl.putalpha(al); s = min(1.0, 2048 / pl.width)
pl = pl.resize((int(pl.width * s), int(pl.height * s)), Image.LANCZOS); pl.save(f'{OUT}/pala.webp', quality=90, method=6)
sh = Image.fromarray((m * 255).astype('uint8')).resize((pl.width, pl.height)).filter(ImageFilter.GaussianBlur(pl.width * 0.012))
blk = Image.new('RGBA', sh.size, (0, 0, 0, 0)); blk.putalpha(sh); blk.save(f'{OUT}/pala-ombra.webp', quality=80)
pala = {'w': pl.width, 'h': pl.height, 'cx': px / m.shape[1], 'cy': py / m.shape[0], 'r': pr / m.shape[1]}
print('pala', pala)

# ---------- fuoco, braci, fumo (fondo nero: si sommano come luce) ----------
im = Image.open(GLO + '08-fiamme.png').convert('RGB').resize((1600, 900), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
im = im.rotate(-90, expand=True); a = np.asarray(im).astype(np.float32)
a = np.clip((a - 14) * 1.06, 0, 255)                       # nero puro: niente bordi quando si somma come luce
fx = np.linspace(1, 0, a.shape[1])[None, :, None]           # sfuma verso l'interno
fy = np.sin(np.linspace(0, np.pi, a.shape[0]))[:, None, None] ** 0.6
a = a * np.clip(fx * 1.6, 0, 1) ** 1.2 * fy
Image.fromarray(a.astype('uint8')).save(f'{OUT}/fuoco-lato.webp', quality=88, method=6)
im = Image.open(GLO + '09-braci.png').convert('RGB'); im = im.crop((0, 0, im.width, int(im.height * 0.66))).resize((1600, 600), Image.LANCZOS)
a = np.asarray(im).astype(np.float32); ramp = np.linspace(1, 0.15, a.shape[0])[:, None, None] ** 0.3 * np.linspace(0.2, 1, a.shape[0])[::-1][:, None, None] ** 0
Image.fromarray(np.clip((a - 10) * 1.05, 0, 255).astype('uint8')).save(f'{OUT}/faville.webp', quality=86, method=6)
Image.fromarray(np.clip((np.asarray(Image.open(GLO + '10-fumo.png').convert('RGB').resize((1600, 900), Image.LANCZOS)).astype(np.float32) - 10) * 1.05, 0, 255).astype('uint8')).save(f'{OUT}/fumo.webp', quality=86, method=6)

disc = Image.new('L', (512, 512), 0)
from PIL import ImageDraw
ImageDraw.Draw(disc).ellipse((256 - 246, 256 - 246, 256 + 246, 256 + 246), fill=255)
disc = disc.filter(ImageFilter.GaussianBlur(10)); blk = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); blk.putalpha(disc); blk.save(f'{OUT}/pizza-ombra.webp', quality=80)
json.dump({'mozz': place_m, 'basil': place_b, 'pala': pala}, open(f'{OUT}/scena.json', 'w'), indent=1)
print('ok')

# La Lampara — scena pizza: pala, ingredienti, forno, cottura.
# Uso: blender -b --factory-startup --python build.py -- [frames start end] [res%]
import bpy, bmesh, json, math, os, sys, random
from mathutils import Vector, Euler

HOME = os.path.expanduser('~/lampara-3d')
TEX = HOME + '/tex/'
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
random.seed(4)

# ---------- reset ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 220
sc.render.fps = 30

PX = 1254.0
CX, CY = 592.0, 661.0          # centro pizza nell'immagine A
RPX = 444.0                    # raggio pizza (px)
RS = 350.0                     # raggio pomodoro (px)
S = 0.16 / RPX                 # metri per pixel
def p2w(px, py): return ((px - CX) * S, -(py - CY) * S)

def img(name):
    p = TEX + name
    im = bpy.data.images.load(p, check_existing=True)
    return im

# ---------- helpers materiali ----------
def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); out.location = (900, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled'); bsdf.location = (600, 0)
    nt.links.new(bsdf.outputs[0], out.inputs[0])
    return m, nt, bsdf, out
def N(nt, t, loc=(0, 0), **kw):
    n = nt.nodes.new(t); n.location = loc
    for k, v in kw.items():
        setattr(n, k, v)
    return n
def L(nt, a, b): nt.links.new(a, b)

# valori animati condivisi (nodi Value nei materiali, guidati da driver su proprietà della scena)
sc['cook'] = 0.0; sc['spread'] = 0.0; sc['fire'] = 0.0
def drv_value(nt, prop, loc):
    v = N(nt, 'ShaderNodeValue', loc)
    d = v.outputs[0].driver_add('default_value').driver
    d.type = 'AVERAGE'; var = d.variables.new(); var.name = 'x'; var.type = 'SINGLE_PROP'
    var.targets[0].id_type = 'SCENE'; var.targets[0].id = sc; var.targets[0].data_path = '["%s"]' % prop
    return v

# ---------- tavolo (legno d'ulivo scurito) ----------
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0.6, -0.0121))
table = bpy.context.object; table.name = 'Tavolo'
m, nt, b, o = new_mat('Tavolo')
tc = N(nt, 'ShaderNodeTexCoord', (-900, 0)); mp = N(nt, 'ShaderNodeMapping', (-700, 0))
mp.inputs['Scale'].default_value = (7, 7, 7)
ti = N(nt, 'ShaderNodeTexImage', (-500, 0)); ti.image = img('D5-ulivo.png'); ti.interpolation = 'Cubic'
L(nt, tc.outputs['UV'], mp.inputs[0]); L(nt, mp.outputs[0], ti.inputs[0])
mul = N(nt, 'ShaderNodeMix', (200, 0)); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
mul.inputs['Factor'].default_value = 1; mul.inputs['B'].default_value = (0.05, 0.038, 0.03, 1)
L(nt, ti.outputs[0], mul.inputs['A']); L(nt, mul.outputs['Result'], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = 0.62
table.data.materials.append(m)

# ---------- pala (sagoma dalla foto A) ----------
outline = json.load(open(HOME + '/tex/peel.json'))['outline']
bm = bmesh.new()
vs = [bm.verts.new((*p2w(x, y), 0)) for x, y in outline]
f = bm.faces.new(vs)
bmesh.ops.triangulate(bm, faces=[f])
me = bpy.data.meshes.new('Pala'); bm.to_mesh(me); bm.free()
peel = bpy.data.objects.new('Pala', me); sc.collection.objects.link(peel)
# UV planari dalla foto
uvl = me.uv_layers.new(name='UV')
for poly in me.polygons:
    for li in poly.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co
        uvl.data[li].uv = ((v.x / S + CX) / PX, 1 - ((-v.y / S + CY) / PX))
sol = peel.modifiers.new('sp', 'SOLIDIFY'); sol.thickness = 0.012; sol.offset = -1
sol.material_offset = 1; sol.material_offset_rim = 1
bev = peel.modifiers.new('bv', 'BEVEL'); bev.width = 0.002; bev.segments = 2
m, nt, b, o = new_mat('Pala')
uv = N(nt, 'ShaderNodeUVMap', (-700, 0)); uv.uv_map = 'UV'
ia = N(nt, 'ShaderNodeTexImage', (-400, 0)); ia.image = img('A-cruda.png'); ia.extension = 'EXTEND'
L(nt, uv.outputs[0], ia.inputs[0]); L(nt, ia.outputs[0], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = 0.5
peel.data.materials.append(m)
m2, nt2, b2, o2 = new_mat('PalaBordo'); b2.inputs['Base Color'].default_value = (0.09, 0.045, 0.02, 1); b2.inputs['Roughness'].default_value = 0.55
peel.data.materials.append(m2)
for p in me.polygons: p.use_smooth = False

# ---------- pizza ----------
RING = [i / 40 for i in range(41)]   # raggi normalizzati
SEG = 160
def h(r):  # profilo: centro sottile, cornicione gonfio
    if r < 0.78: return 0.0045
    if r < 0.88:
        t = (r - 0.78) / 0.10; return 0.0045 + 0.016 * math.sin(t * math.pi / 2) ** 1.4
    t = (r - 0.88) / 0.12; return 0.0205 * math.cos(t * math.pi / 2) ** 0.8 + 0.002
bm = bmesh.new(); rings = []
for ri, r in enumerate(RING):
    row = []
    for s in range(SEG if r > 0 else 1):
        a = 2 * math.pi * s / SEG
        wob = 1 + (0.012 * math.sin(a * 5 + 1) + 0.008 * math.sin(a * 11)) * (r > 0.8)
        rr = r * RPX * S * wob
        z = h(r) * (1 + 0.18 * math.sin(a * 7 + 2) * (0.78 < r < 0.98))
        row.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr, z)))
    rings.append(row)
for ri in range(1, len(rings)):
    a_, b_ = rings[ri - 1], rings[ri]
    for s in range(SEG):
        if len(a_) == 1: bm.faces.new((a_[0], b_[s], b_[(s + 1) % SEG]))
        else: bm.faces.new((a_[s], b_[s], b_[(s + 1) % SEG], a_[(s + 1) % SEG]))
# fondo
bot = [bm.verts.new((v.co.x, v.co.y, 0.0005)) for v in rings[-1]]
for s in range(SEG):
    bm.faces.new((rings[-1][s], bot[s], bot[(s + 1) % SEG], rings[-1][(s + 1) % SEG]))
bm.faces.new(list(reversed(bot)))
me = bpy.data.meshes.new('Pizza'); bm.to_mesh(me); bm.free()
pizza = bpy.data.objects.new('Pizza', me); sc.collection.objects.link(pizza)
uvl = me.uv_layers.new(name='UV')
for poly in me.polygons:
    poly.use_smooth = True
    for li in poly.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co
        uvl.data[li].uv = ((v.x / S + CX) / PX, 1 - ((-v.y / S + CY) / PX))
pizza.modifiers.new('sub', 'SUBSURF').levels = 1

m, nt, b, o = new_mat('Pizza')
uv = N(nt, 'ShaderNodeUVMap', (-1500, 0)); uv.uv_map = 'UV'
ibase = N(nt, 'ShaderNodeTexImage', (-1100, 300)); ibase.image = img('A-base.png'); ibase.extension = 'EXTEND'
icook = N(nt, 'ShaderNodeTexImage', (-1100, -100)); icook.image = img('B-cotta.png'); icook.extension = 'EXTEND'
# impasto senza pomodoro (D1) a ripetizione
mpd = N(nt, 'ShaderNodeMapping', (-1300, 600)); mpd.inputs['Scale'].default_value = (3, 3, 3)
idough = N(nt, 'ShaderNodeTexImage', (-1100, 650)); idough.image = img('D1-impasto.png')
for n_ in (ibase, icook): L(nt, uv.outputs[0], n_.inputs[0])
L(nt, uv.outputs[0], mpd.inputs[0]); L(nt, mpd.outputs[0], idough.inputs[0])
# maschera del pomodoro che si stende dal centro
cen = N(nt, 'ShaderNodeVectorMath', (-1100, 950), operation='DISTANCE')
cen.inputs[1].default_value = (CX / PX, 1 - CY / PX, 0)
L(nt, uv.outputs[0], cen.inputs[0])
noi = N(nt, 'ShaderNodeTexNoise', (-1100, 1200)); noi.inputs['Scale'].default_value = 9
spread = drv_value(nt, 'spread', (-1100, 1400))
# soglia = spread*(RS/PX)*1.06 + (noise-0.5)*0.03
mt = N(nt, 'ShaderNodeMath', (-850, 1400), operation='MULTIPLY'); mt.inputs[1].default_value = RS / PX * 1.06
L(nt, spread.outputs[0], mt.inputs[0])
nz = N(nt, 'ShaderNodeMath', (-850, 1200), operation='MULTIPLY_ADD'); nz.inputs[1].default_value = 0.035; nz.inputs[2].default_value = -0.017
L(nt, noi.outputs['Fac'], nz.inputs[0])
thr = N(nt, 'ShaderNodeMath', (-650, 1300), operation='ADD'); L(nt, mt.outputs[0], thr.inputs[0]); L(nt, nz.outputs[0], thr.inputs[1])
dd = N(nt, 'ShaderNodeMath', (-450, 1100), operation='SUBTRACT'); L(nt, thr.outputs[0], dd.inputs[0]); L(nt, cen.outputs['Value'], dd.inputs[1])
sm = N(nt, 'ShaderNodeMapRange', (-250, 1100)); sm.inputs['From Min'].default_value = -0.004; sm.inputs['From Max'].default_value = 0.004
L(nt, dd.outputs[0], sm.inputs['Value'])
# fuori dal pomodoro la foto mostra già il cornicione: maschera bordo
rim = N(nt, 'ShaderNodeMapRange', (-250, 900)); rim.inputs['From Min'].default_value = RS / PX + 0.004; rim.inputs['From Max'].default_value = RS / PX + 0.018
L(nt, cen.outputs['Value'], rim.inputs['Value'])
reveal = N(nt, 'ShaderNodeMath', (-50, 1000), operation='MAXIMUM'); L(nt, sm.outputs[0], reveal.inputs[0]); L(nt, rim.outputs[0], reveal.inputs[1])
# impasto tinto come quello della foto
tint = N(nt, 'ShaderNodeMix', (-700, 650)); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs['Factor'].default_value = 1
tint.inputs['B'].default_value = (0.88, 0.8, 0.68, 1); L(nt, idough.outputs[0], tint.inputs['A'])
raw = N(nt, 'ShaderNodeMix', (150, 500)); raw.data_type = 'RGBA'
L(nt, reveal.outputs[0], raw.inputs['Factor']); L(nt, tint.outputs['Result'], raw.inputs['A']); L(nt, ibase.outputs[0], raw.inputs['B'])
cook = drv_value(nt, 'cook', (-100, -300))
fin = N(nt, 'ShaderNodeMix', (350, 200)); fin.data_type = 'RGBA'
L(nt, cook.outputs[0], fin.inputs['Factor']); L(nt, raw.outputs['Result'], fin.inputs['A']); L(nt, icook.outputs[0], fin.inputs['B'])
# fianchi del cornicione: texture d'impasto/crosta invece della foto stirata
geo = N(nt, 'ShaderNodeNewGeometry', (-400, -700))
sepn = N(nt, 'ShaderNodeSeparateXYZ', (-200, -700)); L(nt, geo.outputs['Normal'], sepn.inputs[0])
slope = N(nt, 'ShaderNodeMapRange', (0, -700)); slope.inputs['From Min'].default_value = 0.97; slope.inputs['From Max'].default_value = 0.72
L(nt, sepn.outputs['Z'], slope.inputs['Value'])
mpc = N(nt, 'ShaderNodeMapping', (-1300, -900)); mpc.inputs['Scale'].default_value = (4, 4, 4); L(nt, uv.outputs[0], mpc.inputs[0])
icr = N(nt, 'ShaderNodeTexImage', (-1100, -900)); icr.image = img('D2-crosta.png'); L(nt, mpc.outputs[0], icr.inputs[0])
sdr = N(nt, 'ShaderNodeMix', (200, -800)); sdr.data_type = 'RGBA'
L(nt, cook.outputs[0], sdr.inputs['Factor']); L(nt, tint.outputs['Result'], sdr.inputs['A']); L(nt, icr.outputs[0], sdr.inputs['B'])
fin2 = N(nt, 'ShaderNodeMix', (450, 0)); fin2.data_type = 'RGBA'
sl2 = N(nt, 'ShaderNodeMath', (300, -700), operation='MULTIPLY'); sl2.inputs[1].default_value = 0.75; L(nt, slope.outputs[0], sl2.inputs[0])
L(nt, sl2.outputs[0], fin2.inputs['Factor']); L(nt, fin.outputs['Result'], fin2.inputs['A']); L(nt, sdr.outputs['Result'], fin2.inputs['B'])
L(nt, fin2.outputs['Result'], b.inputs['Base Color'])
rough = N(nt, 'ShaderNodeMapRange', (350, -200)); rough.inputs['To Min'].default_value = 0.42; rough.inputs['To Max'].default_value = 0.62
L(nt, cook.outputs[0], rough.inputs['Value']); L(nt, rough.outputs['Result'], b.inputs['Roughness'])
bw = N(nt, 'ShaderNodeRGBToBW', (350, -450)); L(nt, fin2.outputs['Result'], bw.inputs[0])
bump = N(nt, 'ShaderNodeBump', (450, -500)); bump.inputs['Strength'].default_value = 0.12; bump.inputs['Distance'].default_value = 0.001
L(nt, bw.outputs[0], bump.inputs['Height']); L(nt, bump.outputs[0], b.inputs['Normal'])
b.inputs['Subsurface Weight'].default_value = 0.15
pizza.data.materials.append(m)

# ---------- ingredienti che cadono (ritagli dalla foto A) ----------
pieces = json.load(open(TEX + 'pieces.json'))
tops = []
for i, p in enumerate(pieces):
    w, hh = p['w'] * S, p['h'] * S
    cx_, cy_ = p2w(p['x0'] + p['w'] / 2, p['y0'] + p['h'] / 2)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=24, size=1, location=(0, 0, 0))
    ob = bpy.context.object; ob.name = p['n']; ob.scale = (w * (1.12 if p['k'] == 'mozz' else 1), hh * (1.12 if p['k'] == 'mozz' else 1), 1)
    bpy.ops.object.transform_apply(scale=True)
    mat, nt, b, o = new_mat('M_' + p['n'])
    ti = N(nt, 'ShaderNodeTexImage', (-500, 0)); ti.image = img('cut_%s.png' % p['n']); ti.extension = 'CLIP'
    L(nt, ti.outputs['Color'], b.inputs['Base Color'])
    fade = drv_value(nt, 'cook', (-500, -300))
    inv = N(nt, 'ShaderNodeMapRange', (-250, -300)); inv.inputs['From Min'].default_value = 0.15; inv.inputs['From Max'].default_value = 0.55
    inv.inputs['To Min'].default_value = 1; inv.inputs['To Max'].default_value = 0
    L(nt, fade.outputs[0], inv.inputs['Value'])
    am = N(nt, 'ShaderNodeMath', (0, -200), operation='MULTIPLY'); L(nt, ti.outputs['Alpha'], am.inputs[0]); L(nt, inv.outputs['Result'], am.inputs[1])
    L(nt, am.outputs[0], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.35 if p['k'] == 'mozz' else 0.3
    if p['k'] == 'mozz': b.inputs['Subsurface Weight'].default_value = 0.25
    ob.data.materials.append(mat)
    # rilievo: la mozzarella è più spessa al centro
    tex = bpy.data.textures.new('T_' + p['n'], 'IMAGE'); tex.image = img('cut_%s.png' % p['n']); tex.use_alpha = True
    dsp = ob.modifiers.new('d', 'DISPLACE'); dsp.texture = tex; dsp.texture_coords = 'UV'; dsp.mid_level = 0
    dsp.strength = 0.012 if p['k'] == 'mozz' else 0.002
    ob.modifiers.new('s', 'SUBSURF').levels = 1
    for poly in ob.data.polygons: poly.use_smooth = True
    ob.location = (cx_, cy_, 0.0052 if p['k'] == 'mozz' else 0.0085 + i * 0.0001)
    tops.append((ob, p))

# ---------- tutto il gruppo pala+pizza su un empty, manico verso la camera ----------
rig = bpy.data.objects.new('PalaRig', None); sc.collection.objects.link(rig)
for ob in [peel, pizza] + [t[0] for t in tops]:
    ob.parent = rig
rig.rotation_euler = (0, 0, math.radians(-140))

# ---------- forno ----------
YO = 0.98
oven = bpy.data.objects.new('Forno', None); sc.collection.objects.link(oven)
oven.location = (0, YO, -0.0121)
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=0.62, location=(0, 0, 0))
dome = bpy.context.object; dome.name = 'Cupola'; dome.scale = (1, 1, 0.68)
bm = bmesh.new(); bm.from_mesh(dome.data)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.001], context='VERTS')
bm.to_mesh(dome.data); bm.free()
sd = dome.modifiers.new('s', 'SOLIDIFY'); sd.thickness = 0.1; sd.material_offset = 1
# bocca ad arco
def arch_cutter(w, hgt, depth, name):
    bm = bmesh.new()
    r = w / 2; pts = [(-r, 0)]
    for k in range(25):
        a = math.pi - math.pi * k / 24
        pts.append((math.cos(a) * r, hgt + math.sin(a) * r))
    pts.append((r, 0))
    vf = [bm.verts.new((x, -depth / 2, z)) for x, z in pts]
    vb = [bm.verts.new((x, depth / 2, z)) for x, z in pts]
    bm.faces.new(vf); bm.faces.new(list(reversed(vb)))
    n = len(pts)
    for k in range(n):
        bm.faces.new((vf[k], vf[(k + 1) % n], vb[(k + 1) % n], vb[k]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob
cut = arch_cutter(0.44, 0.06, 0.6, 'Taglio'); cut.location = (0, -0.5, -0.01)
cut.scale = (1, 1, 1)
bo = dome.modifiers.new('b', 'BOOLEAN'); bo.object = cut; bo.operation = 'DIFFERENCE'; bo.solver = 'EXACT'
cut.hide_render = True; cut.hide_viewport = True
# facciata ad arco (volta d'ingresso) con bordo in ottone
face_o = arch_cutter(0.64, 0.12, 0.16, 'Volta')
face_i = arch_cutter(0.44, 0.06, 0.4, 'VoltaTaglio'); face_i.location = (0, 0, -0.01); face_i.hide_render = True; face_i.hide_viewport = True
bo2 = face_o.modifiers.new('b', 'BOOLEAN'); bo2.object = face_i; bo2.operation = 'DIFFERENCE'; bo2.solver = 'EXACT'
face_o.location = (0, -0.6, 0)
face_i.parent = face_o
# ottone: curva lungo l'arco
cu = bpy.data.curves.new('Ottone', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.011; cu.bevel_resolution = 4
sp_ = cu.splines.new('POLY'); r = 0.235; pts = [(-r, 0)]
for k in range(33):
    a = math.pi - math.pi * k / 32; pts.append((math.cos(a) * r, 0.06 + math.sin(a) * r))
pts.append((r, 0)); sp_.points.add(len(pts) - 1)
for k, (x, z) in enumerate(pts): sp_.points[k].co = (x, -0.085, z, 1)
brass = bpy.data.objects.new('Ottone', cu); sc.collection.objects.link(brass)
brass.parent = face_o
for ob in (dome, face_o, cut):
    ob.parent = oven
# materiali forno
def brick_mat(name, dark):
    m, nt, b, o = new_mat(name)
    tc = N(nt, 'ShaderNodeTexCoord', (-900, 0)); mp = N(nt, 'ShaderNodeMapping', (-700, 0)); mp.inputs['Scale'].default_value = (2.4, 2.4, 2.4)
    ti = N(nt, 'ShaderNodeTexImage', (-500, 0)); ti.image = img('D6-mattoni.png'); ti.projection = 'BOX'; ti.projection_blend = 0.3
    L(nt, tc.outputs['Object'], mp.inputs[0]); L(nt, mp.outputs[0], ti.inputs[0])
    mu = N(nt, 'ShaderNodeMix', (0, 0)); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs['Factor'].default_value = 1
    mu.inputs['B'].default_value = (dark, dark * 0.9, dark * 0.85, 1); L(nt, ti.outputs[0], mu.inputs['A']); L(nt, mu.outputs['Result'], b.inputs['Base Color'])
    bw = N(nt, 'ShaderNodeRGBToBW', (0, -300)); L(nt, ti.outputs[0], bw.inputs[0])
    bp = N(nt, 'ShaderNodeBump', (300, -300)); bp.inputs['Strength'].default_value = 0.25; L(nt, bw.outputs[0], bp.inputs['Height']); L(nt, bp.outputs[0], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.85
    return m
mb_out = brick_mat('Mattoni', 0.55); mb_in = brick_mat('MattoniDentro', 0.22)
dome.data.materials.append(mb_out); dome.data.materials.append(mb_in)
face_o.data.materials.append(mb_out)
m, nt, b, o = new_mat('Ottone'); b.inputs['Base Color'].default_value = (0.85, 0.62, 0.28, 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = 0.25
cu.materials.append(m)
# pavimento del forno: pietra refrattaria
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.6, depth=0.01, location=(0, 0, 0.0))
fl0 = bpy.context.object; fl0.name = 'Platea'; fl0.parent = oven; fl0.location = (0, 0, -0.0045)
m, nt, b, o = new_mat('Platea')
ptc = N(nt, 'ShaderNodeTexCoord', (-900, 0)); pmp = N(nt, 'ShaderNodeMapping', (-700, 0)); pmp.inputs['Scale'].default_value = (3.2, 3.2, 3.2)
pti = N(nt, 'ShaderNodeTexImage', (-500, 0)); pti.image = img('D6-mattoni.png'); pti.interpolation = 'Cubic'
L(nt, ptc.outputs['Object'], pmp.inputs[0]); L(nt, pmp.outputs[0], pti.inputs[0])
pmu = N(nt, 'ShaderNodeMix', (0, 0)); pmu.data_type = 'RGBA'; pmu.blend_type = 'MULTIPLY'; pmu.inputs['Factor'].default_value = 1
pmu.inputs['B'].default_value = (0.2, 0.17, 0.15, 1); L(nt, pti.outputs[0], pmu.inputs['A']); L(nt, pmu.outputs['Result'], b.inputs['Base Color'])
ash = N(nt, 'ShaderNodeTexNoise', (-500, -300)); ash.inputs['Scale'].default_value = 6
ashm = N(nt, 'ShaderNodeMix', (200, 0)); ashm.data_type = 'RGBA'; ashm.inputs['B'].default_value = (0.25, 0.23, 0.21, 1)
asr = N(nt, 'ShaderNodeMapRange', (0, -300)); asr.inputs['From Min'].default_value = 0.55; asr.inputs['From Max'].default_value = 0.75; asr.inputs['To Max'].default_value = 0.5
L(nt, ash.outputs['Fac'], asr.inputs['Value']); L(nt, asr.outputs['Result'], ashm.inputs['Factor']); L(nt, pmu.outputs['Result'], ashm.inputs['A']); L(nt, ashm.outputs['Result'], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = 0.92
fl0.data.materials.append(m)

# fuoco: legna, braci, fiamme
fire = bpy.data.objects.new('Fuoco', None); sc.collection.objects.link(fire); fire.parent = oven; fire.location = (-0.3, 0.12, 0)
m, nt, b, o = new_mat('Brace'); b.inputs['Base Color'].default_value = (0.035, 0.022, 0.014, 1); b.inputs['Roughness'].default_value = 0.95
bk = N(nt, 'ShaderNodeTexNoise', (-600, 200)); bk.inputs['Scale'].default_value = 35; bk.inputs['Detail'].default_value = 8
bkm = N(nt, 'ShaderNodeMapping', (-800, 200)); bkm.inputs['Scale'].default_value = (1, 1, 6)
bkc = N(nt, 'ShaderNodeTexCoord', (-1000, 200)); L(nt, bkc.outputs['Object'], bkm.inputs[0]); L(nt, bkm.outputs[0], bk.inputs['Vector'])
bkr = N(nt, 'ShaderNodeValToRGB', (-350, 200)); bkr.color_ramp.elements[0].color = (0.003, 0.002, 0.0015, 1); bkr.color_ramp.elements[1].color = (0.022, 0.013, 0.008, 1)
L(nt, bk.outputs['Fac'], bkr.inputs[0]); L(nt, bkr.outputs[0], b.inputs['Base Color'])
bkb = N(nt, 'ShaderNodeBump', (300, 200)); bkb.inputs['Strength'].default_value = 0.6; L(nt, bk.outputs['Fac'], bkb.inputs['Height']); L(nt, bkb.outputs[0], b.inputs['Normal'])
vn = N(nt, 'ShaderNodeTexVoronoi', (-600, -300)); vn.inputs['Scale'].default_value = 60
cr = N(nt, 'ShaderNodeValToRGB', (-300, -300)); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (1, 0.25, 0.02, 1)
cr.color_ramp.elements[1].position = 0.16; cr.color_ramp.elements[1].color = (0, 0, 0, 1)
L(nt, vn.outputs['Distance'], cr.inputs[0]); L(nt, cr.outputs[0], b.inputs['Emission Color'])
fv = drv_value(nt, 'fire', (-300, -600)); em = N(nt, 'ShaderNodeMath', (0, -600), operation='MULTIPLY'); em.inputs[1].default_value = 5
L(nt, fv.outputs[0], em.inputs[0]); L(nt, em.outputs[0], b.inputs['Emission Strength'])
for k in range(5):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.03 + random.random() * 0.01, depth=0.26, location=(random.uniform(-0.06, 0.06), random.uniform(-0.08, 0.08), 0.03 + (k > 2) * 0.05),
                                        rotation=(math.radians(90), 0, math.radians(random.uniform(30, 150))))
    lg = bpy.context.object; lg.parent = fire; lg.data.materials.append(bpy.data.materials['Brace'])
    lg.matrix_parent_inverse.identity(); lg.location += Vector((0, 0, 0))
m, nt, b, o = new_mat('Fiamma')
nt.nodes.remove(b)
tc = N(nt, 'ShaderNodeTexCoord', (-1000, 0))
noi = N(nt, 'ShaderNodeTexNoise', (-700, 200)); noi.noise_dimensions = '4D'; noi.inputs['Scale'].default_value = 4; noi.inputs['Detail'].default_value = 6
mpf = N(nt, 'ShaderNodeMapping', (-850, 200)); mpf.inputs['Scale'].default_value = (1, 0.55, 1)
L(nt, tc.outputs['Generated'], mpf.inputs[0]); L(nt, mpf.outputs[0], noi.inputs['Vector'])
wv = noi.inputs['W']; fc = wv.driver_add('default_value').driver; fc.expression = 'frame/5'
sep = N(nt, 'ShaderNodeSeparateXYZ', (-700, -200)); L(nt, tc.outputs['Generated'], sep.inputs[0])
grad = N(nt, 'ShaderNodeMath', (-500, -200), operation='SUBTRACT'); grad.inputs[0].default_value = 1.0; L(nt, sep.outputs['Y'], grad.inputs[1])
sx = N(nt, 'ShaderNodeMath', (-700, -400), operation='SUBTRACT'); sx.inputs[1].default_value = 0.5; L(nt, sep.outputs['X'], sx.inputs[0])
ax = N(nt, 'ShaderNodeMath', (-550, -400), operation='ABSOLUTE'); L(nt, sx.outputs[0], ax.inputs[0])
hx = N(nt, 'ShaderNodeMath', (-400, -400), operation='MULTIPLY_ADD'); hx.inputs[1].default_value = -2.0; hx.inputs[2].default_value = 1.0; L(nt, ax.outputs[0], hx.inputs[0])
hg = N(nt, 'ShaderNodeMath', (-300, -300), operation='MULTIPLY'); L(nt, grad.outputs[0], hg.inputs[0]); L(nt, hx.outputs[0], hg.inputs[1])
mx = N(nt, 'ShaderNodeMath', (-500, 100), operation='MULTIPLY'); L(nt, noi.outputs['Fac'], mx.inputs[0]); L(nt, hg.outputs[0], mx.inputs[1])
mx2 = N(nt, 'ShaderNodeMath', (-300, 100), operation='MULTIPLY'); mx2.inputs[1].default_value = 2.6; L(nt, mx.outputs[0], mx2.inputs[0])
ramp = N(nt, 'ShaderNodeValToRGB', (-100, 100)); el = ramp.color_ramp.elements
el[0].position = 0.42; el[0].color = (0, 0, 0, 1); el[1].position = 0.95; el[1].color = (1, 0.85, 0.5, 1)
e1 = el.new(0.6); e1.color = (0.9, 0.18, 0.01, 1)
L(nt, mx2.outputs[0], ramp.inputs[0])
emis = N(nt, 'ShaderNodeEmission', (200, 200)); L(nt, ramp.outputs[0], emis.inputs['Color'])
fv = drv_value(nt, 'fire', (0, -100)); st = N(nt, 'ShaderNodeMath', (200, -100), operation='MULTIPLY'); st.inputs[1].default_value = 3.2
L(nt, fv.outputs[0], st.inputs[0]); L(nt, st.outputs[0], emis.inputs['Strength'])
tr = N(nt, 'ShaderNodeBsdfTransparent', (200, 400))
al = N(nt, 'ShaderNodeMath', (200, 0), operation='GREATER_THAN'); al.inputs[1].default_value = 0.47; L(nt, mx2.outputs[0], al.inputs[0])
mixs = N(nt, 'ShaderNodeMixShader', (500, 200)); L(nt, al.outputs[0], mixs.inputs[0]); L(nt, tr.outputs[0], mixs.inputs[1]); L(nt, emis.outputs[0], mixs.inputs[2])
L(nt, mixs.outputs[0], o.inputs[0])
for k in range(11):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(random.uniform(-0.12, 0.12), random.uniform(-0.08, 0.1), 0.12 + random.uniform(0, 0.04)))
    fl = bpy.context.object; fl.scale = (0.14 + random.uniform(0, 0.08), 0.24 + random.uniform(0, 0.1), 1); fl.rotation_euler = (math.radians(90), 0, math.radians(random.uniform(-40, 40)))
    fl.parent = fire; fl.data.materials.append(bpy.data.materials['Fiamma'])
# luci del forno
lights = []
for k, (pos, pw) in enumerate([((-0.18, -0.12, 0.32), 1), ((0.0, -0.05, 0.36), 0.6), ((0.2, 0.05, 0.3), 0.35)]):
    ld = bpy.data.lights.new('Fuoco%d' % k, 'POINT'); ld.color = (1, 0.45, 0.12); ld.shadow_soft_size = 0.08
    lo = bpy.data.objects.new('Fuoco%d' % k, ld); sc.collection.objects.link(lo); lo.parent = oven; lo.location = pos
    lights.append((ld, pw))

# ---------- luci di scena ----------
def area(name, loc, rot, power, color, size):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = power; ld.color = color; ld.size = size
    lo = bpy.data.objects.new(name, ld); sc.collection.objects.link(lo); lo.location = loc; lo.rotation_euler = rot; return ld
key = area('Key', (-0.9, -0.5, 0.9), (math.radians(50), math.radians(-42), 0), 42, (1, 0.84, 0.66), 0.6)
rimL = area('Rim', (0.8, 0.9, 0.6), (math.radians(-60), math.radians(40), 0), 22, (0.75, 0.82, 1), 0.8)
fill = area('Fill', (0.6, -1.0, 0.5), (math.radians(65), math.radians(25), 0), 6, (1, 0.9, 0.8), 1.5)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.006, 0.004, 0.003, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1

# ---------- camera ----------
cam_d = bpy.data.cameras.new('Cam'); cam = bpy.data.objects.new('Cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.lens = 40; cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 4.5
tgt = bpy.data.objects.new('Mira', None); sc.collection.objects.link(tgt)
tt = cam.constraints.new('TRACK_TO'); tt.target = tgt; tt.track_axis = 'TRACK_NEGATIVE_Z'; tt.up_axis = 'UP_Y'
cam_d.dof.focus_object = tgt

# ---------- animazione ----------
def kf(ob, path, frame, val, interp='BEZIER'):
    if isinstance(val, (tuple, list)):
        setattr(ob, path, val)
    else:
        ob[path] = val if not hasattr(ob, path) else None
    ob.keyframe_insert(path if hasattr(ob, path) else '["%s"]' % path, frame=frame)
def kp(path, frame, val):
    sc[path] = val; sc.keyframe_insert('["%s"]' % path, frame=frame)
def kl(ob, frame, loc):
    ob.location = loc; ob.keyframe_insert('location', frame=frame)

# camera e mira
CAM = [(1, (0.04, -0.40, 0.40), (0, 0.01, 0)),
       (55, (0.12, -0.36, 0.36), (0, 0.01, 0.0)),
       (80, (0.10, -0.55, 0.45), (0, 0.05, 0.02)),
       (100, (0.0, -0.95, 0.46), (0, 0.55, 0.08)),
       (126, (0.0, -0.05, 0.30), (0, 0.92, 0.05)),
       (160, (0.0, 0.08, 0.26), (0, 0.95, 0.04)),
       (185, (0.0, -0.80, 0.48), (0, 0.15, 0.03)),
       (205, (0.0, -0.30, 0.62), (0, 0.0, 0.0)),
       (220, (0.0, -0.06, 0.66), (0, 0.0, 0.0))]
for f_, c, t in CAM:
    kl(cam, f_, c); kl(tgt, f_, t)
# pala: entra ed esce dal forno
kl(rig, 1, (0, 0, 0)); kl(rig, 104, (0, 0, 0)); kl(rig, 126, (0, YO - 0.05, 0)); kl(rig, 160, (0, YO - 0.05, 0)); kl(rig, 184, (0, 0, 0))
rig.rotation_euler = (0, 0, math.radians(-140)); rig.keyframe_insert('rotation_euler', frame=1)
rig.rotation_euler = (0, 0, math.radians(-128)); rig.keyframe_insert('rotation_euler', frame=60)
rig.rotation_euler = (0, 0, math.radians(-140)); rig.keyframe_insert('rotation_euler', frame=100)
rig.keyframe_insert('rotation_euler', frame=184)
rig.rotation_euler = (0, 0, math.radians(-152)); rig.keyframe_insert('rotation_euler', frame=220)
# forno che sale dal buio
kl(oven, 1, (0, YO, -0.9)); kl(oven, 80, (0, YO, -0.9)); kl(oven, 104, (0, YO, -0.0121))
# pomodoro e cottura
kp('spread', 1, 0); kp('spread', 12, 0); kp('spread', 34, 1)
kp('cook', 1, 0); kp('cook', 130, 0); kp('cook', 158, 1)
kp('fire', 1, 0); kp('fire', 84, 0); kp('fire', 104, 1); kp('fire', 178, 1); kp('fire', 200, 0.15)
# pizza che si gonfia in forno
pizza.keyframe_insert('scale', frame=130); pizza.scale = (1.015, 1.015, 1.22); pizza.keyframe_insert('scale', frame=158)
# ingredienti: cadono uno dopo l'altro e si posano
order = sorted(range(len(tops)), key=lambda i: (tops[i][1]['k'] != 'mozz', random.random()))
for n_, i in enumerate(order):
    ob, p = tops[i]
    end = ob.location.copy(); f0 = 36 + n_ * 2.2; f1 = f0 + 12
    start = end + Vector((random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05), 0.32 + random.uniform(0, 0.1)))
    ob.location = start; ob.rotation_euler = (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-2, 2))
    ob.keyframe_insert('location', frame=1); ob.keyframe_insert('rotation_euler', frame=1)
    ob.keyframe_insert('location', frame=int(f0)); ob.keyframe_insert('rotation_euler', frame=int(f0))
    ob.location = end + Vector((0, 0, 0.004)); ob.rotation_euler = (0, 0, 0)
    ob.keyframe_insert('location', frame=int(f1)); ob.keyframe_insert('rotation_euler', frame=int(f1))
    ob.location = end; ob.keyframe_insert('location', frame=int(f1) + 3)
    ob.hide_render = True; ob.keyframe_insert('hide_render', frame=1)
    ob.hide_render = False; ob.keyframe_insert('hide_render', frame=int(f0))
# luci del fuoco che tremolano
for ld, pw in lights:
    for f_ in range(1, 221, 3):
        fv_ = 0 if f_ < 84 else min(1, (f_ - 84) / 20) * (1 if f_ < 178 else max(0.15, 1 - (f_ - 178) / 22))
        ld.energy = pw * 45 * fv_ * (0.8 + 0.4 * random.random()); ld.keyframe_insert('energy', frame=f_)
# luce principale che si abbassa quando si entra nel forno
key.keyframe_insert('energy', frame=82); key.energy = 10; key.keyframe_insert('energy', frame=104); key.keyframe_insert('energy', frame=168); key.energy = 42; key.keyframe_insert('energy', frame=192)
# messa a fuoco finale: il forno si sfoca
cam_d.dof.aperture_fstop = 4.5; cam_d.dof.keyframe_insert('aperture_fstop', frame=184); cam_d.dof.aperture_fstop = 1.0; cam_d.dof.keyframe_insert('aperture_fstop', frame=205)

# ---------- render ----------
r = sc.render
for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        r.engine = eng; break
    except Exception:
        pass
try:
    sc.eevee.taa_render_samples = 64
    sc.eevee.use_raytracing = True
except Exception: pass
r.resolution_x, r.resolution_y = 1600, 1000
r.resolution_percentage = int(argv[2]) if len(argv) > 2 else 100
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
sc.view_settings.view_transform = 'Standard'
try: sc.view_settings.look = 'Medium High Contrast'
except Exception: pass
sc.view_settings.exposure = -0.15
# bagliore sul fuoco (compositor, Blender 5)
try:
    tree = bpy.data.node_groups.new('Comp', 'CompositorNodeTree')
    tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    sc.compositing_node_group = tree
    rl = tree.nodes.new('CompositorNodeRLayers'); go = tree.nodes.new('NodeGroupOutput')
    gl = tree.nodes.new('CompositorNodeGlare')
    for k, v in (('glare_type', 'FOG_GLOW'), ('quality', 'HIGH')):
        try: setattr(gl, k, v)
        except Exception: pass
    for inp in gl.inputs:
        if inp.name == 'Type':
            try: inp.default_value = 'Fog Glow'
            except Exception: pass
        if inp.name in ('Threshold',): inp.default_value = 1.2
        if inp.name in ('Strength',): inp.default_value = 0.6
    tree.links.new(rl.outputs[0], gl.inputs[0]); tree.links.new(gl.outputs[0], go.inputs[0])
    print('glare ok', [i.name for i in gl.inputs])
except Exception as e:
    print('compositor', e)
r.filepath = HOME + '/frames/f_'
bpy.ops.wm.save_as_mainfile(filepath=HOME + '/lampara-pizza.blend')
if len(argv) >= 2:
    fr = [int(x) for x in argv[0].split(',')] if ',' in argv[0] else range(int(argv[0]), int(argv[1]) + 1)
    for f_ in fr:
        sc.frame_set(f_); r.filepath = HOME + '/frames/f_%04d' % f_
        bpy.ops.render.render(write_still=True)
print('DONE')

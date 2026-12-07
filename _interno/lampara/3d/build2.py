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
sc.frame_start, sc.frame_end = 1, 150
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
_o = outline; _n = len(_o)
outline = [(sum(_o[(i + k) % _n][0] for k in range(-4, 5)) / 9, sum(_o[(i + k) % _n][1] for k in range(-4, 5)) / 9) for i in range(_n)]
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
RING = [i / 60 for i in range(61)]   # raggi normalizzati
SEG = 240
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
sb_ = pizza.modifiers.new('sub', 'SUBSURF'); sb_.levels = 2; sb_.render_levels = 2

m, nt, b, o = new_mat('Pizza')
uv = N(nt, 'ShaderNodeUVMap', (-1500, 0)); uv.uv_map = 'UV'
ibase = N(nt, 'ShaderNodeTexImage', (-1100, 300)); ibase.image = img('A-base.png'); ibase.extension = 'EXTEND'; ibase.interpolation = 'Cubic'
icook = N(nt, 'ShaderNodeTexImage', (-1100, -100)); icook.image = img('B-cotta.png'); icook.extension = 'EXTEND'; icook.interpolation = 'Cubic'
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
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=64, y_subdivisions=64, size=1, location=(0, 0, 0))
    ob = bpy.context.object; ob.name = p['n']; ob.scale = (w * (1.12 if p['k'] == 'mozz' else 1), hh * (1.12 if p['k'] == 'mozz' else 1), 1)
    bpy.ops.object.transform_apply(scale=True)
    mat, nt, b, o = new_mat('M_' + p['n'])
    ti = N(nt, 'ShaderNodeTexImage', (-500, 0)); ti.image = img('cut_%s.png' % p['n']); ti.extension = 'CLIP'; ti.interpolation = 'Cubic'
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


# ---------- solo pizza: il tavolo diventa "shadow catcher" (fondo trasparente con ombra) ----------
table.is_shadow_catcher = True

def area(name, loc, rot, power, color, size):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = power; ld.color = color; ld.size = size
    lo = bpy.data.objects.new(name, ld); sc.collection.objects.link(lo); lo.location = loc; lo.rotation_euler = rot; return ld
key = area('Key', (-0.7, -0.55, 0.9), (math.radians(45), math.radians(-35), math.radians(-20)), 70, (1, 0.9, 0.78), 0.9)
rimL = area('Rim', (0.6, 0.8, 0.55), (math.radians(-55), math.radians(35), 0), 45, (1, 0.85, 0.7), 0.7)
fill = area('Fill', (0.7, -0.8, 0.45), (math.radians(60), math.radians(30), 0), 14, (0.9, 0.93, 1), 1.4)
# luce del forno (arancio, da dietro) durante la cottura
ovn = area('Forno', (0.0, 0.7, 0.25), (math.radians(-75), 0, 0), 0, (1, 0.45, 0.15), 0.6)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.02, 0.016, 0.012, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1

cam_d = bpy.data.cameras.new('Cam'); cam = bpy.data.objects.new('Cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.lens = 55; cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 5.6
tgt = bpy.data.objects.new('Mira', None); sc.collection.objects.link(tgt); tgt.location = (0, -0.03, 0.01)
tt = cam.constraints.new('TRACK_TO'); tt.target = tgt; tt.track_axis = 'TRACK_NEGATIVE_Z'; tt.up_axis = 'UP_Y'
cam_d.dof.focus_object = tgt
cam.location = (0, -0.6, 0.55)

def kp(path, frame, val):
    sc[path] = val; sc.keyframe_insert('["%s"]' % path, frame=frame)
# la pala gira lentamente per tutta la sequenza
rig.rotation_euler = (0, 0, math.radians(-150)); rig.keyframe_insert('rotation_euler', frame=1)
rig.rotation_euler = (0, 0, math.radians(-110)); rig.keyframe_insert('rotation_euler', frame=150)
for fc in rig.animation_data.action.fcurves if rig.animation_data and hasattr(rig.animation_data.action,'fcurves') else []:
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
kp('spread', 1, 0); kp('spread', 4, 0); kp('spread', 26, 1)
kp('cook', 1, 0); kp('cook', 72, 0); kp('cook', 108, 1)
pizza.keyframe_insert('scale', frame=72); pizza.scale = (1.012, 1.012, 1.2); pizza.keyframe_insert('scale', frame=108)
ovn.keyframe_insert('energy', frame=66); ovn.energy = 120; ovn.keyframe_insert('energy', frame=78); ovn.keyframe_insert('energy', frame=104); ovn.energy = 0; ovn.keyframe_insert('energy', frame=118)
key.keyframe_insert('energy', frame=66); key.energy = 30; key.keyframe_insert('energy', frame=78); key.keyframe_insert('energy', frame=104); key.energy = 70; key.keyframe_insert('energy', frame=118)
order = sorted(range(len(tops)), key=lambda i: (tops[i][1]['k'] != 'mozz', random.random()))
for n_, i in enumerate(order):
    ob, p = tops[i]
    end = ob.location.copy(); f0 = 26 + n_ * 2.0; f1 = f0 + 11
    start = end + Vector((random.uniform(-0.04, 0.04), random.uniform(-0.04, 0.04), 0.28 + random.uniform(0, 0.08)))
    ob.location = start; ob.rotation_euler = (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-2, 2))
    ob.keyframe_insert('location', frame=1); ob.keyframe_insert('rotation_euler', frame=1)
    ob.keyframe_insert('location', frame=int(f0)); ob.keyframe_insert('rotation_euler', frame=int(f0))
    ob.location = end + Vector((0, 0, 0.003)); ob.rotation_euler = (0, 0, 0)
    ob.keyframe_insert('location', frame=int(f1)); ob.keyframe_insert('rotation_euler', frame=int(f1))
    ob.location = end; ob.keyframe_insert('location', frame=int(f1) + 3)
    ob.hide_render = True; ob.keyframe_insert('hide_render', frame=1)
    ob.hide_render = False; ob.keyframe_insert('hide_render', frame=int(f0))

r = sc.render
r.engine = 'CYCLES'
cy = sc.cycles
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'; prefs.get_devices()
    for d in prefs.devices: d.use = True
    cy.device = 'GPU'
except Exception as e: print('gpu', e)
cy.samples = int(argv[3]) if len(argv) > 3 else 160
cy.use_denoising = True
try: cy.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.01
cy.max_bounces = 6
r.film_transparent = True
r.resolution_x, r.resolution_y = 1800, 1350
r.resolution_percentage = int(argv[2]) if len(argv) > 2 else 100
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 40
sc.view_settings.view_transform = 'Standard'
try: sc.view_settings.look = 'Medium High Contrast'
except Exception: pass
sc.view_settings.exposure = -0.35
bpy.ops.wm.save_as_mainfile(filepath=HOME + '/lampara-pizza-hd.blend')
os.makedirs(HOME + '/hd', exist_ok=True)
if len(argv) >= 2:
    fr = [int(x) for x in argv[0].split(',')] if ',' in argv[0] else range(int(argv[0]), int(argv[1]) + 1)
    for f_ in fr:
        sc.frame_set(f_); r.filepath = HOME + '/hd/h_%04d' % f_
        bpy.ops.render.render(write_still=True)
print('DONE')

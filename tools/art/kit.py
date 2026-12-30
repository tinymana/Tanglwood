"""TANGLWOOD art kit: procedural hard-surface modelling + Cycles rendering + painterly finish.
Everything the game draws is built from the helpers in this file (python -m pip install bpy)."""
import bpy, bmesh, math, random, os, sys, json
import numpy as np, cv2
from mathutils import Matrix, Vector, Euler

OUT = os.environ.get('TW_OUT', '/home/claude/tanglwood/public/art')
RAW = '/home/claude/render'
SAMPLES = int(os.environ.get('TW_SAMPLES', '20'))

# ---------------------------------------------------------------- scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 4
    s.cycles.use_adaptive_sampling = True
    s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    s.view_settings.view_transform = 'Standard'
    s.render.threads_mode = 'AUTO'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (0.42, 0.44, 0.52, 1); bg.inputs[1].default_value = 0.75
    STACK[:] = [Matrix.Identity(4)]

def world(col, strength):
    bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength

def sun(rot=(50, 0, -50), energy=3.4, col=(1, .86, .68), angle=6):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = col; l.angle = math.radians(angle)
    o = bpy.data.objects.new('sun', l); o.rotation_euler = [math.radians(a) for a in rot]
    bpy.context.collection.objects.link(o); return o

def point(loc, energy, col=(1, .7, .35), r=.2):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = energy; l.color = col; l.shadow_soft_size = r
    o = bpy.data.objects.new('p', l); o.location = loc; bpy.context.collection.objects.link(o); return o

def area(loc, target, energy, col, size=3):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = energy; l.color = col; l.size = size
    o = bpy.data.objects.new('a', l); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o); return o

def ortho_cam(elev, width, center=(0, 0, 0), azim=0):
    """Camera looking along +Y tilted down by elev degrees. azim spins it around Z."""
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = width; c.clip_end = 2000
    o = bpy.data.objects.new('c', c)
    e = math.radians(elev); d = 400
    a = math.radians(azim)
    off = Vector((math.sin(a) * -math.cos(e) * -1 * 0 - math.sin(a) * -math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * d
    o.location = Vector(center) + off
    o.rotation_euler = (Vector(center) - o.location).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o); bpy.context.scene.camera = o
    return o

def persp_cam(loc, target, fov=40):
    c = bpy.data.cameras.new('c'); c.angle = math.radians(fov); c.clip_end = 5000
    o = bpy.data.objects.new('c', c); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; return o

# ---------------------------------------------------------------- materials
MATS = {}
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)

def mat(name, base, rust=.35, metal=.6, rough=.55, scale=3.0, emit=None, estr=0, dark=.45, bump=.25, rustc='#6b3216'):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    base = hexc(base) if isinstance(base, str) else base
    if emit:
        ec = hexc(emit)
        b.inputs['Base Color'].default_value = (*[x * .3 for x in ec], 1)
        b.inputs['Emission Color'].default_value = (*ec, 1); b.inputs['Emission Strength'].default_value = estr
        MATS[name] = m; return m
    tc = N.new('ShaderNodeNewGeometry')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = scale; n1.inputs['Detail'].default_value = 8; n1.inputs['Roughness'].default_value = .7
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = scale * .45; n2.inputs['Detail'].default_value = 5
    L.new(tc.outputs['Position'], n1.inputs['Vector']); L.new(tc.outputs['Position'], n2.inputs['Vector'])
    r1 = N.new('ShaderNodeValToRGB'); r1.color_ramp.elements[0].position = .3; r1.color_ramp.elements[1].position = .7
    r1.color_ramp.elements[0].color = (*[c * dark for c in base], 1); r1.color_ramp.elements[1].color = (*[min(1, c * 1.15) for c in base], 1)
    L.new(n2.outputs[0], r1.inputs[0])
    r2 = N.new('ShaderNodeValToRGB'); p = .72 - rust * .4
    r2.color_ramp.elements[0].position = p; r2.color_ramp.elements[1].position = p + .06
    L.new(n1.outputs[0], r2.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    L.new(r2.outputs[0], mx.inputs[0]); L.new(r1.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*hexc(rustc), 1)
    L.new(mx.outputs[2], b.inputs['Base Color'])
    mr = N.new('ShaderNodeMath'); mr.operation = 'MULTIPLY_ADD'; mr.inputs[1].default_value = .35; mr.inputs[2].default_value = rough
    L.new(r2.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], b.inputs['Roughness'])
    b.inputs['Metallic'].default_value = metal
    if bump:
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05
        L.new(n1.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    MATS[name] = m; return m

def pal(name):
    P = {
        'bone': dict(base='#d9c49a', rust=.42, metal=.25, rough=.5), 'cream': dict(base='#e6d6ae', rust=.28, metal=.1, rough=.45),
        'steel': dict(base='#7d8590', rust=.25, metal=.8, rough=.38), 'dark': dict(base='#33383f', rust=.22, metal=.75, rough=.42),
        'black': dict(base='#14171b', rust=.08, metal=.6, rough=.35), 'joint': dict(base='#23262b', rust=.12, metal=.85, rough=.4),
        'olive': dict(base='#5b6138', rust=.3, metal=.25, rough=.6), 'yellow': dict(base='#d79a1e', rust=.36, metal=.25, rough=.5),
        'orange': dict(base='#c8541b', rust=.3, metal=.25, rough=.5), 'red': dict(base='#9c2a1f', rust=.3, metal=.3, rough=.45),
        'blue': dict(base='#3d6a86', rust=.42, metal=.35, rough=.45), 'teal': dict(base='#3f8078', rust=.34, metal=.3, rough=.45),
        'white': dict(base='#dcdcd2', rust=.18, metal=.1, rough=.4), 'gold': dict(base='#f0b429', rust=.03, metal=1, rough=.2),
        'copper': dict(base='#b8683a', rust=.2, metal=.9, rough=.3, rustc='#3f7a66'), 'brown': dict(base='#5d3b22', rust=.2, metal=.05, rough=.7),
        'wood': dict(base='#7a4a26', rust=.25, metal=0, rough=.6, rustc='#3d2412', scale=5), 'panel': dict(base='#6e2f17', rust=.3, metal=0, rough=.4, rustc='#8f4a22', scale=6),
        'rubber': dict(base='#17171a', rust=.0, metal=0, rough=.85), 'concrete': dict(base='#8d8a82', rust=.3, metal=0, rough=.9, rustc='#5d5a53'),
        'glass': dict(base='#1b2a36', rust=0, metal=.3, rough=.08, bump=0), 'chrome': dict(base='#cfd3d6', rust=.15, metal=1, rough=.18),
        'canvas': dict(base='#4b5136', rust=.1, metal=0, rough=.95, scale=8), 'sand': dict(base='#a98f63', rust=.15, metal=0, rough=1, rustc='#7d6744', scale=9),
        'skin': dict(base='#c98d63', rust=0, metal=0, rough=.6, bump=0), 'denim': dict(base='#2f435f', rust=0, metal=0, rough=.9), 'hair': dict(base='#3a2214', rust=0, metal=0, rough=.8),
        'brick': dict(base='#7d4a38', rust=.3, metal=0, rough=.95, rustc='#4a2a20'), 'shingle': dict(base='#34383f', rust=.3, metal=0, rough=.85, rustc='#20232a', scale=9),
        'siding': dict(base='#8d9190', rust=.12, metal=0, rough=.7, rustc='#6b6d69'), 'leafA': dict(base='#a8431a', rust=.5, metal=0, rough=.9, rustc='#d27a22', scale=6),
        'leafB': dict(base='#54652c', rust=.45, metal=0, rough=.9, rustc='#33441f', scale=6), 'pine': dict(base='#23402f', rust=.45, metal=0, rough=.95, rustc='#152a22', scale=6),
        'bark': dict(base='#4a3222', rust=.3, metal=0, rough=1, rustc='#2b1c12', scale=8), 'grass': dict(base='#4c5a2b', rust=.5, metal=0, rough=1, rustc='#6a5e2b', scale=4),
        'rock': dict(base='#7a6a58', rust=.45, metal=0, rough=1, rustc='#4d4137', scale=2), 'redrock': dict(base='#a2512d', rust=.45, metal=0, rough=1, rustc='#6e2f1b', scale=2),
        'snow': dict(base='#d8e2ec', rust=.1, metal=0, rough=.9, rustc='#a9bace'), 'plaid': dict(base='#7a2f22', rust=.5, metal=0, rough=1, rustc='#2f3a2f', scale=14),
        'purple': dict(base='#5a3d73', rust=.2, metal=.5, rough=.35), 'green': dict(base='#4c7a3a', rust=.3, metal=.3, rough=.5),
    }
    if name in P: return mat(name, **P[name])
    E = {'eRed': ('#ff0f08', 4.5), 'eCyan': ('#12c8ff', 2.6), 'eAmber': ('#ff8412', 3), 'eGreen': ('#22ff3a', 2), 'eWhite': ('#fff1cf', 9), 'eViolet': ('#8a2cff', 5), 'eCore': ('#ff1c0a', 3), 'eWindow': ('#ff9a2e', 1.25), 'eScreen': ('#1c7f96', 1.3), 'eDimRed': ('#b01208', 2)}
    if name in E: return mat(name, (0, 0, 0), emit=E[name][0], estr=E[name][1])
    if name.startswith('#'): return mat(name, name, rust=.05, metal=0, rough=.85, bump=.1)
    raise KeyError(name)

# ---------------------------------------------------------------- transforms & primitives
GREEB = {'bone', 'cream', 'steel', 'dark', 'olive', 'yellow', 'orange', 'red', 'blue', 'teal', 'white', 'green', 'gold'}
STACK = [Matrix.Identity(4)]
class at:
    """with at(x,y,z, rz=, rx=, ry=, s=): nested local transform (degrees)."""
    def __init__(s, x=0, y=0, z=0, rx=0, ry=0, rz=0, s_=1, sc=None):
        sm = Matrix.Diagonal((*(sc or (s_, s_, s_)), 1))
        s.m = Matrix.Translation((x, y, z)) @ Euler([math.radians(a) for a in (rx, ry, rz)]).to_matrix().to_4x4() @ sm
    def __enter__(s): STACK.append(STACK[-1] @ s.m)
    def __exit__(s, *a): STACK.pop()

def _obj(bm, m, smooth, M):
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free()
    if smooth:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.materials.append(pal(m) if isinstance(m, str) else m)
    o = bpy.data.objects.new('o', me); o.matrix_world = STACK[-1] @ M
    bpy.context.collection.objects.link(o); return o

def box(x, y, z, sx, sy, sz, m='steel', b=.12, rx=0, ry=0, rz=0, taper=None, greeble=True):
    """Box centred at x,y,z; b = bevel as a fraction of the smallest side. taper=(tx,ty) scales the top."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        if taper and v.co.z > 0: v.co.x *= taper[0]; v.co.y *= taper[1]
        v.co.x *= sx; v.co.y *= sy; v.co.z *= sz
    if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(sx, sy, sz) * b, segments=2, affect='EDGES', profile=.6)
    T = Matrix.Translation((x, y, z)) @ Euler([math.radians(a) for a in (rx, ry, rz)]).to_matrix().to_4x4()
    if greeble and isinstance(m, str) and m in GREEB and min(sx, sy, sz) > .22 and not taper:
        rg = random.Random(int(sx * 991 + sy * 577 + sz * 313)); STACK.append(STACK[-1] @ T)
        for ax in range(3):
            d = [sx, sy, sz]; u, v = [i for i in range(3) if i != ax]; n = 2 if d[u] > .5 else 1
            for sgn in (1, -1):
                for i in range(n):
                    c = [0, 0, 0]; e = [0, 0, 0]; c[ax] = sgn * d[ax] / 2; e[ax] = .02; kind = rg.random()
                    if kind < .45: c[u] = (rg.random() - .5) * d[u] * .6; e[u] = .018; e[v] = d[v] * .86
                    elif kind < .8: c[u] = (rg.random() - .5) * d[u] * .4; c[v] = (rg.random() - .5) * d[v] * .4; e[u] = d[u] * .28; e[v] = d[v] * .26; e[ax] = .05
                    else: c[v] = (rg.random() - .5) * d[v] * .5; e[v] = .018; e[u] = d[u] * .86
                    box(*c, *e, 'joint' if kind < .45 or kind > .8 else m, .15, greeble=False)
                for su in (1, -1):
                    for sv in (1, -1):
                        c = [0, 0, 0]; c[ax] = sgn * d[ax] / 2; c[u] = su * d[u] * .41; c[v] = sv * d[v] * .41; ball(*c, .022, 'chrome', seg=6)
        STACK.pop()
    return _obj(bm, m, False, T)

def cyl(p, q, r, m='steel', r2=None, seg=14, smooth=True):
    p, q = Vector(p), Vector(q); d = q - p; L = max(d.length, 1e-4)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=L)
    o = _obj(bm, m, False, Matrix.Translation((p + q) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
    if smooth:
        for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o

def ball(x, y, z, r, m='steel', sc=(1, 1, 1), seg=16, rz=0, ry=0):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg // 2 + 2), radius=r)
    return _obj(bm, m, True, Matrix.Translation((x, y, z)) @ Euler((0, math.radians(ry), math.radians(rz))).to_matrix().to_4x4() @ Matrix.Diagonal((*sc, 1)))

def rock(x, y, z, r, m='rock', sc=(1, 1, .7), seed=0, detail=2, jag=.28):
    rng = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=detail, radius=r)
    from mathutils import noise
    off = Vector((rng.random() * 50, rng.random() * 50, rng.random() * 50))
    for v in bm.verts: v.co *= 1 + jag * noise.noise(v.co / r * 1.4 + off) * 1.6
    return _obj(bm, m, False, Matrix.Translation((x, y, z)) @ Matrix.Rotation(rng.random() * 6, 4, 'Z') @ Matrix.Diagonal((*sc, 1)))

def torus(x, y, z, R, r, m='rubber', rx=0, ry=0, rz=0, seg=24, sseg=8):
    bm = bmesh.new(); V = []
    for i in range(seg):
        a = i / seg * math.tau
        V.append([bm.verts.new(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b))) for b in (j / sseg * math.tau for j in range(sseg))])
    for i in range(seg):
        for j in range(sseg): bm.faces.new((V[i][j], V[(i + 1) % seg][j], V[(i + 1) % seg][(j + 1) % sseg], V[i][(j + 1) % sseg]))
    return _obj(bm, m, True, Matrix.Translation((x, y, z)) @ Euler([math.radians(a) for a in (rx, ry, rz)]).to_matrix().to_4x4())

def prism(pts, y0, y1, m='steel', bev=0.0):
    """Extrude an XZ polygon between y0 and y1."""
    bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(n): bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=2, affect='EDGES', profile=.6)
    return _obj(bm, m, False, Matrix.Identity(4))

def limb(pts, r, m='steel', jm='joint', jr=1.35):
    for i in range(len(pts) - 1): cyl(pts[i], pts[i + 1], r * (1 - .18 * i), m, r * (1 - .18 * (i + 1)))
    for p in pts[:-1]: ball(*p, r * jr, jm, seg=10)

def text(s, x, y, z, size, m='#101010', rx=90, rz=0, ext=.005, align='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.align_x = align; c.align_y = 'CENTER'
    c.materials.append(pal(m)); o = bpy.data.objects.new('t', c)
    o.matrix_world = STACK[-1] @ Matrix.Translation((x, y, z)) @ Euler((math.radians(rx), 0, math.radians(rz))).to_matrix().to_4x4()
    bpy.context.collection.objects.link(o); return o

# ---------------------------------------------------------------- render & paint
def render(w, h, name):
    s = bpy.context.scene; s.render.resolution_x = int(w); s.render.resolution_y = int(h); s.render.resolution_percentage = 100
    p = f'{RAW}/{name}.png'; s.render.filepath = p; bpy.ops.render.render(write_still=True)
    return cv2.imread(p, cv2.IMREAD_UNCHANGED)

def kuwahara(img, r):
    f = img.astype(np.float32); k = r + 1
    def bx(a): return cv2.boxFilter(a, -1, (k, k), anchor=(0, 0), borderType=cv2.BORDER_REFLECT)
    m, s = bx(f), bx(f * f); var = np.maximum(s - m * m, 0).sum(2)
    ms, vs = [], []
    for dy in (0, r):
        for dx in (0, r):
            T = np.float32([[1, 0, dx], [0, 1, dy]]); hw = (f.shape[1], f.shape[0])
            ms.append(cv2.warpAffine(m, T, hw, borderMode=cv2.BORDER_REFLECT)); vs.append(cv2.warpAffine(var, T, hw, borderMode=cv2.BORDER_REFLECT))
    vs = np.stack(vs); w = 1 / (vs + 1.0) ** 4; w /= w.sum(0)
    return sum(ms[i] * w[i][..., None] for i in range(4))

def paint(img, r=2, sat=1.22, con=1.12, ink=1, lift=1.12, canvas=.0):
    """Painterly finish: Kuwahara smear, colour push, dark ink silhouette."""
    if img.shape[2] == 3: img = np.dstack([img, np.full(img.shape[:2], 255, np.uint8)])
    a = img[..., 3].astype(np.float32) / 255; c = img[..., :3].astype(np.float32)
    fill = cv2.inpaint(img[..., :3], (img[..., 3] < 8).astype(np.uint8), 2, cv2.INPAINT_TELEA) if (a < .03).any() and img.shape[0] * img.shape[1] < 3e5 else c
    if r: c = kuwahara(np.asarray(fill, np.float32), r) * .8 + c * .2
    g = c.mean(2, keepdims=True); c = g + (c - g) * sat; c = ((c / 255 * lift - .5) * con + .5) * 255
    if canvas:
        n = np.random.default_rng(3).normal(0, 1, c.shape[:2]).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), 1.1); c += (n * canvas * 255)[..., None]
    if ink:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ink + 1,) * 2); d = cv2.dilate(a, k)
        c = c * a[..., None] + np.array([22, 14, 12], np.float32) * (1 - a[..., None]); a = np.maximum(a, d * .92)
    return np.dstack([np.clip(c, 0, 255), np.clip(a * 255, 0, 255)]).astype(np.uint8)

def save(img, rel, q=86):
    p = f'{OUT}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True)
    cv2.imwrite(p, img, [cv2.IMWRITE_WEBP_QUALITY, q]); return p

DIRS = [-90, -45, 0, 45, 90]  # S SE E NE N; the engine mirrors SW W NW
def sheet(build, name, cell_m, ppm, elev, frames=4, dirs=DIRS, foot=.30, r=2, light=True, ink=1, q=86, samples=None):
    """Render build(frame) in every direction/frame as a single grid. Returns metadata."""
    reset()
    if samples: bpy.context.scene.cycles.samples = samples
    if light: sun(); area((-60, -30, 60), (0, 0, 0), 5200, (.62, .74, 1), 60)
    se, ce = math.sin(math.radians(elev)), math.cos(math.radians(elev))
    cols, rows = len(dirs), frames; H = cell_m
    for f in range(frames):
        for d, ang in enumerate(dirs):
            cx = (d - (cols - 1) / 2) * cell_m
            sy = ((rows - 1) / 2 - f) * H - (.5 - foot) * H  # screen-space offset of the foot point
            with at(cx, sy / se, 0, rz=ang): build(f / max(1, frames))
    ortho_cam(elev, max(cols * cell_m, rows * H))
    px = round(cell_m * ppm)
    img = render(cols * px, rows * px, name.replace('/', '_'))
    save(paint(img, r, ink=ink), name + '.webp', q)
    return dict(cell=px, cols=cols, rows=rows, ppm=ppm, foot=foot)

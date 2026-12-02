"""Genera AC_mount_v2.blend a partir del boceto AC_mount_boceto.blend.

Uso (con el módulo bpy, Blender 5.x):
    python build.py --src ../AC_mount_boceto.blend --out ../AC_mount_v2.blend

Piezas: Soporte piloto (con prensacable), Soporte fusible, Tapa bornera.
Todo en mm. Tabla: tapa superior en z = 17.5, canto en x = 130.
Los cortes son no destructivos (Bevel + Boolean por colección).
"""
import bpy, bmesh, math, sys
from mathutils import Vector, Matrix

def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

SRC = arg("--src", "../AC_mount_boceto.blend")
OUT = arg("--out", "../AC_mount_v2.blend")

bpy.ops.wm.open_mainfile(filepath=SRC)
scn = bpy.context.scene
Z0 = 17.5          # tapa de la tabla (mm)
EDGE_X = 130.0     # canto de la tabla

# ---------------------------------------------------------------- helpers
def coll(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    p = parent or scn.collection
    if c.name not in p.children:
        p.children.link(c)
    return c

def move_to(obj, c):
    for uc in list(obj.users_collection):
        uc.objects.unlink(obj)
    c.objects.link(obj)

def fillet(pts, rad, seg=5):
    """pts: polígono 2D cerrado; rad por vértice (0 = canto vivo, <0 = chaflán de ese largo)."""
    out = []
    n = len(pts)
    for i in range(n):
        P = Vector(pts[i]); A = Vector(pts[i - 1]); B = Vector(pts[(i + 1) % n])
        r = rad[i]
        if r == 0:
            out.append(P); continue
        u = (A - P).normalized(); v = (B - P).normalized()
        if r < 0:
            out += [P + u * (-r), P + v * (-r)]; continue
        th = u.angle(v) / 2
        d = r / math.tan(th)
        T1 = P + u * d; T2 = P + v * d
        C = P + (u + v).normalized() * (r / math.sin(th))
        a1 = math.atan2(*(T1 - C).yx); a2 = math.atan2(*(T2 - C).yx)
        da = a2 - a1
        while da > math.pi: da -= 2 * math.pi
        while da < -math.pi: da += 2 * math.pi
        for k in range(seg + 1):
            a = a1 + da * k / seg
            out.append(C + Vector((math.cos(a), math.sin(a))) * r)
    return [tuple(p) for p in out]

def mesh_obj(name, bm, c):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    c.objects.link(ob)
    return ob

def extrude(name, pts2d, to3d, d0, d1, c, bevel_caps=True):
    """Extruye un perfil 2D. to3d(u, v, d) -> (x, y, z). Marca con bevel weight el contorno de las tapas."""
    bm = bmesh.new()
    lay = bm.edges.layers.float.get("bevel_weight_edge") or bm.edges.layers.float.new("bevel_weight_edge")
    a = [bm.verts.new(to3d(u, v, d0)) for u, v in pts2d]
    b = [bm.verts.new(to3d(u, v, d1)) for u, v in pts2d]
    fa = bm.faces.new(a); fb = bm.faces.new(list(reversed(b)))
    n = len(pts2d)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([a[i], a[j], b[j], b[i]])
    if bevel_caps:
        for f in (fa, fb):
            for e in f.edges:
                e[lay] = 1.0
    return mesh_obj(name, bm, c)

def lathe(name, origin, axis, sched, c, seg=48):
    """Sólido de revolución: sched = [(t, r), ...] a lo largo de axis desde origin."""
    axis = Vector(axis).normalized()
    q = Vector((0, 0, 1)).rotation_difference(axis)
    M = Matrix.Translation(Vector(origin)) @ q.to_matrix().to_4x4()
    bm = bmesh.new()
    rings = []
    for t, r in sched:
        rings.append([bm.verts.new(M @ Vector((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), t))) for k in range(seg)])
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(seg):
            bm.faces.new([r0[k], r0[(k + 1) % seg], r1[(k + 1) % seg], r1[k]])
    return mesh_obj(name, bm, c)

def loft_y(name, prof_fn, ys_offs, c):
    """Loft a lo largo de Y de un perfil (x, z) que depende de un offset."""
    bm = bmesh.new()
    rings = [[bm.verts.new((x, y, z)) for x, z in prof_fn(off)] for y, off in ys_offs]
    n = len(rings[0])
    bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(n):
            bm.faces.new([r0[k], r1[k], r1[(k + 1) % n], r0[(k + 1) % n]])
    return mesh_obj(name, bm, c)

def cutter_style(ob):
    ob.display_type = 'WIRE'
    ob.hide_render = True
    ob.hide_set(True)

def add_bevel(ob, w=0.6, seg=2):
    m = ob.modifiers.new("Bevel", 'BEVEL')
    m.width = w; m.segments = seg
    m.limit_method = 'WEIGHT'
    try: m.edge_weight = "bevel_weight_edge"
    except Exception: pass
    return m

def add_bool(ob, c, op):
    m = ob.modifiers.new("Suma" if op == 'UNION' else "Cortes", 'BOOLEAN')
    m.operation = op
    m.operand_type = 'COLLECTION'
    m.collection = c
    try: m.solver = 'EXACT'
    except Exception: pass
    return m

def csk_sched_down(top, d_hole=3.8, d_head=7.2, below=6.0, above=10.0):
    """Avellanado 90° mirando hacia arriba (lathe con eje +Z, t = z absoluto)."""
    r, R = d_hole / 2, d_head / 2
    return [(top - below, r), (top - (R - r), r), (top, R), (top + above, R)]

# ---------------------------------------------------------------- materiales
def mat(name, rgb, rough=0.5, metal=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    m.diffuse_color = (*rgb, 1)
    return m

M_ABS = mat("ABS impreso", (0.62, 0.64, 0.66), 0.45)
M_TAPA = mat("ABS tapa", (0.85, 0.42, 0.10), 0.45)
M_WOOD = mat("Madera", (0.42, 0.25, 0.12), 0.7)
M_BLACK = mat("Plástico negro", (0.02, 0.02, 0.022), 0.35)
M_BRASS = mat("Latón", (0.8, 0.6, 0.25), 0.3, 1.0)
M_RED = mat("Lente rojo", (0.9, 0.05, 0.03), 0.15)
M_CABLE = mat("Cable", (0.08, 0.08, 0.09), 0.6)
M_NICKEL = mat("Níquel", (0.75, 0.75, 0.77), 0.25, 1.0)

# ---------------------------------------------------------------- colecciones
C_OLD = coll("Boceto original")
C_REF = coll("Referencia")
C_PZ = coll("Piezas")
C_CUT = coll("Cortes (ocultos)")

for n in ["Porta piloto y cable", "Porta piloto y cable.001", "Portafusible", "Cable", "Fusible ", "Piloto"]:
    ob = bpy.data.objects.get(n)
    if ob: move_to(ob, C_OLD)
for n in ["Base", "Bornera"]:
    ob = bpy.data.objects.get(n)
    if ob: move_to(ob, C_REF)
bpy.data.objects["Base"].data.materials.append(M_WOOD)
bpy.data.objects["Bornera"].data.materials.append(M_BLACK)
bpy.data.objects["Base"].name = "Tabla (ref)"
bpy.data.objects["Bornera"].name = "Bornera (ref)"

# ================================================================ SOPORTES
# Perfil en el plano XZ (u = x, v = altura sobre la tabla), extruido en Y.
PLATE_IN, PLATE_OUT = 118.5, 122.5     # oreja de 4 mm
HOLE_H = 23.0                          # centro del agujero sobre la tabla (z mundo 40.5)
TOP_H = 34.0                           # alto de la oreja
PED_H = 11.0                           # pedestal detrás de la oreja (deja lugar a tuerca + arandela)
LIP_T, LIP_D = 4.0, 20.0               # pestaña que abraza el canto de la tabla
X_IN = 94.0                            # comienzo de la pestaña interior
FLANGE_T = 4.0
STEP_X = 106.0

prof = [
    (X_IN, 0), (EDGE_X, 0), (EDGE_X, -LIP_D), (EDGE_X + LIP_T, -LIP_D),
    (EDGE_X + LIP_T, 5.0), (PLATE_OUT, PED_H + 0.5), (PLATE_OUT, TOP_H), (PLATE_IN, TOP_H),
    (PLATE_IN, PED_H), (STEP_X + 4, PED_H), (STEP_X, PED_H - 4), (STEP_X, FLANGE_T), (X_IN, FLANGE_T),
]
rads = [-0.8, 0, 0, -0.8, 1.5, 2.0, -0.8, -0.8, 1.5, 1.5, 1.5, 1.5, -0.8]
PROF = fillet(prof, rads, seg=6)

def holder(name, y0, y1, hole_d, groove=False):
    yc = (y0 + y1) / 2
    ob = extrude(name, PROF, lambda u, v, d: (u, d, v + Z0), y0, y1, C_PZ)
    ob.data.materials.append(M_ABS)
    add_bevel(ob, 0.6, 2)
    cc = coll("Cortes " + name, C_CUT)
    cuts = []
    R = hole_d / 2
    # agujero de la oreja con chaflán 0.5 en ambas caras
    cuts.append(lathe(f"{name} · agujero Ø{hole_d}", (PLATE_IN, yc, Z0 + HOLE_H), (1, 0, 0),
                      [(-3, R + 3.5), (0, R + 0.5), (0.5, R), (3.5, R), (4.0, R + 0.5), (7, R + 3.5)], cc, 64))
    # tornillo A: vertical, pestaña interior
    xa = (X_IN + STEP_X) / 2
    cuts.append(lathe(f"{name} · tornillo A", (xa, yc, 0), (0, 0, 1), csk_sched_down(Z0 + FLANGE_T), cc, 40))
    # tornillo C: horizontal, en la pestaña del canto
    cuts.append(lathe(f"{name} · tornillo C", (EDGE_X + LIP_T, yc, Z0 - 10), (-1, 0, 0),
                      [(-4, 3.6), (0, 3.6), (1.7, 1.9), (8, 1.9)], cc, 40))
    # chaflanes 45° en las esquinas de arriba de la oreja
    for s, yy in ((1, y0), (-1, y1)):
        tri = [(yy - 2 * s, Z0 + TOP_H - 6), (yy - 2 * s, Z0 + TOP_H + 2), (yy + 6 * s, Z0 + TOP_H + 2)]
        cuts.append(extrude(f"{name} · chaflán {'izq' if s > 0 else 'der'}", tri,
                            lambda u, v, d: (d, u, v), PLATE_IN - 3, PLATE_OUT + 3, cc, False))
    if groove:
        GX, GW, GH = 113.5, 9.2, 8.0     # canal para cable Ø9 (aprieta ~1 mm)
        def arch(off):
            w = GW / 2 + off; zc = Z0 + GH - GW / 2
            pts = [(GX - w, Z0 - 1), (GX + w, Z0 - 1)]
            pts += [(GX + w * math.cos(math.pi * k / 24), zc + w * math.sin(math.pi * k / 24)) for k in range(25)]
            return pts
        T = -0.7   # dientes
        ys = [(y0 - 3, 2.0), (y0, 1.2), (y0 + 1.5, 0), (yc - 5.5, 0), (yc - 4.5, T), (yc - 3.5, 0),
              (yc + 3.5, 0), (yc + 4.5, T), (yc + 5.5, 0), (y1 - 1.5, 0), (y1, 1.2), (y1 + 3, 2.0)]
        cuts.append(loft_y(f"{name} · canal cable", arch, ys, cc))
    for c_ in cuts: cutter_style(c_)
    add_bool(ob, cc, 'DIFFERENCE')
    return ob

holder("Soporte piloto", -89.83, -69.83, 10.2, groove=True)
holder("Soporte fusible", -13.0, 7.0, 12.4)

# ================================================================ TAPA BORNERA
TX0, TX1 = 75.0, 98.0          # ancho 23 (bornera 21)
LEG1, LEG2 = (-69.0, -66.0), (-17.0, -14.0)
TOPZ, TT = 25.0, 3.0           # techo en z mundo 42.5
uprof = [(LEG1[0], 0), (LEG1[1], 0), (LEG1[1], TOPZ - TT), (LEG2[0], TOPZ - TT), (LEG2[0], 0), (LEG2[1], 0),
         (LEG2[1], TOPZ), (LEG1[0], TOPZ)]
urad = [-0.6, -0.6, 2.5, 2.5, -0.6, -0.6, 2.0, 2.0]
tapa = extrude("Tapa bornera", fillet(uprof, urad, seg=6), lambda u, v, d: (d, u, v + Z0), TX0, TX1, C_PZ)
tapa.data.materials.append(M_TAPA)
add_bevel(tapa, 0.6, 2)
c_add = coll("Suma Tapa bornera", C_CUT)
c_cut = coll("Cortes Tapa bornera", C_CUT)

# patas a los costados (prolongan cada pared hacia afuera en Y), en la punta lejos de los soportes
FX0, FX1, FSX = 72.0, 84.0, 77.0      # ancho de la pata y X del tornillo
for i, (s, leg) in enumerate([(-1, LEG1), (1, LEG2)]):
    root = leg[0] if s < 0 else leg[1]             # cara exterior de la pared
    y_in, y_out = root - 2.0 * s, root + 11.0 * s   # 2 mm metida en la pared, 11 mm afuera
    pts = [(FX0, y_in), (FX1, y_in), (FX1, y_out), (FX0, y_out)]
    if s > 0: pts = list(reversed(pts))
    rr = fillet(pts, [0, 0, 3.0, 3.0] if s < 0 else [3.0, 3.0, 0, 0], 6)
    t = extrude(f"Tapa · pata {i+1}", rr, lambda u, v, d: (u, v, d), Z0, Z0 + 3.0, c_add)
    add_bevel(t, 0.5, 2)
    tri = [(root - 1.0 * s, 2.5), (root + 5.0 * s, 2.5), (root - 1.0 * s, 9.0)]
    g = extrude(f"Tapa · nervio {i+1}", tri, lambda u, v, d: (d, u, v + Z0), 81.0, FX1, c_add)
    add_bevel(g, 0.4, 1)
    cut = lathe(f"Tapa · tornillo {i+1}", (FSX, root + 5.5 * s, 0), (0, 0, 1), csk_sched_down(Z0 + 3.0), c_cut, 40)
    cutter_style(cut)
for o in c_add.objects:
    o.display_type = 'WIRE'; o.hide_render = True; o.hide_set(True)
add_bool(tapa, c_add, 'UNION')
add_bool(tapa, c_cut, 'DIFFERENCE')

# ================================================================ REFERENCIAS (componentes reales, aprox.)
def cyl_x(name, x0, x1, y, z, d, m, seg=40):
    o = lathe(name, (x0, y, z), (1, 0, 0), [(0, d / 2), (x1 - x0, d / 2)], C_REF, seg)
    o.data.materials.append(m); return o

def hexnut_x(name, x0, t, y, z, af, m):
    o = lathe(name, (x0, y, z), (1, 0, 0), [(0, af / math.sqrt(3)), (t, af / math.sqrt(3))], C_REF, 6)
    o.data.materials.append(m); return o

zc = Z0 + HOLE_H
yF = -3.0   # portafusible: rosca Ø12, 28 mm detrás del panel + tapa afuera
cyl_x("Portafusible (ref) cuerpo", PLATE_IN - 28, PLATE_IN, yF, zc, 12, M_BLACK)
hexnut_x("Portafusible (ref) tuerca", PLATE_IN - 3, 3, yF, zc, 16, M_NICKEL)
cyl_x("Portafusible (ref) brida", PLATE_OUT, PLATE_OUT + 2, yF, zc, 17, M_BLACK)
cyl_x("Portafusible (ref) tapa", PLATE_OUT + 2, PLATE_OUT + 18, yF, zc, 14, M_BLACK, 24)
o = lathe("Portafusible (ref) terminales", (PLATE_IN - 36, yF, zc), (1, 0, 0), [(0, 3.2), (8, 3.2)], C_REF, 4)
o.data.materials.append(M_BRASS)
yP = -79.83  # piloto: rosca ~Ø10, 30 mm detrás del panel
cyl_x("Piloto (ref) cuerpo", PLATE_IN - 30, PLATE_IN, yP, zc, 9.8, M_BLACK)
hexnut_x("Piloto (ref) tuerca", PLATE_IN - 2.5, 2.5, yP, zc, 13, M_NICKEL)
cyl_x("Piloto (ref) bisel", PLATE_OUT, PLATE_OUT + 3, yP, zc, 13, M_NICKEL)
o = lathe("Piloto (ref) lente", (PLATE_OUT + 3, yP, zc), (1, 0, 0),
          [(0, 5.5), (2, 5.4), (3.5, 4.6), (4.6, 3.0), (5.2, 0.1)], C_REF, 32)
o.data.materials.append(M_RED)
o = lathe("Piloto (ref) terminales", (PLATE_IN - 38, yP, zc), (1, 0, 0), [(0, 3.0), (8, 3.0)], C_REF, 4)
o.data.materials.append(M_BRASS)
o = lathe("Cable 3x1.5 (ref)", (113.5, -125, Z0 + 4.3), (0, 1, 0), [(0, 4.4), (72, 4.3)], C_REF, 32)
o.data.materials.append(M_CABLE)

# ---------------------------------------------------------------- ocultar el boceto viejo
def lc(name, root=None):
    root = root or bpy.context.view_layer.layer_collection
    if root.collection.name == name: return root
    for ch in root.children:
        r = lc(name, ch)
        if r: return r
lc("Boceto original").hide_viewport = True
C_OLD.hide_render = True

scn.unit_settings.system = 'METRIC'
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT)

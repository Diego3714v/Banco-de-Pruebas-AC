"""Verifica las piezas de AC_mount_v2.blend y exporta los STL en orientación de impresión.

Uso:
    python check_export.py --f ../AC_mount_v2.blend --od ../stl

- Soportes: acostados de costado (cara Y abajo), sin soportes de impresión.
- Tapa: parada, con las patas sobre la cama.
"""
import bpy, bmesh, sys, struct, math
from mathutils import Matrix
from mathutils.bvhtree import BVHTree

f = sys.argv[sys.argv.index("--f") + 1]
od = sys.argv[sys.argv.index("--od") + 1]
bpy.ops.wm.open_mainfile(filepath=f)
dg = bpy.context.evaluated_depsgraph_get()

def evbm(ob):
    e = ob.evaluated_get(dg); me = e.to_mesh()
    bm = bmesh.new(); bm.from_mesh(me); bm.transform(ob.matrix_world); e.to_mesh_clear(); return bm

parts = ["Soporte piloto", "Soporte fusible", "Tapa bornera"]
bms = {}
for n in parts:
    bm = evbm(bpy.data.objects[n]); bms[n] = bm
    nm = [e for e in bm.edges if not e.is_manifold]
    xs = [v.co for v in bm.verts]
    mn = [round(min(c[i] for c in xs), 1) for i in range(3)]; mx = [round(max(c[i] for c in xs), 1) for i in range(3)]
    vol = bm.calc_volume()
    print(f"{n}: caras {len(bm.faces)}, no-manifold {len(nm)}, vol {vol:.0f} mm3 (~{vol*1.04/1000:.1f} g ABS), bbox {mn} {mx}")

refs = [o for o in bpy.data.collections["Referencia"].all_objects if o.type == 'MESH' and not o.name.startswith("Tabla")]
for n, bm in bms.items():
    t1 = BVHTree.FromBMesh(bm)
    for r in refs:
        b2 = evbm(r)
        if t1.overlap(BVHTree.FromBMesh(b2)): print("  contacto/choque:", n, "<->", r.name)
        b2.free()
t = [BVHTree.FromBMesh(b) for b in bms.values()]
print("choques entre piezas:", [(parts[i], parts[j]) for i in range(3) for j in range(i + 1, 3) if t[i].overlap(t[j])])

def stl(bm, path, M):
    bm = bm.copy(); bm.transform(M)
    zmin = min(v.co.z for v in bm.verts)
    cx = sum(v.co.x for v in bm.verts) / len(bm.verts); cy = sum(v.co.y for v in bm.verts) / len(bm.verts)
    bm.transform(Matrix.Translation((-cx, -cy, -zmin)))
    bmesh.ops.triangulate(bm, faces=bm.faces)
    with open(path, 'wb') as fh:
        fh.write(b'Banco de Pruebas AC'.ljust(80, b' ')); fh.write(struct.pack('<I', len(bm.faces)))
        for fc in bm.faces:
            fc.normal_update(); fh.write(struct.pack('<3f', *fc.normal))
            for v in fc.verts: fh.write(struct.pack('<3f', *v.co))
            fh.write(b'\0\0')
    print("STL", path, len(bm.faces), "triángulos")

R = Matrix.Rotation(math.radians(90), 4, 'X')
stl(bms["Soporte piloto"], od + "/soporte_piloto.stl", R)
stl(bms["Soporte fusible"], od + "/soporte_fusible.stl", R)
stl(bms["Tapa bornera"], od + "/tapa_bornera.stl", Matrix.Identity(4))

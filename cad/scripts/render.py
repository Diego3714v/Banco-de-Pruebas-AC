"""Renders con Cycles (CPU) de AC_mount_v2.blend.

Uso:
    python render.py --f ../AC_mount_v2.blend --od ../renders --shots general,piloto,atras
"""
import bpy, sys
from mathutils import Vector

f = sys.argv[sys.argv.index("--f") + 1]
od = sys.argv[sys.argv.index("--od") + 1]
which = sys.argv[sys.argv.index("--shots") + 1].split(",")
bpy.ops.wm.open_mainfile(filepath=f)
s = bpy.context.scene
s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 64
try: s.cycles.use_denoising = True
except Exception: pass
s.render.resolution_x = 1600; s.render.resolution_y = 1000
s.view_settings.view_transform = 'AgX'
w = s.world or bpy.data.worlds.new("W"); s.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.16, 0.17, 0.19, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6

def light(name, loc, energy, size):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energy; d.size = size
    o = bpy.data.objects.new(name, d); s.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((100, -40, 30)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

light("key", (260, -260, 320), 4.0e6, 200); light("fill", (-150, -200, 150), 1.2e6, 250); light("rim", (150, 200, 250), 1.5e6, 150)
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); s.collection.objects.link(cam); s.camera = cam
cd.clip_start = 1; cd.clip_end = 5000

SHOTS = {
    "general": ((300, -330, 230), (100, -42, 28), 55),
    "piloto": ((190, -190, 95), (117, -80, 24), 70),
    "atras": ((-10, -175, 135), (88, -42, 24), 50),
}
for k in which:
    loc, tgt, lens = SHOTS[k]
    cam.location = loc; cd.lens = lens
    cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = f"{od}/{k}.png"
    bpy.ops.render.render(write_still=True)
    print("render", k)

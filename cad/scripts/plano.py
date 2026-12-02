"""Plano con cotas de los soportes y la tapa (matplotlib).

Uso:
    python plano.py ../plano_cotas.png
"""
import math, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle
from matplotlib import font_manager as fm

for f in ["/usr/share/fonts/opentype/inter/Inter-Regular.otf", "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"]:
    try: fm.fontManager.addfont(f); plt.rcParams["font.family"] = "Inter"
    except Exception: pass

INK = "#1d2733"; PART = "#dfe3e8"; EDGE = "#2b3440"; DIM = "#c2410c"; WOOD = "#e9d3b5"; MUTED = "#6b7280"; TAPA = "#f6c99a"

def fillet(pts, rad, seg=6):
    out = []; n = len(pts)
    nz = lambda v: (v[0] / math.hypot(*v), v[1] / math.hypot(*v))
    for i in range(n):
        P = pts[i]; A = pts[i - 1]; B = pts[(i + 1) % n]; r = rad[i]
        if r == 0: out.append(P); continue
        u = nz((A[0] - P[0], A[1] - P[1])); v = nz((B[0] - P[0], B[1] - P[1]))
        if r < 0: out += [(P[0] + u[0] * -r, P[1] + u[1] * -r), (P[0] + v[0] * -r, P[1] + v[1] * -r)]; continue
        th = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2; d = r / math.tan(th)
        T1 = (P[0] + u[0] * d, P[1] + u[1] * d); T2 = (P[0] + v[0] * d, P[1] + v[1] * d)
        bi = nz((u[0] + v[0], u[1] + v[1])); h = r / math.sin(th); C = (P[0] + bi[0] * h, P[1] + bi[1] * h)
        a1 = math.atan2(T1[1] - C[1], T1[0] - C[0]); a2 = math.atan2(T2[1] - C[1], T2[0] - C[0]); da = a2 - a1
        while da > math.pi: da -= 2 * math.pi
        while da < -math.pi: da += 2 * math.pi
        out += [(C[0] + r * math.cos(a1 + da * k / seg), C[1] + r * math.sin(a1 + da * k / seg)) for k in range(seg + 1)]
    return out

def dim(ax, p1, p2, txt, off, horiz=True, fs=9):
    (x1, y1), (x2, y2) = p1, p2
    box = dict(fc="white", ec="none", pad=0.6)
    if horiz:
        y = off; ax.plot([x1, x1], [y1, y], color=DIM, lw=.6); ax.plot([x2, x2], [y2, y], color=DIM, lw=.6)
        ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<->", color=DIM, lw=.9, shrinkA=0, shrinkB=0))
        ax.text((x1 + x2) / 2, y + 0.8, txt, ha="center", va="bottom", color=DIM, fontsize=fs, bbox=box)
    else:
        x = off; ax.plot([x1, x], [y1, y1], color=DIM, lw=.6); ax.plot([x2, x], [y2, y2], color=DIM, lw=.6)
        ax.annotate("", (x, y1), (x, y2), arrowprops=dict(arrowstyle="<->", color=DIM, lw=.9, shrinkA=0, shrinkB=0))
        ax.text(x + 0.8, (y1 + y2) / 2, txt, ha="left", va="center", color=DIM, fontsize=fs, rotation=90, bbox=box)

def note(ax, xy, txt, xyt):
    ax.annotate(txt, xy, xyt, fontsize=8.5, color=INK, bbox=dict(fc="white", ec="none", pad=0.5),
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=.6))

E = 130
prof = [(94, 0), (130, 0), (130, -20), (134, -20), (134, 5), (122.5, 11.5), (122.5, 34), (118.5, 34), (118.5, 11), (110, 11), (106, 7), (106, 4), (94, 4)]
rads = [-0.8, 0, 0, -0.8, 1.5, 2.0, -0.8, -0.8, 1.5, 1.5, 1.5, 1.5, -0.8]
P = [(x - E, z) for x, z in fillet(prof, rads)]

fig = plt.figure(figsize=(15, 6.3), dpi=150); fig.patch.set_facecolor("white")
gs = fig.add_gridspec(2, 3, width_ratios=[1.45, 0.75, 1.25], height_ratios=[1, 0.001], wspace=0.12)

# ---- soporte, lateral
ax = fig.add_subplot(gs[0, 0])
ax.set_title("Soporte (piloto / fusible) — vista lateral, corte por el centro", loc="left", fontsize=11, color=INK, weight="semibold")
ax.add_patch(Rectangle((-45, -30), 45, 30, fc=WOOD, ec="none", hatch="////", alpha=.6)); ax.text(-44, -28, "tabla", fontsize=8, color=MUTED)
ax.add_patch(Polygon(P, closed=True, fc=PART, ec=EDGE, lw=1.2))
w = 4.6; zc = 8 - 4.6
arch = [(113.5 - E - w, 0), (113.5 - E + w, 0)] + [(113.5 - E + w * math.cos(math.pi * k / 24), zc + w * math.sin(math.pi * k / 24)) for k in range(25)]
ax.add_patch(Polygon(arch, closed=True, fc="white", ec=EDGE, lw=.9, ls="--"))
note(ax, (113.5 - E, 6), "canal cable Ø9 (solo el del piloto)\n9,2 ancho × 8 alto, aprieta ~1 mm\npedestal 11 alto: deja lugar a la tuerca", (-60, 27))
for s in (-1, 1):
    ax.plot([100 - E + s * 1.9] * 2, [0, 4 - 1.7], color=EDGE, lw=.7, ls="--")
    ax.plot([100 - E + s * 1.9, 100 - E + s * 3.6], [2.3, 4], color=EDGE, lw=.7, ls="--")
note(ax, (100 - E, 2), "tornillo A  Ø3,5 fresado\n(madera, vertical)", (-60, 14))
for s in (1, -1):
    ax.plot([134 - E - 1.7, 130 - E - 0.5], [-10 + s * 1.9] * 2, color=EDGE, lw=.7, ls="--")
    ax.plot([134 - E, 134 - E - 1.7], [-10 + s * 3.6, -10 + s * 1.9], color=EDGE, lw=.7, ls="--")
note(ax, (134 - E, -10), "tornillo C  Ø3,5 fresado\n(al canto de la tabla)", (8, -26))
ax.plot([118.5 - E - 1, 122.5 - E + 1], [23, 23], color=MUTED, lw=.6, ls="-.")
for s in (1, -1): ax.plot([118.5 - E, 122.5 - E], [23 + s * 6.2] * 2, color=EDGE, lw=.7, ls="--")
note(ax, (122.5 - E, 23), "Ø12,4 fusible\nØ10,2 piloto", (-4, 37.5))
dim(ax, (94 - E, 0), (134 - E, 0), "40", -34)
dim(ax, (118.5 - E, 34), (122.5 - E, 34), "4", 36.5)
dim(ax, (118.5 - E, 0), (0, 0), "11,5", -6.5)
dim(ax, (134 - E, 0), (134 - E, 23), "23", 16, horiz=False)
dim(ax, (134 - E, 23), (134 - E, 34), "11", 16, horiz=False)
dim(ax, (134 - E, -20), (134 - E, 0), "20", 9, horiz=False)
dim(ax, (94 - E, 0), (94 - E, 4), "4", -49, horiz=False)
ax.text(6.5, -3, "4", color=DIM, fontsize=9)
ax.annotate("", (0, -3.8), (4, -3.8), arrowprops=dict(arrowstyle="<->", color=DIM, lw=.9, shrinkA=0, shrinkB=0))
ax.text(-1, -37, "0 = canto de la tabla · alturas desde la cara superior · ancho (Y) de cada soporte: 20 mm", fontsize=8, color=MUTED, ha="right")
ax.set_xlim(-62, 24); ax.set_ylim(-40, 42); ax.set_aspect("equal"); ax.axis("off")

# ---- oreja, frente
ax = fig.add_subplot(gs[0, 1]); ax.set_title("Oreja — vista de frente", loc="left", fontsize=11, color=INK, weight="semibold")
ax.add_patch(Polygon(fillet([(0, 11), (20, 11), (20, 34), (0, 34)], [0, 0, -4, -4]), closed=True, fc=PART, ec=EDGE, lw=1.2))
ax.add_patch(Rectangle((0, -20), 20, 31, fc=PART, ec=EDGE, lw=1.2))
ax.add_patch(Circle((10, 23), 6.2, fc="white", ec=EDGE, lw=1)); ax.add_patch(Circle((10, 23), 6.7, fc="none", ec=EDGE, lw=.5))
ax.add_patch(Circle((10, -10), 1.9, fc="white", ec=EDGE, lw=.8)); ax.add_patch(Circle((10, -10), 3.6, fc="none", ec=EDGE, lw=.6))
ax.add_patch(Rectangle((-12, -22), 12, 22, fc=WOOD, ec="none", hatch="////", alpha=.6)); ax.add_patch(Rectangle((20, -22), 12, 22, fc=WOOD, ec="none", hatch="////", alpha=.6))
dim(ax, (0, 34), (20, 34), "20", 38)
dim(ax, (20, 0), (20, 23), "23", 24, horiz=False)
note(ax, (14.4, 30.4), "chaflán 4×45°", (18, 44))
note(ax, (10, -10), "tornillo C", (20.5, -17))
ax.text(10, 4.5, "(debajo: pestaña\nal canto)", ha="center", fontsize=7.5, color=MUTED)
ax.set_xlim(-6, 34); ax.set_ylim(-40, 48); ax.set_aspect("equal"); ax.axis("off")

# ---- tapa
ax = fig.add_subplot(gs[0, 2]); ax.set_title("Tapa de bornera — vista lateral", loc="left", fontsize=11, color=INK, weight="semibold")
U = fillet([(-69, 0), (-66, 0), (-66, 22), (-17, 22), (-17, 0), (-14, 0), (-14, 25), (-69, 25)], [-0.6, -0.6, 2.5, 2.5, -0.6, -0.6, 2, 2])
ax.add_patch(Rectangle((-84, -6), 84, 6, fc=WOOD, ec="none", hatch="////", alpha=.6))
ax.add_patch(Rectangle((-63, 0), 43, 17, fc="#3a3a3a", ec="none")); ax.text(-41.5, 8.5, "bornera 43 × 17", color="white", ha="center", fontsize=8.5)
ax.add_patch(Polygon(U, closed=True, fc=TAPA, ec=EDGE, lw=1.2))
for a, b in ((-80, -69), (-14, -3)):
    ax.add_patch(Rectangle((a, 0), b - a, 3, fc=TAPA, ec=EDGE, lw=1.2))
for gx in ((-69, -74, -69), (-14, -9, -14)):
    ax.add_patch(Polygon([(gx[0], 3), (gx[1], 3), (gx[2], 9)], closed=True, fc=TAPA, ec=EDGE, lw=.8))
for cx in (-74.5, -8.5):
    ax.plot([cx - 1.9, cx - 1.9, cx - 3.6], [0, 1.3, 3], color=EDGE, lw=.7, ls="--")
    ax.plot([cx + 1.9, cx + 1.9, cx + 3.6], [0, 1.3, 3], color=EDGE, lw=.7, ls="--")
dim(ax, (-80, 0), (-69, 0), "11", -9)
dim(ax, (-14, 0), (-3, 0), "11", -9)
dim(ax, (-69, 25), (-14, 25), "55", 30)
dim(ax, (-66, 0), (-17, 0), "49 libre (3 mm por lado)", -4.5)
dim(ax, (-14, 0), (-14, 22), "22 libre", 1, horiz=False)
dim(ax, (-14, 22), (-14, 25), "3", 4.5, horiz=False)
ax.text(-41.5, -17, "ancho 23 (bornera 21) · paredes 3 · patas a los costados, 12 de ancho,\nen la punta lejos de los soportes · tornillo Ø3,5 fresado · nervio 6 mm",
        ha="center", fontsize=8.5, color=MUTED)
ax.set_xlim(-85, 9); ax.set_ylim(-21, 36); ax.set_aspect("equal"); ax.axis("off")

fig.text(0.012, 0.14, "Medidas en mm. Agujeros con +0,2–0,4 de juego para ABS: medí la rosca real con calibre y ajustá. Material: ABS, paredes 4 mm, perímetros ≥4.",
         fontsize=8.5, color=MUTED)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "plano_cotas.png", bbox_inches="tight", facecolor="white")

"""Toon sets for A-041 "The Rats That Lost Their Tails On Purpose" (Style T, vertical 1080x1920). Registered into sets.BUILDERS on import.
TrueWhys original: a generic 1902 tropical colonial-era city (no real building, sign, flag, insignia or religious building copied or shown).
Metres, Z up. Palette (episodes/A-041-rat-tails/look.md): terracotta #B5482E, banana-leaf green #7FAF3F, duck-egg aqua #9FD0C7,
tamarind brown #5A3A22, tail pink #EE8FA0. Variants ending "_bg" hide collection FG, "_fg" render only FG on a transparent film (2D-cast layers).

bounty  (day[_bg|_fg])  the bounty office. Back wall y=2.4 (tall green-shuttered window centre-right onto a sunny street with terracotta roofs,
        wall chart left, shelf of ledgers), ceiling fan. FG = the big desk across the front (top at z 0.92, y -0.6..-0.1) with a brass rubber
        stamp, ink pad, open ledger, coin tray and an empty wicker tray for tails (tails are 2D). The official stands behind it at y ~0.3.
        wide mark: pos (0,-4.0,1.35) tgt (0,1.2,1.25) lens 22 · desk macro (rat's-eye): pos (-0.35,-1.55,1.0) tgt (0.1,0.3,1.05) lens 28
sewer   (lamp)          brick sewer tunnel along +y: arched tamarind brick, murky water channel (x -0.45..0.45) between two walkways,
        hanging lanterns (warm) + aqua bounce, side pipes, a drain grate of light far away.
        walkway mark: pos (0.75,-3.0,0.45) tgt (0.0,4.0,0.7) lens 22
street  (noon)          1902 street: two rows of two-storey shophouses (terracotta roofs, green shutters, balconies), street trees, a hand cart,
        a gutter with a drain grate at (0.9,-0.5). eye mark: pos (0.2,-7.5,1.5) tgt (0,6,2.2) lens 24 · gutter mark: pos (1.0,-2.2,0.18) tgt (0.6,4,0.5) lens 22
farm    (dusk)          the city edge at dusk: wooden shed (open front) full of stacked slatted crates ("rat farm"), banana plants, dirt lane, low hills.
        mark: pos (0.0,-6.0,1.4) tgt (0.2,1.5,1.2) lens 26
"""
import math, random
import bpy
import sets
import sets36
from sets import mat, cyl, sphere, world, sun, area, point, hexrgb, prism_roof
from sets36 import box, plane, _coll, _to, _emit, _layers, _split

TERRA, LEAF, AQUA, TAMA, PINK = "#B5482E", "#7FAF3F", "#9FD0C7", "#5A3A22", "#EE8FA0"
CREAM, BRASS, INK, LINEN = "#F2E8D2", "#C9A23A", "#22181B", "#F4EFE4"


def _brass():
    return mat("brass41", BRASS, rough=0.3, noise=0.0, metal=0.9)


def _shutter_window(x, y, z, hw, hh, sky, strength=3.0, open_=True, face=-1):
    """Window on a wall facing -y (face=-1) with louvred green shutters folded open beside it."""
    box((x, y, z), (hw, 0.03, hh), _emit("sky41_" + sky, sky, strength), bevel=0.0)
    m_f = mat("wf41", CREAM, rough=0.5, noise=0.02)
    for dz in (-hh, hh):
        box((x, y - 0.04, z + dz), (hw + 0.05, 0.05, 0.04), m_f, bevel=0.01)
    for dx in (-hw, 0, hw):
        box((x + dx, y - 0.04, z), (0.035, 0.05, hh + 0.04), m_f, bevel=0.01)
    m_s = mat("shutter41", LEAF, rough=0.55, noise=0.06)
    m_l = mat("louvre41", "#5E8A2C", rough=0.55, noise=0.0)
    for sx in (-1, 1):
        cx = x + sx * (hw + hw / 2 + 0.06) if open_ else x + sx * hw / 2
        box((cx, y - 0.06, z), (hw / 2, 0.025, hh), m_s, bevel=0.008)
        for k in range(int(hh * 2 / 0.09)):
            box((cx, y - 0.09, z - hh + 0.06 + k * 0.09), (hw / 2 - 0.04, 0.01, 0.012), m_l, bevel=0.0, rot=(0.5, 0, 0))


def _roofs_view(x0, x1, y, z0, n=6, seed=4):
    """Terracotta roofs + walls of the street seen through a window (simple flats)."""
    r = random.Random(seed)
    m_r = mat("viewroof", TERRA, rough=0.8, noise=0.1)
    walls = [CREAM, "#E9D7A8", AQUA, "#F0C9A6"]
    for k in range(n):
        cx = x0 + (x1 - x0) * (k + 0.5) / n
        h = r.uniform(0.25, 0.55)
        box((cx, y, z0 + h / 2), ((x1 - x0) / n / 2 * 0.96, 0.01, h / 2), mat("vw" + str(k % 4), walls[k % 4], rough=0.9, noise=0.05), bevel=0.0)
        box((cx, y - 0.01, z0 + h + 0.05), ((x1 - x0) / n / 2 * 1.02, 0.01, 0.06), m_r, bevel=0.0, rot=(0, r.uniform(-0.15, 0.15), 0))
    for k in range(3):                                        # leafy tree crowns
        sphere((x0 + (x1 - x0) * (0.2 + 0.3 * k), y - 0.02, z0 + 0.65), 0.22, mat("viewleaf", LEAF, rough=0.8, noise=0.2), scale=(1.2, 0.2, 1.0), sub=2)


def _fan(x, y, z):
    cyl((x, y, z + 0.25), 0.012, 0.5, mat("fanrod", BRASS, rough=0.3, noise=0.0, metal=0.8), verts=8)
    cyl((x, y, z), 0.09, 0.1, _brass(), verts=20)
    m_b = mat("fanblade", TAMA, rough=0.45, noise=0.08)
    for k in range(4):
        a = k * math.pi / 2 + 0.3
        box((x + 0.36 * math.cos(a), y + 0.36 * math.sin(a), z - 0.02), (0.3, 0.06, 0.006), m_b, bevel=0.004, rot=(0, 0.08, a))


def _stamp(x, y, z, s=1.0):
    """Brass-and-wood rubber stamp standing on its base."""
    box((x, y, z + 0.012 * s), (0.07 * s, 0.05 * s, 0.012 * s), mat("stamprub", TERRA, rough=0.6, noise=0.0), bevel=0.004)
    box((x, y, z + 0.035 * s), (0.075 * s, 0.055 * s, 0.014 * s), _brass(), bevel=0.004)
    cyl((x, y, z + 0.1 * s), 0.016 * s, 0.11 * s, mat("stamph", TAMA, rough=0.4, noise=0.05), verts=12)
    sphere((x, y, z + 0.17 * s), 0.035 * s, mat("stampk", TAMA, rough=0.35, noise=0.0))


def _desk_props(dz):
    """Things on the bounty desk (desk top at z dz)."""
    _stamp(0.38, -0.32, dz, 1.25)
    box((0.62, -0.42, dz + 0.008), (0.08, 0.06, 0.008), mat("inkpad", INK, rough=0.6, noise=0.0), bevel=0.004)
    box((0.62, -0.42, dz + 0.017), (0.07, 0.05, 0.002), mat("inkpadi", TERRA, rough=0.5, noise=0.0), bevel=0.0)
    m_cov = mat("ledgerc", TAMA, rough=0.5, noise=0.06)
    for sx in (-1, 1):                                        # open ledger (blank pages; tallies drawn in 2D)
        box((-0.18 + sx * 0.15, -0.35, dz + 0.01), (0.15, 0.2, 0.008), m_cov, bevel=0.004)
        box((-0.18 + sx * 0.145, -0.35, dz + 0.022), (0.135, 0.185, 0.006), mat("ledgerp", CREAM, rough=0.9, noise=0.03), bevel=0.0, rot=(0, sx * 0.04, 0))
    cyl((-0.62, -0.4, dz + 0.02), 0.1, 0.03, _brass(), verts=28)       # coin tray
    for k in range(9):
        a = k * 0.7
        cyl((-0.62 + 0.05 * math.cos(a), -0.4 + 0.05 * math.sin(a), dz + 0.04 + 0.004 * (k % 3)), 0.018, 0.004,
            mat("coin41", "#B87333", rough=0.3, noise=0.0, metal=0.9), verts=16, rot=(0.1 * math.sin(a), 0.1 * math.cos(a), 0))
    # wicker tray for the tails (empty; 2D tails pile on it)
    box((0.02, -0.18, dz + 0.03), (0.2, 0.14, 0.03), mat("wicker", "#C8964E", rough=0.8, noise=0.25, scale=12), bevel=0.01)
    cyl((-0.85, -0.2, dz + 0.06), 0.03, 0.12, mat("inkbottle41", "#1E1A2E", rough=0.1, noise=0.0), verts=16)
    cyl((-0.8, -0.22, dz + 0.15), 0.005, 0.22, mat("pen41", INK, rough=0.3, noise=0.0), verts=8, rot=(0.3, 0.2, 0))


# ---------------------------------------------------------------- the bounty office (1902, morning)
def set_bounty(variant):
    v, layer = _split(variant)
    world("#CFE8E4", "#FFF1D6", 0.45)
    m_floor = mat("bfloor", "#C98A5E", rough=0.55, noise=0.1, scale=2.0,
                  bricks=dict(scale=5, mortar=0.006, c2="#B57A50", mortar_c="#8A5A3A", w=0.5, h=0.5))   # terracotta floor tiles
    m_wall = mat("bwall", AQUA, rough=0.85, noise=0.04)
    sets36._room(3.2, 6.5, 3.4, m_floor, m_wall, mat("bside", "#8EC2B8", rough=0.85, noise=0.04), back_y=2.4)
    box((0, 2.36, 0.5), (3.2, 0.03, 0.5), mat("bdado", "#7DB3A8", rough=0.6, noise=0.03), bevel=0.0)          # darker dado
    box((0, 2.32, 1.02), (3.2, 0.03, 0.025), mat("btrim", TERRA, rough=0.5, noise=0.0), bevel=0.0)
    # tall shuttered window (centre-right) onto the sunny street
    _shutter_window(0.9, 2.37, 1.85, 0.5, 0.85, "#BFE6F0", 1.6)
    _roofs_view(0.42, 1.38, 2.355, 1.05)
    # wall chart (left): a big paper sheet with a tally grid (blank lines; numbers in 2D)
    box((-1.35, 2.33, 1.95), (0.55, 0.012, 0.42), mat("chart", CREAM, rough=0.9, noise=0.03), bevel=0.0)
    m_ln = mat("chartln", "#C9B79A", rough=0.9, noise=0.0)
    for k in range(6):
        box((-1.35, 2.315, 1.65 + k * 0.12), (0.48, 0.004, 0.004), m_ln, bevel=0.0)
    box((-1.35, 2.31, 2.42), (0.6, 0.02, 0.025), mat("chartbar", TAMA, rough=0.5, noise=0.05), bevel=0.0)
    # shelf of ledgers (far left) + a hat stand with the boater (right)
    m_sh = mat("bshelf", TAMA, rough=0.5, noise=0.1)
    for z in (0.9, 1.3):
        box((-2.5, 2.2, z), (0.5, 0.18, 0.02), m_sh, bevel=0.005)
    r = random.Random(41)
    for z in (0.92, 1.32):
        for k in range(8):
            c = (TERRA, LEAF, TAMA, "#3E5A6E")[k % 4]
            box((-2.88 + k * 0.105, 2.2, z + 0.15), (0.045, 0.14, 0.13 + r.uniform(-0.02, 0.02)), mat("book" + c, c, rough=0.6, noise=0.05), bevel=0.005)
    cyl((2.5, 1.9, 0.9), 0.02, 1.8, m_sh, verts=10)
    for k in range(3):
        cyl((2.5 + 0.12 * math.cos(k * 2.1), 1.9 + 0.12 * math.sin(k * 2.1), 0.05), 0.015, 0.25, m_sh, verts=8,
            rot=(0.6 * math.sin(k * 2.1), -0.6 * math.cos(k * 2.1), 0))
    _fan(0, 0.5, 3.0)
    # a potted palm (back left corner)
    cyl((-2.6, 1.6, 0.2), 0.2, 0.4, mat("bpot", TERRA, rough=0.6, noise=0.1), verts=20, r2=0.15)
    for k in range(6):
        a = k * math.tau / 6
        box((-2.6 + 0.3 * math.cos(a), 1.6 + 0.3 * math.sin(a), 0.85), (0.35, 0.06, 0.008), mat("palm", LEAF, rough=0.7, noise=0.15),
            bevel=0.0, rot=(0, -0.7, a))
    # FG: the big desk across the front
    n0 = set(bpy.data.objects.keys())
    m_d = mat("bdesk", TAMA, rough=0.4, noise=0.12, scale=2.0)
    dz = 0.92
    box((0, -0.35, dz - 0.03), (1.15, 0.38, 0.03), m_d, bevel=0.012)
    box((0, -0.68, dz / 2), (1.12, 0.04, dz / 2 - 0.03), mat("bdeskf", "#6E4A2E", rough=0.45, noise=0.1), bevel=0.01)
    for sx in (-1, 1):
        box((sx * 0.85, -0.35, dz / 2), (0.28, 0.36, dz / 2 - 0.03), m_d, bevel=0.01)
        for k in range(3):
            box((sx * 0.85, -0.725, 0.15 + k * 0.25), (0.24, 0.008, 0.1), mat("bdrawer", "#7A5236", rough=0.45, noise=0.08), bevel=0.004)
            box((sx * 0.85, -0.735, 0.15 + k * 0.25), (0.05, 0.008, 0.01), _brass(), bevel=0.0)
    box((0, -0.35, dz + 0.001), (0.9, 0.3, 0.001), mat("blotter", "#3E6A4E", rough=0.8, noise=0.02), bevel=0.0)
    _desk_props(dz)
    fg = [o for o in bpy.data.objects if o.name not in n0]
    _to(_coll("FG"), fg)
    sun((58, 0, -150), "#FFF1D2", 3.0, 2.0)                    # hot morning sun through the window
    area((0.9, 3.4, 1.9), (90, 0, 180), 1.4, "#FFF0D0", 260)
    area((0, -3.6, 2.8), (40, 0, 0), 4, "#FFF6E8", 320)
    area((-2.4, -0.5, 2.4), (60, 0, -60), 2, "#E4F6F2", 110)
    _layers(layer, fg)


# ---------------------------------------------------------------- the sewer tunnel
def set_sewer(variant):
    world("#1A2A2A", "#2A3A36", 0.35)
    m_br = mat("sbrick", TAMA, rough=0.75, noise=0.12, scale=2.0,
               bricks=dict(scale=6, mortar=0.012, c2="#4A2E1A", mortar_c="#2E1E14", w=0.6, h=0.22))
    m_walk = mat("swalk", "#6E5A4A", rough=0.7, noise=0.15,
                 bricks=dict(scale=4, mortar=0.01, c2="#5E4A3C", mortar_c="#3A2C22", w=0.5, h=0.5))
    L = 14.0
    # floor: two walkways + channel
    for sx in (-1, 1):
        box((sx * 0.85, L / 2 - 3.5, 0.15), (0.4, L / 2, 0.15), m_walk, bevel=0.01)
        box((sx * 0.46, L / 2 - 3.5, 0.29), (0.02, L / 2, 0.02), mat("skerb", "#8A7460", rough=0.6, noise=0.1), bevel=0.005)
    plane((0, L / 2 - 3.5, 0.12), (0.45, L / 2), mat("swater", "#4E7A6A", rough=0.04, noise=0.0, metal=0.3))
    box((0, L / 2 - 3.5, 0.0), (0.46, L / 2, 0.05), mat("schan", "#2A2018", rough=0.9, noise=0.0), bevel=0.0)
    # arched vault: ring segments of brick
    n, R, ZC = 20, 1.42, 0.6
    for i in range(n + 1):                                   # semicircular vault (brick staves tangent to the circle)
        a = math.pi * i / n
        box((-R * math.cos(a), L / 2 - 3.5, ZC + R * math.sin(a)), (0.08, L / 2, 0.25), m_br, bevel=0.0, rot=(0, a - math.pi / 2 + math.pi / 2, 0))
    for sx in (-1, 1):                                       # straight walls below the arch
        box((sx * 1.42, L / 2 - 3.5, ZC / 2), (0.08, L / 2, ZC / 2), m_br, bevel=0.0)
    # rib arches every 2.5 m (lighter brick) for depth rhythm
    m_rib = mat("srib", "#7A5236", rough=0.7, noise=0.1)
    for k in range(6):
        y = -2.0 + k * 2.5
        for i in range(n + 1):
            a = math.pi * i / n
            box((-1.34 * math.cos(a), y, ZC + 1.34 * math.sin(a)), (0.07, 0.1, 0.24), m_rib, bevel=0.0, rot=(0, a, 0))
        for sx in (-1, 1):
            box((sx * 1.34, y, ZC / 2), (0.07, 0.1, ZC / 2), m_rib, bevel=0.0)
    # pipes along the left wall, a side outfall on the right
    m_p = mat("spipe", "#4E5A5A", rough=0.4, noise=0.1, metal=0.5)
    cyl((-1.18, L / 2 - 3.5, 0.75), 0.07, L, m_p, verts=16, rot=(math.pi / 2, 0, 0))
    cyl((-1.12, L / 2 - 3.5, 0.98), 0.04, L, m_p, verts=12, rot=(math.pi / 2, 0, 0))
    for y in (0.5, 5.5):
        cyl((1.3, y, 0.55), 0.16, 0.25, mat("souttube", "#3A3A36", rough=0.5, noise=0.1), verts=20, rot=(0, math.pi / 2, 0))
        cyl((1.18, y, 0.55), 0.13, 0.02, mat("sdark", "#0C0C0C", rough=1.0, noise=0.0), verts=20, rot=(0, math.pi / 2, 0))
    # hanging lanterns (warm pools) + far drain grate shaft (cool light)
    for y in (1.0, 6.0):
        cyl((0.95, y, 1.55), 0.006, 0.7, mat("chain", INK, rough=0.5, noise=0.0), verts=6)
        box((0.95, y, 1.12), (0.06, 0.06, 0.08), mat("lanframe", "#2A2A26", rough=0.4, noise=0.0, metal=0.6), bevel=0.005)
        box((0.95, y, 1.12), (0.045, 0.045, 0.065), _emit("langlow", "#FFC46A", 6.0), bevel=0.0)
        point((0.95, y, 1.08), "#FFB45A", 220, 0.1)
    box((0, 9.5, 2.0), (0.35, 0.35, 0.02), _emit("grate", "#BFF0E6", 5.0), bevel=0.0)
    for k in range(6):
        box((-0.3 + k * 0.12, 9.5, 1.98), (0.012, 0.36, 0.02), mat("gratebar", INK, rough=0.5, noise=0.0), bevel=0.0)
    area((0, 9.5, 1.9), (0, 0, 0), 0.7, "#BFF0E6", 220)
    area((0, -2.8, 1.2), (80, 0, 0), 2.0, AQUA, 160)           # cool bounce from behind the camera
    point((0, 3.5, 1.0), "#7FBFB4", 25, 0.5)


# ---------------------------------------------------------------- the 1902 street (noon)
def _shophouse(x, y, w, d, h, wall, rz=0.0, face=1, seed=0):
    """Two-storey shophouse facing the street (+x side faces -x when face=-1). Ground floor open shopfront, upper floor shutters + balcony."""
    r = random.Random(seed)
    box((x, y, h / 2), (d / 2, w / 2, h / 2), mat("shw" + wall, wall, rough=0.9, noise=0.06), bevel=0.01)
    fx = x - face * d / 2                                     # facade plane
    m_s = mat("shshut", LEAF, rough=0.55, noise=0.06)
    m_dk = mat("shdark", "#3A2A20", rough=0.9, noise=0.0)
    # ground floor: dark shop opening with a wooden fold door half open
    box((fx - face * 0.01, y, 0.9), (0.02, w * 0.38, 0.8), m_dk, bevel=0.0)
    box((fx - face * 0.03, y - w * 0.3, 0.9), (0.02, w * 0.1, 0.8), mat("shdoor", TAMA, rough=0.5, noise=0.1), bevel=0.005)
    # awning
    box((fx - face * 0.35, y, 1.85), (0.35, w * 0.48, 0.02), mat("shawn" + str(seed % 2), (TERRA, "#E9D7A8")[seed % 2], rough=0.7, noise=0.05),
        bevel=0.0, rot=(face * 0.0, face * 0.25, 0))
    # upper floor: two shuttered windows + balcony rail
    for dy in (-w * 0.22, w * 0.22):
        box((fx - face * 0.01, y + dy, 2.95), (0.02, w * 0.12, 0.42), mat("shwin", "#2E3A3A", rough=0.4, noise=0.0), bevel=0.0)
        for sy in (-1, 1):
            box((fx - face * 0.03, y + dy + sy * w * 0.17, 2.95), (0.015, w * 0.06, 0.42), m_s, bevel=0.004)
    box((fx - face * 0.3, y, 2.42), (0.3, w * 0.47, 0.03), mat("shbal", CREAM, rough=0.6, noise=0.02), bevel=0.005)
    for k in range(9):
        cyl((fx - face * 0.58, y - w * 0.45 + k * w * 0.9 / 8, 2.62), 0.012, 0.36, mat("shrail", "#3A4A3A", rough=0.4, noise=0.0, metal=0.4), verts=6)
    box((fx - face * 0.58, y, 2.8), (0.015, w * 0.46, 0.015), mat("shrail", "#3A4A3A", rough=0.4, noise=0.0, metal=0.4), bevel=0.0)
    # cornice + roof (tiled, ridge along the street)
    box((fx - face * 0.08, y, h - 0.05), (0.1, w / 2 + 0.03, 0.06), mat("shcorn", CREAM, rough=0.6, noise=0.02), bevel=0.01)
    prism_roof((x, y, h), d * 0.95, w * 0.98, 0.9, mat("shroof", TERRA, rough=0.8, noise=0.15, scale=8), overhang=0.25, rot_z=math.pi / 2)


def set_street(variant):
    world("#8FD2EA", "#FFF0D2", 1.0)
    plane((0, 6, 0), (30, 40), mat("stground", "#C9A47A", rough=0.95, noise=0.2, scale=1.5))           # packed earth road
    m_side = mat("stpave", "#BFAF98", rough=0.8, noise=0.1, bricks=dict(scale=4, mortar=0.01, c2="#B09F86", mortar_c="#8E7E6A", w=0.5, h=0.5))
    for sx in (-1, 1):
        box((sx * 3.1, 6, 0.08), (0.9, 30, 0.08), m_side, bevel=0.01)
        box((sx * 2.18, 6, 0.04), (0.02, 30, 0.05), mat("stkerb", "#9A8E7E", rough=0.7, noise=0.1), bevel=0.0)
        box((sx * 2.05, 6, 0.01), (0.1, 30, 0.012), mat("stgutter", "#7E705E", rough=0.6, noise=0.1), bevel=0.0)
    # drain grate in the right gutter (the rats' door)
    box((2.05, -0.5, 0.025), (0.12, 0.25, 0.01), mat("stgrate", "#2A2A26", rough=0.4, noise=0.0, metal=0.6), bevel=0.0)
    for k in range(6):
        box((2.05, -0.72 + k * 0.088, 0.03), (0.11, 0.012, 0.01), mat("stgratebar", "#4A4A42", rough=0.4, noise=0.0, metal=0.6), bevel=0.0)
    walls = [CREAM, "#E9D7A8", AQUA, "#F0C9A6", "#E8E0C8", "#D9E8C8"]
    for k in range(9):
        y = -2.0 + k * 3.2
        _shophouse(-5.2, y, 3.1, 3.4, 3.6 + (k % 3) * 0.25, walls[k % 6], face=-1, seed=k)
        _shophouse(5.2, y + 1.3, 3.1, 3.4, 3.7 + ((k + 1) % 3) * 0.25, walls[(k + 3) % 6], face=1, seed=k + 20)
    # street trees (leaf green) on the pavements
    for k in range(6):
        for sx in (-1, 1):
            sets.tree((sx * 3.4, 1.5 + k * 6.0 + (2.0 if sx > 0 else 0), 0.08), s=0.62, leaf=LEAF)
    # a hand cart with baskets (left), sacks
    m_w = mat("cartw", TAMA, rough=0.5, noise=0.1)
    box((-1.4, 3.0, 0.62), (0.45, 0.8, 0.05), m_w, bevel=0.01)
    for sy in (-1, 1):
        cyl((-1.4 + 0.5 * sy * 0, 3.0 + sy * 0.0, 0.0), 0.01, 0.01, m_w, verts=6)
    for sx in (-1, 1):
        cyl((-1.4 + sx * 0.5, 3.2, 0.36), 0.36, 0.06, m_w, verts=24, rot=(0, math.pi / 2, 0))
        cyl((-1.4 + sx * 0.5, 3.2, 0.36), 0.05, 0.08, _brass(), verts=12, rot=(0, math.pi / 2, 0))
    box((-1.4, 1.9, 0.7), (0.03, 0.6, 0.03), m_w, bevel=0.005, rot=(0.15, 0, 0))
    for k, c in enumerate(("#C8964E", "#B5824E", "#D4A85E")):
        cyl((-1.55 + k * 0.17, 3.0 + (k - 1) * 0.3, 0.8), 0.14, 0.24, mat("basket" + c, c, rough=0.85, noise=0.3, scale=10), verts=18, r2=0.11)
    sun((52, 0, 35), "#FFF2D8", 4.0, 2.0)
    area((0, -6, 4), (60, 0, 0), 6, "#FFF6E8", 400)


# ---------------------------------------------------------------- the rat farm at the city edge (dusk)
def set_farm(variant):
    world("#4E3E78", "#FFB27A", 0.9)
    plane((0, 6, 0), (40, 40), mat("fground", "#8A6A44", rough=0.95, noise=0.25, scale=1.2))
    plane((0, 2, 0.003), (1.2, 12), mat("flane", "#B8915E", rough=0.95, noise=0.2, scale=2.0))
    # low hills (silhouette mounds)
    for k, (x, y, r) in enumerate(((-9, 22, 6), (2, 26, 8), (11, 21, 5.5))):
        sphere((x, y, -r * 0.55), r, mat("fhill", "#5E5A48", rough=0.95, noise=0.1), scale=(1.6, 1.0, 1.0), sub=3)
    # the shed: posts, back + side walls of planks, tin-ish roof, open front
    m_pl = mat("fplank", TAMA, rough=0.8, noise=0.2, scale=5)
    m_post = mat("fpost", "#4A2E1A", rough=0.8, noise=0.15)
    sx0, sy0, w, d, h = 0.6, 2.4, 3.4, 2.0, 2.0
    for px in (-w / 2, w / 2):
        for py in (-d / 2, d / 2):
            box((sx0 + px, sy0 + py, h / 2), (0.06, 0.06, h / 2), m_post, bevel=0.01)
    box((sx0, sy0 + d / 2, h / 2), (w / 2, 0.04, h / 2), m_pl, bevel=0.0)
    box((sx0 - w / 2, sy0, h / 2), (0.04, d / 2, h / 2), m_pl, bevel=0.0)
    for k in range(12):                                       # plank seams
        box((sx0 - w / 2 + 0.28 * k, sy0 + d / 2 - 0.045, h / 2), (0.008, 0.005, h / 2), mat("fseam", "#3A2414", rough=0.9, noise=0.0), bevel=0.0)
    box((sx0, sy0 + 0.1, h + 0.12), (w / 2 + 0.3, d / 2 + 0.45, 0.03), mat("froof", LEAF, rough=0.6, noise=0.12), bevel=0.0, rot=(-0.18, 0, 0))
    # stacked slatted crates inside (the "farm"): dark gaps so 2D eyes/rats can peek
    m_cr = mat("fcrate", "#B5824E", rough=0.8, noise=0.25, scale=6)
    m_gap = mat("fgap", "#1A120C", rough=1.0, noise=0.0)
    r = random.Random(7)
    for row in range(3):
        for col in range(5):
            if row == 2 and col in (0, 4):
                continue
            cx, cz = sx0 - 1.3 + col * 0.65, 0.3 + row * 0.56
            box((cx, sy0 + 0.45 + r.uniform(-0.05, 0.05), cz), (0.29, 0.28, 0.26), m_gap, bevel=0.0)
            for k in range(4):
                box((cx, sy0 + 0.17, cz - 0.21 + k * 0.14), (0.3, 0.012, 0.035), m_cr, bevel=0.004)
            for sx in (-1, 1):
                box((cx + sx * 0.29, sy0 + 0.17, cz), (0.02, 0.014, 0.27), m_cr, bevel=0.004)
    # banana plants left and right
    m_bl = mat("fbanana", LEAF, rough=0.7, noise=0.15)
    for (x, y, s) in ((-2.6, 1.6, 1.0), (-3.3, 3.2, 1.2), (3.2, 1.2, 0.9), (3.9, 3.0, 1.1)):
        cyl((x, y, 0.6 * s), 0.07 * s, 1.2 * s, mat("fbtrunk", "#8A9A4A", rough=0.7, noise=0.15), verts=10)
        for k in range(6):
            a = k * math.tau / 6 + 0.3
            box((x + 0.45 * s * math.cos(a), y + 0.45 * s * math.sin(a), 1.25 * s), (0.5 * s, 0.13 * s, 0.006), m_bl, bevel=0.0,
                rot=(0, -0.5, a))
    # a lantern on the shed post (warm), crate stack outside, sacks
    box((sx0 + w / 2 - 0.05, sy0 - d / 2 - 0.08, 1.5), (0.05, 0.05, 0.07), _emit("flan", "#FFC46A", 6.0), bevel=0.0)
    point((sx0 + w / 2 - 0.05, sy0 - d / 2 - 0.2, 1.45), "#FFB45A", 120, 0.1)
    for k in range(3):
        box((-1.6 + k * 0.05, 0.6 + k * 0.1, 0.2 + k * 0.4), (0.28, 0.25, 0.2), m_cr, bevel=0.01, rot=(0, 0, 0.1 * k))
    sun((80, 0, -30), "#FF9E6A", 2.2, 3.0)                   # low dusk sun from the right-back
    area((0, -6, 3), (60, 0, 0), 6, "#B9A4E8", 220)            # violet sky fill
    area((2.0, -2.0, 1.6), (70, 0, 40), 2, "#FFC48A", 90)


sets.BUILDERS.update({"bounty": set_bounty, "sewer": set_sewer, "street": set_street, "farm": set_farm})

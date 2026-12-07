"""Toon sets for A-038 "The Fake Army That Lifted Tanks With Their Hands" (Style T, vertical 1080x1920). Registered into sets.BUILDERS on import.
TrueWhys original (generic WWII-era shapes, no insignia, no flags, no real vehicles copied in detail). Metres, Z up.
Palette (episodes/A-038-ghost-army/look.md): straw #E6C566, hedgerow olive #5E6B2E, cornflower #7FA7E0, rubber slate #4F5B66, heather #9C8AC9.

road      (morning|night)   Normandy country road along x (y -1..1), hedgerows behind (y 2.6), wheat field, poplars, stone farm wall.
    mark: pos (0,-8.5,1.0) tgt (0,2,1.9) lens 22
meadow    (dusk|dawn|night) a meadow full of dummy tanks in rows, camouflage nets, a compressor; high camera.
    mark: pos (0,-14,7.5) tgt (0,6,0.6) lens 24
truck     (dusk)            a sound half-track with two huge speaker horns in a field edge.
    mark: pos (-3.2,-6.5,0.9) tgt (0,0,1.6) lens 24
tent      (night)           inside a canvas radio tent: table, two radio sets, hanging lamp, open flap to the night.
    mark: pos (0,-3.6,1.35) tgt (0,1.0,1.1) lens 22
archive   (day)             a dim records room: grey filing cabinets, a desk with a box of files.
    mark: pos (0,-4.2,1.45) tgt (0,1.5,1.1) lens 24
dummy     (<kind>_<state>_<view>) one inflatable decoy alone on a transparent film, for 2D compositing:
    kind tank|truck|cannon, state full|sag|flat, view side|3q.  mark: pos (side: (0,-11,1.3)  3q: (6.5,-8.5,2.4)) tgt (0,0,1.1) lens 50
"""
import math, random
import bpy
from mathutils import Vector
import sets
from sets import mat, cyl, sphere, world, sun, area, point, hexrgb

STRAW, OLIVE, CORN, SLATE, HEATHER = "#E6C566", "#5E6B2E", "#7FA7E0", "#4F5B66", "#9C8AC9"
R = random.Random(38)


def box(loc, half, m, bevel=0.03, rot=(0, 0, 0)):
    return sets.box(loc, [2 * h for h in half], m, bevel, rot)


def plane(loc, half, m, rot=(0, 0, 0)):
    return sets.plane(loc, [2 * half[0], 2 * half[1]], m, rot)


def _emit(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = hexrgb(color); e.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
    return m


def _rubber(color=SLATE):
    """Painted rubber: soft sheen, faint mottling (the decoys were rubberised fabric painted olive-grey)."""
    m = mat("rubber" + color, color, rough=0.42, noise=0.18, scale=2.5)
    b = m.node_tree.nodes["Principled BSDF"]
    try:
        b.inputs["Coat Weight"].default_value = 0.25; b.inputs["Coat Roughness"].default_value = 0.35
    except Exception:
        pass
    return m


def _sky(top, horizon, strength=1.0):
    world(top, horizon, strength)


def _blob(loc, r, m, scale=(1, 1, 1)):
    o = sphere(loc, r, m, scale=scale, sub=2)
    return o


# ------------------------------------------------------------------ landscape pieces
def hedge(x0, x1, y, h=1.7, m=None, seed=0):
    """A chunky hedgerow made of overlapping squashed spheres along x."""
    rr = random.Random(seed)
    m = m or mat("hedge", OLIVE, rough=0.85, noise=0.35, scale=1.4)
    m2 = mat("hedge2", "#4C5926", rough=0.85, noise=0.35, scale=1.4)
    x = x0
    while x < x1:
        r = rr.uniform(0.55, 0.9)
        _blob((x, y + rr.uniform(-0.25, 0.25), h * 0.55 + rr.uniform(-0.1, 0.15)), r, m if rr.random() < 0.6 else m2,
              scale=(1.25, 0.85, h / 1.5))
        x += r * 1.1


def poplar(loc, s=1.0):
    x, y, z = loc
    cyl((x, y, z + 1.0 * s), 0.12 * s, 2.0 * s, mat("trunk38", "#5E4A3A", noise=0.2))
    _blob((x, y, z + 4.2 * s), 0.9 * s, mat("poplar", "#56652A", rough=0.85, noise=0.3, scale=1.2), scale=(0.75, 0.75, 3.2))


def round_tree(loc, s=1.0, leaf="#66753A"):
    sets.tree(loc, s, leaf)


def field(y0, y1, color=STRAW, x=40):
    m = mat("wheat" + color, color, rough=0.95, noise=0.35, scale=0.9)
    plane((0, (y0 + y1) / 2, 0.02), (x, (y1 - y0) / 2), m)
    # rows of small tufts for texture near the hedge
    tm = mat("tuft" + color, sets_shade(color, 0.9), rough=0.95, noise=0.3)
    rr = random.Random(int(y0 * 10))
    for i in range(160):
        sphere((rr.uniform(-x * 0.5, x * 0.5), rr.uniform(y0, min(y1, y0 + 14)), 0.05), rr.uniform(0.12, 0.25), tm, scale=(1.4, 1.0, 0.7), sub=1)


def sets_shade(hx, k):
    h = hx.lstrip("#"); c = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{max(0, min(255, int(v * k))):02X}" for v in c)


def farm_wall(x0, x1, y, h=1.1):
    m = mat("stone", "#B9AE98", rough=0.9, noise=0.25, scale=3.0, bricks=dict(scale=5, c2="#A89C84", mortar_c="#8E8370", w=0.6, h=0.3))
    box(((x0 + x1) / 2, y, h / 2), ((x1 - x0) / 2, 0.25, h / 2), m, bevel=0.06)
    box(((x0 + x1) / 2, y, h + 0.06), ((x1 - x0) / 2 + 0.05, 0.3, 0.06), mat("capstone", "#9C917C", noise=0.2), bevel=0.04)


def farmhouse(loc, rz=0.0):
    sets.house(loc, 4.4, 3.2, 3.0, rot_z=rz, wall="#E8DCC2", roof="#7A6E62", floors=1, timber=False, door=True)


def road(color="#BFA27C", w=1.4, y0=-12, y1=90):
    """A dirt road running AWAY from the camera along +y (x -w..w), grass verges, wheel ruts."""
    m = mat("road", color, rough=0.95, noise=0.3, scale=1.2)
    cy, hy = (y0 + y1) / 2, (y1 - y0) / 2
    plane((0, cy, 0.01), (w, hy), m)
    vm = mat("verge", "#7C8A44", rough=0.95, noise=0.3, scale=0.8)
    for sx in (-1, 1):
        plane((sx * (w + 1.0), cy, 0.005), (1.0, hy), vm)
    rm = mat("rut", sets_shade(color, 0.86), rough=0.95, noise=0.3)
    for xx in (-0.55, 0.55):
        plane((xx, cy, 0.012), (0.14, hy), rm)
    plane((0, cy, 0.011), (0.18, hy), mat("crown", "#8E9A50", rough=0.95, noise=0.3))
    rr = random.Random(5)
    sm = mat("pebble", "#9A8C7A", noise=0.2)
    for i in range(80):
        sphere((rr.uniform(-w, w), rr.uniform(-6, 14), 0.02), rr.uniform(0.02, 0.05), sm, sub=1)


def hedge_y(x, y0, y1, h=1.8, seed=0):
    rr = random.Random(seed)
    m = mat("hedge", OLIVE, rough=0.85, noise=0.35, scale=1.4)
    m2 = mat("hedge2", "#4C5926", rough=0.85, noise=0.35, scale=1.4)
    y = y0
    while y < y1:
        r = rr.uniform(0.6, 0.95)
        _blob((x + rr.uniform(-0.2, 0.2), y, h * 0.55 + rr.uniform(-0.1, 0.2)), r, m if rr.random() < 0.6 else m2,
              scale=(0.85, 1.25, h / 1.5))
        y += r * 1.15


def flowers(n, x0, x1, y0, y1, seed=1):
    rr = random.Random(seed)
    cols = ["#F4EEDC", STRAW, HEATHER, "#E9735A"]
    for i in range(n):
        c = rr.choice(cols)
        sphere((rr.uniform(x0, x1), rr.uniform(y0, y1), rr.uniform(0.15, 0.35)), 0.035, mat("fl" + c, c, rough=0.7, noise=0.05), sub=1)


def set_road(variant="morning"):
    night = variant == "night"
    if night:
        _sky("#3A3466", HEATHER, 0.55)
        sun((55, 0, 150), "#B9C4FF", 0.9, angle=1.5)                  # moonlight from back right
        point((2.2, 2.5, 2.4), "#FFB96B", 160, 0.4)                    # a work lantern by the road (warm pool)
    else:
        _sky(CORN, "#FBE9C4", 1.1)
        sun((66, 0, -62), "#FFE2B0", 4.2, angle=3.5)                   # low warm morning sun from screen left
        area((0, -9, 6), (60, 0, 0), 10, "#DCE6FF", 120)
    road()
    for sx in (-1, 1):
        hedge_y(sx * 3.4, -2, 70, 1.8, seed=3 + sx)
        plane((sx * 24, 40, 0.0), (20, 60), mat("wheat" + str(sx), STRAW if not night else "#BCA65E", rough=0.95, noise=0.35, scale=0.9))
    for k, y in enumerate(range(4, 70, 6)):                            # poplar avenue
        for sx in (-1, 1):
            poplar((sx * (4.6 + 0.3 * (k % 2)), y + sx * 1.5, 0), s=1.0 + 0.12 * ((k + sx) % 2))
    farm_wall(-9.5, -4.6, 9.0, 1.0)
    farmhouse((-12, 16, 0), rz=0.2)
    round_tree((12, 30, 0), 1.6); round_tree((-16, 40, 0), 1.9)
    flowers(40, -3.0, -2.2, 2, 14, seed=1); flowers(40, 2.2, 3.0, 2, 14, seed=2)
    hm = mat("hill", "#93A35C" if not night else "#4E4F6E", rough=0.95, noise=0.2, scale=0.2)
    for x, r in ((-30, 16), (0, 22), (32, 18)):
        sphere((x, 110, -r * 0.6), r, hm, scale=(2.0, 1.0, 0.6), sub=3)


# ------------------------------------------------------------------ the decoys (also placed in rows in the meadow)
def dummy_tank(at=(0, 0, 0), rz=0.0, state="full", m=None):
    """Generic WWII-era medium tank shape (~6 m long) built from soft, heavily bevelled 'inflated' parts. state full|sag|flat."""
    m = m or _rubber(SLATE)
    mdark = _rubber("#353D45")
    sz = {"full": 1.0, "sag": 0.7, "flat": 0.15}[state]
    wd = {"full": 1.0, "sag": 1.07, "flat": 1.3}[state]
    objs = []
    def add(o):
        objs.append(o); return o
    for sy in (-1, 1):                                   # tracks + road wheels + fenders
        y = sy * 1.05 * wd
        add(box((0, y, 0.55 * sz), (2.95, 0.33 * wd, 0.52 * sz), mdark, bevel=0.42 * sz + 0.02))
        for k in range(6):
            add(cyl((-2.3 + k * 0.92, y + sy * 0.34 * wd, 0.42 * sz), 0.36 * min(1, sz + 0.2), 0.08, m, verts=20,
                    rot=(math.radians(90), 0, 0)))
        add(box((0.1, y, 1.12 * sz), (3.05, 0.4 * wd, 0.07 * max(sz, 0.5)), m, bevel=0.06))
    add(box((0.0, 0, 1.45 * sz), (2.7, 1.2 * wd, 0.42 * sz), m, bevel=0.3 * sz + 0.02))            # hull
    add(box((1.95, 0, 1.25 * sz), (0.9, 1.15 * wd, 0.5 * sz), m, bevel=0.35 * sz + 0.02,
            rot=(0, math.radians(-35 * sz), 0)))                                                        # sloped glacis
    tz = 2.3 * sz if state != "flat" else 0.5
    add(cyl((-0.35, 0, tz), 1.2 * wd, 0.8 * max(sz, 0.25), m, verts=40, bevel=0.3 * max(sz, 0.3)))  # turret
    add(_blob((-0.6, 0.25, tz + 0.42 * max(sz, 0.25)), 0.3, mdark, scale=(1, 1, 0.45)))                # hatch
    add(_blob((0.75, 0, tz), 0.32, m, scale=(1.0, 1.4, 1.0)))                                           # mantlet
    bl = 2.6
    if state == "full":
        add(cyl((0.75 + bl / 2, 0, tz + 0.05), 0.13, bl, m, verts=16, rot=(0, math.radians(90), 0)))
    elif state == "sag":
        add(cyl((0.75 + bl / 2 * 0.82, 0, tz - 0.62), 0.15, bl, m, verts=16, rot=(0, math.radians(90 + 30), 0)))
    else:
        add(cyl((0.75 + bl / 2, 0.35, 0.12), 0.18, bl, m, verts=16, rot=(0, math.radians(90), math.radians(16))))
    if state != "full":
        for ob in objs:
            d = ob.modifiers.new("wr", "DISPLACE")
            tx = bpy.data.textures.new("wr", "CLOUDS"); tx.noise_scale = 0.35
            d.texture = tx; d.strength = 0.05 if state == "sag" else 0.07
    e = bpy.data.objects.new("tank", None); bpy.context.collection.objects.link(e)
    for ob in objs:
        ob.parent = e
    e.location = at; e.rotation_euler = (0, 0, rz)
    return e


def dummy_truck(at=(0, 0, 0), rz=0.0, state="full"):
    """Generic army cargo truck, inflatable: rounded cab + bonnet + an arched canvas back on six soft wheels."""
    m = _rubber("#56604F"); mdark = _rubber("#353D45"); canv = _rubber(OLIVE)
    sz = {"full": 1.0, "sag": 0.72, "flat": 0.16}[state]; wd = {"full": 1.0, "sag": 1.08, "flat": 1.3}[state]
    objs = []
    for x in (-1.9, -0.9, 2.0):
        for sy in (-1, 1):
            objs.append(cyl((x, sy * 0.95 * wd, 0.48 * sz), 0.48 * min(1, sz + 0.25), 0.34, mdark, verts=24, bevel=0.12,
                            rot=(math.radians(90), 0, 0)))
    objs.append(box((0.0, 0, 0.95 * sz), (3.0, 0.95 * wd, 0.14 * max(sz, 0.5)), m, bevel=0.08))              # chassis
    objs.append(box((2.45, 0, 1.3 * sz), (0.65, 0.85 * wd, 0.35 * sz), m, bevel=0.25 * sz + 0.02))           # bonnet
    objs.append(box((1.55, 0, 1.75 * sz), (0.5, 0.95 * wd, 0.65 * sz), m, bevel=0.25 * sz + 0.02))           # cab
    objs.append(box((1.95, 0, 2.0 * sz), (0.06, 0.8 * wd, 0.25 * sz), _rubber("#8FB0C8"), bevel=0.04))      # windscreen
    objs.append(box((-1.1, 0, 1.75 * sz), (1.85, 1.05 * wd, 0.65 * sz), canv, bevel=0.45 * sz + 0.02))      # canvas back
    for k in range(4):
        objs.append(box((-2.5 + k * 0.95, 0, 2.38 * sz), (0.05, 1.07 * wd, 0.05), _rubber("#4C5926"), bevel=0.03))
    if state != "full":
        for ob in objs:
            d = ob.modifiers.new("wr", "DISPLACE"); tx = bpy.data.textures.new("wr", "CLOUDS"); tx.noise_scale = 0.35
            d.texture = tx; d.strength = 0.06
    e = bpy.data.objects.new("truck", None); bpy.context.collection.objects.link(e)
    for ob in objs:
        ob.parent = e
    e.location = at; e.rotation_euler = (0, 0, rz)
    return e


def dummy_cannon(at=(0, 0, 0), rz=0.0, state="full"):
    m = _rubber(SLATE); mdark = _rubber("#3E4852")
    sz = {"full": 1.0, "sag": 0.7, "flat": 0.18}[state]
    objs = []
    for sy in (-1, 1):
        objs.append(sphere((0, sy * 0.85, 0.6 * sz), 0.6, mdark, scale=(1, 0.3, sz), sub=2))     # big wheels
    objs.append(_blob((0.1, 0, 0.9 * sz), 0.7, m, scale=(1.0, 0.8, 0.55 * sz)))                    # shield/carriage
    ang = {"full": 18, "sag": -12, "flat": -2}[state]
    objs.append(cyl((1.4, 0, 1.05 * sz + 0.35 * math.sin(math.radians(ang))), 0.16, 2.6, m, verts=16,
                    rot=(0, math.radians(90 - ang), 0)))
    objs.append(_blob((-1.4, 0, 0.35 * sz), 0.5, mdark, scale=(2.2, 0.35, 0.5 * sz)))                  # trail
    if state != "full":
        for ob in objs:
            d = ob.modifiers.new("wr", "DISPLACE"); tx = bpy.data.textures.new("wr", "CLOUDS"); tx.noise_scale = 0.35
            d.texture = tx; d.strength = 0.05
    e = bpy.data.objects.new("cannon", None); bpy.context.collection.objects.link(e)
    for ob in objs:
        ob.parent = e
    e.location = at; e.rotation_euler = (0, 0, rz)
    return e


def set_dummy(variant="tank_full_side"):
    kind, state, view = variant.split("_")
    _sky("#FFFFFF", "#FFFFFF", 0.9)
    sun((50, 0, -40), "#FFE8C8", 4.0, angle=3.0)
    area((4, -8, 5), (55, 0, 25), 8, "#E4ECFF", 260)
    area((-5, 6, 4), (-60, 0, 200), 5, "#FFF0D8", 160)                    # rim from behind
    {"tank": dummy_tank, "truck": dummy_truck, "cannon": dummy_cannon}[kind]((0, 0, 0), 0.0, state)
    # shadow catcher ground
    g = plane((0, 0, 0), (12, 12), mat("catch", "#FFFFFF", noise=0.0))
    g.is_shadow_catcher = True
    bpy.context.scene.render.film_transparent = True


# ------------------------------------------------------------------ meadow full of decoys
def camo_net(loc, w=3.0, d=2.4):
    m = mat("net", "#6E7A3A", rough=0.95, noise=0.45, scale=4.0)
    o = _blob(loc, 1.0, m, scale=(w, d, 0.45))
    return o


def set_meadow(variant="dusk"):
    if variant == "dawn":
        _sky("#BFD3F2", "#FFD9A0", 1.0); sun((80, 0, -75), "#FFD7A0", 4.0, angle=3.0)
    elif variant == "night":
        _sky("#2E2A55", HEATHER, 0.5); sun((50, 0, 150), "#B9C4FF", 0.8, angle=1.5)
    else:
        _sky(HEATHER, "#FFC98A", 1.0); sun((78, 0, -100), "#FFB878", 3.6, angle=3.0)
    area((0, -16, 9), (55, 0, 0), 16, "#E8DEFF", 400)
    plane((0, 10, 0), (60, 40), mat("meadow", "#7F8D45", rough=0.95, noise=0.35, scale=0.5))
    hedge(-40, 40, 26, 2.2, seed=7)
    for i, x in enumerate(range(-36, 40, 7)):
        poplar((x + (i % 2) * 2, 30 + (i % 3) * 3, 0), 1.2)
    rows = [(-6, 2), (0, 6), (6, 10), (-3, 14), (5, 18)]
    for r, (x0, y) in enumerate(rows):
        for k in range(4):
            x = x0 - 12 + k * 7.5 + (r % 2) * 2
            if abs(x) < 3 and y < 4:
                continue
            dummy_tank((x, y, 0), math.radians(R.uniform(-25, 25) + 90 * (k % 2 == 1 and r == 2)))
    dummy_truck((-11, -2, 0), math.radians(20)); dummy_cannon((10, -1, 0), math.radians(-30))
    camo_net((14, 8, 1.6)); camo_net((-16, 12, 1.6))
    # air compressor + hoses near the camera
    box((3.5, -4.0, 0.45), (0.7, 0.45, 0.45), mat("comp", "#8A8E6A", rough=0.5, noise=0.1))
    cyl((3.5, -4.0, 1.0), 0.25, 0.3, mat("compdark", "#2E3238", rough=0.4), verts=16)


# ------------------------------------------------------------------ sound half-track
def set_truck(variant="dusk"):
    _sky(HEATHER, "#FFC98A", 1.0); sun((76, 0, -110), "#FFB878", 3.6, angle=3.0)
    area((-4, -8, 4), (60, 0, -30), 8, "#DCE0FF", 160)
    plane((0, 10, 0), (60, 40), mat("meadow", "#7F8D45", rough=0.95, noise=0.35, scale=0.5))
    hedge(-30, 30, 12, 2.0, seed=4)
    for x in range(-24, 26, 6):
        poplar((x, 16 + (x % 4), 0), 1.1)
    od = mat("olivedrab", "#59633A", rough=0.6, noise=0.15); dark = mat("trk", "#2E3238", rough=0.7, noise=0.1)
    # half-track: wheels front, track at the back, cab + bed
    for sy in (-1, 1):
        cyl((2.2, sy * 1.0, 0.5), 0.5, 0.3, dark, verts=24, rot=(math.radians(90), 0, 0))
        box((-1.2, sy * 1.0, 0.55), (1.7, 0.2, 0.5), dark, bevel=0.2)
    box((0.4, 0, 1.25), (3.0, 1.15, 0.35), od, bevel=0.05)            # chassis/bed
    box((2.4, 0, 1.75), (0.9, 1.05, 0.55), od, bevel=0.08)            # bonnet + cab
    box((1.75, 0, 2.25), (0.15, 1.0, 0.25), mat("glass", "#9FC3E8", rough=0.1), bevel=0.02)
    # speaker frame + two huge horns pointing toward screen right/front
    box((-1.0, 0, 2.2), (0.12, 0.9, 0.6), dark)
    for sy in (-1, 1):
        cyl((-0.4, sy * 0.55, 2.6), 0.85, 1.5, mat("horn", SLATE, rough=0.35, noise=0.08), verts=32,
            rot=(0, math.radians(90), math.radians(-25)), r2=0.25)
        cyl((-1.2, sy * 0.55 - 0.35, 2.6), 0.32, 0.6, dark, verts=20, rot=(0, math.radians(90), math.radians(-25)))
    # cable reels + crates
    sets.crate((-3.0, 1.8, 0.35), 0.7, 0.3); sets.crate((-3.6, 1.4, 0.35), 0.6, -0.2)
    area((-6, -9, 3), (70, 0, -35), 10, "#FFE0C0", 220)


# ------------------------------------------------------------------ radio tent
def set_tent(variant="night"):
    _sky("#1E1C3A", "#4A4378", 0.3)
    canvas = mat("canvas", "#6E7546", rough=0.9, noise=0.3, scale=2.0, )
    plane((0, 0, 0), (6, 6), mat("tentfloor", "#5A5038", rough=0.95, noise=0.3, scale=1.5))
    # A-frame tent walls (two slanted planes) + back wall with an open flap on the right showing the night
    for sx in (-1, 1):
        o = plane((sx * 1.55, 0.5, 1.35), (1.75, 3.5), canvas, rot=(0, math.radians(sx * 55), 0))
    box((-0.8, 3.2, 1.4), (1.6, 0.03, 1.4), canvas, bevel=0)
    plane((1.6, 3.35, 1.0), (1.0, 1.4), _emit("nightsky", "#3A3466", 1.2), rot=(math.radians(90), 0, 0))
    for i in range(12):                                                  # stars through the flap
        sphere((R.uniform(0.9, 2.4), 3.32, R.uniform(0.6, 2.2)), 0.015, _emit("star", "#FFFFFF", 6.0), sub=1)
    cyl((0, 1.2, 1.4), 0.04, 2.8, mat("pole", "#5E4A3A", noise=0.2), verts=8)
    # table + radios
    wood = mat("table", "#7A5E40", rough=0.6, noise=0.25)
    box((0, 0.8, 0.74), (1.1, 0.5, 0.03), wood)
    for x in (-0.95, 0.95):
        for y in (0.4, 1.2):
            box((x, y, 0.37), (0.03, 0.03, 0.37), wood)
    rmat = mat("radio", "#59633A", rough=0.5, noise=0.1); face = mat("rface", "#2E3238", rough=0.4)
    for x in (-0.45, 0.5):
        box((x, 1.0, 0.98), (0.32, 0.2, 0.22), rmat, bevel=0.02)
        box((x, 0.79, 0.98), (0.27, 0.01, 0.16), face, bevel=0.0)
        for k in range(3):
            sphere((x - 0.15 + k * 0.15, 0.77, 1.02), 0.035, _emit("dial", "#FFD27A" if k != 1 else CORN, 4.0), sub=1)
    box((0.95, 1.05, 0.82), (0.08, 0.06, 0.05), mat("key", "#2E3238"), bevel=0.01)       # morse key
    # hanging lamp
    cyl((0, 0.8, 2.15), 0.01, 0.5, mat("wire", "#22181B"), verts=6)
    cyl((0, 0.8, 1.88), 0.18, 0.14, mat("shade", "#59633A"), verts=20, r2=0.06)
    sphere((0, 0.8, 1.8), 0.06, _emit("bulb", "#FFD9A0", 18.0), sub=2)
    point((0, 0.8, 1.75), "#FFB96B", 220, 0.15)
    area((0, -3, 2.0), (80, 0, 0), 4, "#9C8AC9", 90)                      # faint lavender fill from the open front
    sets.crate((-1.6, 2.2, 0.3), 0.6, 0.2)
    # chairs (one empty, opposite)
    for x, y in ((0, 1.65),):
        box((x, y, 0.45), (0.25, 0.22, 0.03), wood); box((x, y + 0.2, 0.75), (0.25, 0.03, 0.3), wood)
        for dx in (-0.22, 0.22):
            for dy in (-0.18, 0.18):
                box((x + dx, y + dy, 0.22), (0.025, 0.025, 0.22), wood)


# ------------------------------------------------------------------ archive
def set_archive(variant="day"):
    _sky("#55606A", "#8A9097", 0.25)
    wall = mat("awall", "#8E9488", rough=0.9, noise=0.12); floor = mat("afloor", "#5E5A54", rough=0.8, noise=0.2)
    plane((0, 0, 0), (6, 6), floor)
    box((0, 3.0, 1.6), (6, 0.05, 1.6), wall, bevel=0)
    for sx in (-1, 1):
        box((sx * 3.0, 0, 1.6), (0.05, 3.2, 1.6), wall, bevel=0)
    grey = mat("cab", "#7C8590", rough=0.45, noise=0.06, metal=0.2); handle = mat("hnd", "#C9CED6", rough=0.3, metal=0.8)
    for i, x in enumerate((-2.4, -1.6, -0.8, 0.8, 1.6, 2.4)):
        box((x, 2.65, 0.7), (0.36, 0.32, 0.7), grey, bevel=0.02)
        for k in range(4):
            box((x, 2.32, 0.18 + k * 0.35), (0.3, 0.01, 0.15), mat("drawer", "#8A939E", rough=0.45, metal=0.15), bevel=0.01)
            box((x, 2.3, 0.22 + k * 0.35), (0.08, 0.02, 0.015), handle, bevel=0.005)
    box((0, 2.65, 0.5), (0.4, 0.32, 0.5), grey, bevel=0.02)
    # desk + box of files
    wood = mat("adesk", "#6E5A44", rough=0.6, noise=0.2)
    box((0, 0.6, 0.76), (1.0, 0.5, 0.04), wood)
    for x in (-0.9, 0.9):
        box((x, 0.6, 0.38), (0.05, 0.45, 0.38), wood)
    box((0.1, 0.6, 0.98), (0.38, 0.26, 0.18), mat("cardbox", "#B79A6C", rough=0.85, noise=0.2), bevel=0.01)
    for k in range(5):
        box((-0.55, 0.55, 0.82 + k * 0.025), (0.22, 0.3, 0.01), mat("folder", "#D9C08A" if k % 2 else "#C9B07A", rough=0.8), bevel=0.0)
    # one high window + a hanging lamp
    box((-1.2, 2.97, 2.6), (0.6, 0.02, 0.3), _emit("awin", "#CFE0F0", 3.0), bevel=0)
    sun((60, 0, 20), "#E8EEF8", 1.2, angle=2.0)
    cyl((0.6, 0.6, 2.6), 0.2, 0.15, mat("lshade", "#3A4048"), verts=20, r2=0.08)
    point((0.6, 0.6, 2.4), "#FFE3B8", 80, 0.2)
    # dust motes
    for i in range(40):
        sphere((R.uniform(-1.5, 0.5), R.uniform(0.5, 2.8), R.uniform(1.0, 2.6)), 0.008, _emit("dust", "#FFF4DA", 2.5), sub=1)


sets.BUILDERS.update({"road": set_road, "meadow": set_meadow, "truck": set_truck, "tent": set_tent, "archive": set_archive,
                      "dummy": set_dummy})

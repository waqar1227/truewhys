"""Toon sets for A-039 "The Fake Town That Accidentally Became Real" (Style T, vertical 1080x1920). Registered into sets.BUILDERS on import.
TrueWhys original (no real map, logo or building copied). Metres, Z up. Palette (episodes/A-039-fake-town/look.md): oxblood #7A2631,
ochre #C98B2B, slate-sage #5F7A6E, dusk lavender #9C8FBF, map-paper sage #DDE3C8. Variants ending "_bg" hide collection FG, "_fg" render
only FG on a transparent film (2D-cast layers).

mapoffice (day[_bg|_fg])  1930s map-drafting office. Back wall y=2.4 (wall map of an imaginary state, window right), drafting tables
          along the side walls, Otis's slanted drafting desk (FG) centre at y -0.3. People stand at y ~0.4.
          wide mark: pos (0,-4.3,1.45) tgt (0,1.4,1.25) lens 20
maptable  (day|night)      top-down drafting table: a big BLANK map sheet (x -0.42..0.42, y -0.75..0.75 at z 0.8); 2D roads/dot drawn over it.
          mark: pos (0,0,3.1) tgt (0,0,0.8) lens 30 (straight down)
road      (empty|agloe)    Catskill crossroads: rolling slate-sage hills, ochre dirt road along y crossing a lane along x at (0,0),
          lone signpost. "agloe" = lavender dusk + a small roadside business with an AGLOE sign at (2.2, 1.6), porch, lit windows.
          aerial mark: pos (6,-14,11) tgt (0.6,0.8,0) lens 30 · eye mark: pos (-1.2,-5.5,1.4) tgt (1.6,1.6,1.3) lens 26
lawoffice (day[_bg|_fg])   rival's office: slate panelling, bookcase, window with blinds (striped light), desk (FG).
          mark: pos (0,-4.2,1.4) tgt (0,1.5,1.3) lens 22
records   (day)            government records room seen from above a desk: open ledger (blank pages, x -0.32..0.32, y -0.22..0.22 at z 0.8),
          rubber stamp + ink pad, card-file drawers behind. mark: pos (0,-1.0,2.2) tgt (0,0.15,0.8) lens 30
"""
import math, random
import bpy
import sets
import sets36
from sets import mat, cyl, sphere, world, sun, area, point, hexrgb, prism_roof
from sets36 import box, plane, _coll, _to, _emit, _layers, _split, _room, _window, _clock, _plant

OXB, OCHRE, SAGE, LAV, PAPER = "#7A2631", "#C98B2B", "#5F7A6E", "#9C8FBF", "#DDE3C8"
WOOD, WOOD_D, BRASS, INK = "#8A5A3A", "#5E3B26", "#C9A23A", "#22181B"


def _brass():
    return mat("brass39", BRASS, rough=0.3, noise=0.0, metal=0.9)


def _lamp(x, y, z, on=True, shade_col="#2F4F3F"):
    cyl((x, y, z + 0.015), 0.08, 0.03, _brass(), verts=20)
    cyl((x, y, z + 0.2), 0.011, 0.38, _brass(), verts=8)
    cyl((x, y - 0.06, z + 0.4), 0.14, 0.09, mat("lshade" + shade_col, shade_col, rough=0.3, noise=0.0, metal=0.3), verts=24,
        rot=(math.radians(-14), 0, 0), r2=0.06)
    if on:
        cyl((x, y - 0.07, z + 0.355), 0.12, 0.01, _emit("bulb39", "#FFE0A0", 7.0), verts=20)
        point((x, y - 0.12, z + 0.28), "#FFC98A", 60, 0.12)


def _text(body, loc, size, m, rot=(math.pi / 2, 0, 0), extrude=0.01):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    t = bpy.context.active_object
    t.data.body = body
    t.data.align_x = "CENTER"; t.data.align_y = "CENTER"
    t.data.size = size; t.data.extrude = extrude
    t.data.materials.append(m)
    return t


def _wall_map(x, y, z, hw, hh):
    """A framed wall map of an imaginary state: paper, a blue-grey river, ochre roads, oxblood dots (no real geography)."""
    box((x, y, z), (hw + 0.06, 0.03, hh + 0.06), mat("mapframe", WOOD_D, rough=0.4, noise=0.05), bevel=0.01)
    box((x, y - 0.02, z), (hw, 0.02, hh), mat("mappaper", PAPER, rough=0.85, noise=0.04), bevel=0.0)
    rnd = random.Random(39)
    m_road = mat("maproad", OCHRE, rough=0.7, noise=0.0)
    m_riv = mat("mapriver", "#7F9CB0", rough=0.7, noise=0.0)
    for k in range(9):        # roads: thin rotated strips
        cx, cz = x + rnd.uniform(-hw * 0.8, hw * 0.8), z + rnd.uniform(-hh * 0.8, hh * 0.8)
        box((cx, y - 0.045, cz), (rnd.uniform(0.18, 0.5), 0.004, 0.008), m_road, bevel=0.0, rot=(0, rnd.uniform(-1.2, 1.2), 0))
    for k in range(5):
        box((x - hw * 0.6 + k * 0.17, y - 0.044, z + hh * 0.5 - k * 0.12), (0.1, 0.004, 0.012), m_riv, bevel=0.0, rot=(0, -0.6 + k * 0.25, 0))
    m_dot = mat("mapdot", OXB, rough=0.6, noise=0.0)
    for k in range(12):
        cyl((x + rnd.uniform(-hw * 0.85, hw * 0.85), y - 0.05, z + rnd.uniform(-hh * 0.85, hh * 0.85)), 0.018, 0.008, m_dot, verts=12,
            rot=(math.pi / 2, 0, 0))


def _drafting_table(x, y, rz=0.0, lamp=True, paper=PAPER):
    """Slanted drafting board on a wooden frame, with a sheet and a T-square."""
    m_w = mat("dtwood", WOOD, rough=0.5, noise=0.15, scale=2.0)
    c, s = math.cos(rz), math.sin(rz)
    def P(dx, dy, z):
        return (x + dx * c - dy * s, y + dx * s + dy * c, z)
    for dx in (-0.45, 0.45):
        for dy in (-0.25, 0.25):
            box(P(dx, dy, 0.42), (0.03, 0.03, 0.42), m_w, bevel=0.005, rot=(0, 0, rz))
    tilt = math.radians(22)
    box(P(0, 0, 0.9), (0.55, 0.38, 0.02), m_w, bevel=0.01, rot=(tilt, 0, rz))
    box(P(0, -0.01, 0.92), (0.42, 0.29, 0.004), mat("dtpaper" + paper, paper, rough=0.9, noise=0.03), bevel=0.0, rot=(tilt, 0, rz))
    box(P(-0.05, -0.12, 0.88), (0.5, 0.025, 0.006), mat("tsq", "#E8D9B0", rough=0.4, noise=0.0), bevel=0.0, rot=(tilt, 0, rz))
    if lamp:
        _lamp(P(0.45, 0.32, 0)[0], P(0.45, 0.32, 0)[1], 0.98, on=True)


# ---------------------------------------------------------------- 1930s map office
def set_mapoffice(variant):
    v, layer = _split(variant)
    world("#C9C2DD", "#FFE9C7", 0.35)
    m_floor = mat("mofloor", "#7B5A40", rough=0.5, noise=0.18, scale=2.0,
                  bricks=dict(scale=3, mortar=0.004, c2="#6E4E36", mortar_c="#4E3626", w=1.0, h=0.16))
    m_wall = mat("mowall", OXB, rough=0.85, noise=0.05)
    _room(3.2, 6.5, 3.2, m_floor, m_wall, mat("moside", "#6E2029", rough=0.85, noise=0.05), back_y=2.4)
    box((0, 2.36, 0.55), (3.2, 0.04, 0.55), mat("mowain", WOOD_D, rough=0.5, noise=0.08), bevel=0.0)
    box((0, 2.31, 1.1), (3.2, 0.03, 0.025), _brass(), bevel=0.0)
    # wall map (left/centre) + big window (right) with a lavender city sky
    _wall_map(-0.55, 2.33, 2.0, 0.95, 0.62)
    _window(2.0, 2.36, 1.95, 0.6, 0.75, "#BDB3DA", 3.2, frame_col="#E9DDC0")
    m_roof = mat("cityroof", "#6B6390", rough=0.9, noise=0.05)
    for k, (dx, h) in enumerate(((-0.4, 0.35), (-0.05, 0.55), (0.3, 0.28), (0.5, 0.45))):   # city roofs seen through the window
        box((2.0 + dx, 2.42, 1.2 + h / 2), (0.14, 0.01, h / 2), m_roof, bevel=0.0)
    _clock(-2.25, 2.33, 2.6, r=0.17, face="#FBF6EA", rim=BRASS)
    for px in (-1.1, 1.1):                      # hanging pendant lamps fill the top of the vertical frame
        cyl((px, 0.6, 2.85), 0.008, 0.7, mat("cord", INK, rough=0.5, noise=0.0), verts=6)
        cyl((px, 0.6, 2.45), 0.26, 0.16, mat("pendant", "#2F4F3F", rough=0.3, noise=0.0, metal=0.4), verts=28, r2=0.06)
        cyl((px, 0.6, 2.37), 0.2, 0.01, _emit("bulb39", "#FFE0A0", 7.0), verts=20)
        point((px, 0.6, 2.25), "#FFC98A", 90, 0.15)
    for bx_ in (-2.0, -0.7, 0.7, 2.0):         # ceiling beams
        box((bx_, -1.6, 3.1), (0.09, 4.0, 0.1), mat("beam39", WOOD_D, rough=0.6, noise=0.1), bevel=0.01)
    # map drawers (plan chest) under the wall map
    m_ch = mat("planchest", WOOD, rough=0.45, noise=0.12)
    box((-0.55, 2.05, 0.45), (1.0, 0.28, 0.45), m_ch, bevel=0.01)
    for k in range(4):
        box((-0.55, 1.76, 0.15 + k * 0.21), (0.95, 0.01, 0.085), mat("drawerf", "#9A6A46", rough=0.45, noise=0.1), bevel=0.005)
        box((-0.55, 1.745, 0.15 + k * 0.21), (0.12, 0.01, 0.012), _brass(), bevel=0.0)
    # rolled maps in an umbrella stand, a globe
    cyl((1.15, 2.05, 0.3), 0.14, 0.6, mat("stand", "#3A2A20", rough=0.4, noise=0.05), verts=20)
    for k in range(5):
        cyl((1.1 + 0.05 * math.cos(k * 1.3), 2.05 + 0.05 * math.sin(k * 1.3), 0.75), 0.03, 0.7, mat("roll", "#E6E8D2" if k % 2 else PAPER, rough=0.8, noise=0.02),
            verts=12, rot=(0.12 * math.cos(k), 0.12 * math.sin(k), 0))
    # side drafting tables (background workers' places)
    _drafting_table(-2.4, 0.9, rz=math.radians(70))
    _drafting_table(2.5, 0.6, rz=math.radians(-70), lamp=False)
    # FG: Otis's drafting desk (front, slanted top facing camera), stool, ink, pens
    n0 = set(bpy.data.objects.keys())
    m_w = mat("dtwood", WOOD, rough=0.5, noise=0.15, scale=2.0)
    box((0, -0.45, 0.42), (0.95, 0.42, 0.42), m_w, bevel=0.02)
    box((0, -0.45, 0.9), (1.05, 0.5, 0.03), m_w, bevel=0.01, rot=(math.radians(-12), 0, 0))
    box((0, -0.47, 0.935), (0.7, 0.36, 0.004), mat("deskmap", PAPER, rough=0.9, noise=0.03), bevel=0.0, rot=(math.radians(-12), 0, 0))
    for k in range(3):
        box((-0.6 + k * 0.6, -0.89, 0.25), (0.25, 0.01, 0.12), mat("drawerf", "#9A6A46", rough=0.45, noise=0.1), bevel=0.005)
        box((-0.6 + k * 0.6, -0.9, 0.25), (0.08, 0.01, 0.012), _brass(), bevel=0.0)
    cyl((0.8, -0.2, 1.02), 0.045, 0.09, mat("inkbottle", "#1E1A2E", rough=0.1, noise=0.0), verts=16)
    _lamp(-0.82, -0.15, 0.96)
    fg = [o for o in bpy.data.objects if o.name not in n0]
    _to(_coll("FG"), fg)
    sun((55, 0, -35), "#FFF0DA", 2.2, 3.0)
    area((2.0, 1.6, 2.0), (90, 0, 180), 1.4, "#E6E0FF", 180)       # window light
    area((0, -3.4, 2.9), (40, 0, 0), 4, "#FFE8CC", 330)             # warm key from the front
    area((-2.6, -1.0, 2.6), (60, 0, -60), 2, "#FFD7A8", 120)        # warm rim
    _layers(layer, fg)


# ---------------------------------------------------------------- top-down drafting table
def set_maptable(variant):
    night = variant == "night"
    world("#3A3352" if night else "#D9D2E8", "#FFE9C7", 0.2 if night else 0.4)
    m_w = mat("tablewood", WOOD, rough=0.45, noise=0.2, scale=1.4,
              bricks=dict(scale=1.2, mortar=0.002, c2="#7A4E32", mortar_c="#4E3020", w=3.0, h=0.22))
    box((0, 0, 0.76), (1.4, 1.6, 0.04), m_w, bevel=0.01)
    plane((0, 0, 0.0), (6, 6), mat("floor39", "#4E3626", rough=0.6, noise=0.1))
    # the blank map sheet (2D roads go on top), slightly curled corners
    box((0, 0, 0.802), (0.44, 0.78, 0.002), mat("sheet", PAPER, rough=0.9, noise=0.05, scale=6.0), bevel=0.0)
    box((0.0, 0.0, 0.801), (0.46, 0.8, 0.001), mat("sheetsh", "#B9C0A2", rough=0.9, noise=0.0), bevel=0.0)
    # props around the sheet: ink bottle, pen tray, ruler, pencils, coffee cup, a magnifier
    cyl((0.68, 0.55, 0.85), 0.06, 0.1, mat("inkbottle", "#1E1A2E", rough=0.1, noise=0.0), verts=20)
    cyl((0.68, 0.55, 0.91), 0.03, 0.03, mat("inkcap", INK, rough=0.3, noise=0.0), verts=16)
    box((-0.66, 0.2, 0.81), (0.04, 0.5, 0.006), mat("ruler", "#E8D9B0", rough=0.4, noise=0.0), bevel=0.0, rot=(0, 0, 0.06))
    for k in range(3):
        cyl((-0.72 + k * 0.05, -0.45, 0.815), 0.008, 0.24, mat("pencil%d" % k, (OCHRE, OXB, SAGE)[k], rough=0.4, noise=0.0), verts=6,
            rot=(math.pi / 2, 0, 0.3 + 0.1 * k))
    cyl((0.7, -0.6, 0.83), 0.06, 0.08, mat("cup", "#F3EBDA", rough=0.3, noise=0.0), verts=24)
    cyl((0.7, -0.6, 0.868), 0.05, 0.002, mat("coffee", "#3A2416", rough=0.2, noise=0.0), verts=24)
    bpy.ops.mesh.primitive_torus_add(location=(-0.62, -0.9, 0.82), major_radius=0.09, minor_radius=0.012)
    sets.obj_from(bpy.context.active_object, _brass())
    cyl((-0.62, -0.9, 0.815), 0.085, 0.004, mat("lens", "#DDEBEF", rough=0.05, noise=0.0), verts=24)
    if night:
        point((0.9, 0.9, 1.6), "#FFC98A", 260, 0.3)
        area((0, 0, 3.4), (0, 0, 0), 1.5, "#BDB3DA", 40)
    else:
        sun((25, 10, -30), "#FFF0DA", 2.0, 4.0)
        area((0.6, 0.8, 2.6), (20, -20, 0), 2, "#FFE8CC", 160)
        area((-1.5, -1.0, 2.2), (40, 30, 0), 2, "#E6E0FF", 60)


# ---------------------------------------------------------------- Catskill crossroads
def _height(x, y):
    """Ground height: flat (z 0.34) along both roads, rolling hills away from them, bigger hills far away."""
    def band(d, a=1.6, b=4.5):
        d = abs(d)
        if d <= a:
            return 1.0
        u = min(1.0, (d - a) / (b - a))
        return 1 - u * u * (3 - 2 * u)
    road = max(band(x), band(y), band(math.hypot(x - 2.4, y - 1.4), 2.4, 5.0))     # roads + the pad where the business stands
    r = math.hypot(x, y)
    h = (math.sin(x * 0.09 + 0.5) * 2.2 + math.cos(y * 0.07 + 1.3) * 2.6 + math.sin((x - y) * 0.15) * 0.9 + 2.0) * min(1.0, r / 14)
    h += max(0.0, (r - 20) / 8) ** 1.6 * 1.2
    return 0.34 + max(0.0, h) * (1 - min(1.0, road)) * 0.9


def _hills(c1, c2):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=320, y_subdivisions=320, size=120)
    o = bpy.context.active_object
    for vv in o.data.vertices:
        vv.co.z = _height(vv.co.x, vv.co.y)
    m = bpy.data.materials.new("hills39"); m.use_nodes = True; nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]; bsdf.inputs["Roughness"].default_value = 0.95
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.08
    nt.links.new(geo.outputs["Position"], nz.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.35; cr.elements[0].color = hexrgb(c1)
    cr.elements[1].position = 0.7; cr.elements[1].color = hexrgb(c2)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    return sets.obj_from(o, m, 0)


def _pine(x, y, z, s=1.0, col="#3F5A4E"):
    cyl((x, y, z + 0.4 * s), 0.1 * s, 0.8 * s, mat("ptrunk", "#5A3E2A", rough=0.8, noise=0.2), verts=8)
    m = mat("pine" + col, col, rough=0.85, noise=0.2, scale=2.0)
    for k, (r, h) in enumerate(((0.9, 1.1), (0.7, 1.0), (0.48, 0.9))):
        cyl((x, y, z + (0.9 + k * 0.6) * s), r * s, h * s, m, verts=10, r2=0.02 * s)


def set_road(variant):
    dusk = variant == "agloe"
    if dusk:
        world("#8A7EC0", "#F6B98A", 1.1)
    else:
        world("#9FC4E6", "#F4E6C8", 0.9)
    _hills("#5F7A6E", "#7E9784" if not dusk else "#6F8476")
    m_road = mat("dirt39", OCHRE if not dusk else "#B07A2A", rough=0.95, noise=0.35, scale=1.2)
    box((0, 0, 0.345), (1.0, 60, 0.012), m_road, bevel=0.0)                 # main dirt road (along y)
    box((0, 0, 0.343), (60, 0.8, 0.012), m_road, bevel=0.0)                # the lane (along x)
    m_rut = mat("rut39", "#8E6420", rough=0.95, noise=0.2)
    for sx in (-0.4, 0.4):
        box((sx, 0, 0.358), (0.06, 60, 0.003), m_rut, bevel=0.0)
    # signpost at the corner (blank boards: the picture never shows a place name here)
    m_post = mat("post39", "#6B4A32", rough=0.7, noise=0.2)
    box((-1.4, -1.3, 1.1), (0.05, 0.05, 0.75), m_post, bevel=0.01)
    box((-1.1, -1.3, 1.7), (0.4, 0.03, 0.1), mat("board39", "#E8DDB8", rough=0.8, noise=0.1), bevel=0.01, rot=(0, 0, 0.1))
    box((-1.65, -1.3, 1.5), (0.3, 0.03, 0.09), mat("board39", "#E8DDB8", rough=0.8, noise=0.1), bevel=0.01, rot=(0, 0, -0.15))
    # fence posts + wire along the road
    for k in range(-12, 13):
        box((-1.6, k * 1.6 + 0.4, 0.75), (0.04, 0.04, 0.4), m_post, bevel=0.005)
    rnd = random.Random(39)
    for k in range(70):          # scattered pines on the hills
        x, y = rnd.uniform(-45, 45), rnd.uniform(-10, 55)
        if abs(x) < 4 or abs(y) < 3:
            continue
        if 2 < x < 14 and -16 < y < -2:      # keep the aerial camera path clear
            continue
        z = _height(x, y)
        _pine(x, y, z - 0.1, s=rnd.uniform(1.4, 2.6), col=("#3F5A4E", "#4E6A5A", "#35503F")[k % 3])
    if dusk:
        # the small roadside business that took the name from the map
        m_wall = mat("clap39", "#E9DDC0", rough=0.8, noise=0.1, bricks=dict(scale=6, mortar=0.006, c2="#DCCFAE", mortar_c="#B8A884", w=4.0, h=0.18))
        bx, by = 2.4, 1.9
        box((bx, by, 0.36 + 1.05), (1.25, 0.95, 1.05), m_wall, bevel=0.01)
        prism_roof((bx, by, 0.36 + 2.1), 2.5, 1.9, 0.9, mat("roof39", OXB, rough=0.7, noise=0.1), overhang=0.25)
        box((bx, by - 1.35, 0.36 + 0.06), (1.35, 0.4, 0.06), mat("porch39", "#8A6A4A", rough=0.7, noise=0.15), bevel=0.01)
        for sx in (-1.25, 1.25):
            box((bx + sx, by - 1.68, 0.36 + 0.9), (0.05, 0.05, 0.85), mat("porchpost", "#E9DDC0", rough=0.7, noise=0.05), bevel=0.01)
        box((bx, by - 1.35, 0.36 + 1.78), (1.4, 0.45, 0.04), mat("porchroof", "#5F7A6E", rough=0.7, noise=0.1), bevel=0.01, rot=(math.radians(-8), 0, 0))
        win = _emit("win39", "#FFD58A", 4.0)
        for sx in (-0.7, 0.7):
            box((bx + sx, by - 0.96, 0.36 + 1.1), (0.28, 0.01, 0.3), win, bevel=0.0)
            box((bx + sx, by - 0.975, 0.36 + 1.1), (0.3, 0.01, 0.02), mat("mullion", "#5E3B26", rough=0.5, noise=0.0), bevel=0.0)
        box((bx, by - 0.96, 0.36 + 0.75), (0.25, 0.01, 0.55), mat("door39", "#5F7A6E", rough=0.6, noise=0.05), bevel=0.01)
        # the AGLOE sign board above the porch
        box((bx, by - 1.80, 0.36 + 2.05), (0.99, 0.03, 0.3), mat("signfr39", OXB, rough=0.6, noise=0.05), bevel=0.01)
        box((bx, by - 1.84, 0.36 + 2.05), (0.94, 0.02, 0.25), mat("signbd39", PAPER, rough=0.7, noise=0.1), bevel=0.0)
        _text("AGLOE", (bx, by - 1.89, 0.36 + 2.02), 0.42, mat("signtxt39", "#4A1820", rough=0.5, noise=0.0), extrude=0.015)
        box((bx + 0.8, by + 0.2, 0.36 + 2.9), (0.14, 0.14, 0.45), mat("chim39", "#8A3A2E", rough=0.8, noise=0.2,
            bricks=dict(scale=8, mortar=0.01, c2="#7A3026", mortar_c="#C9B8A0", w=2.0, h=1.0)), bevel=0.0)
        point((bx, by - 1.6, 0.36 + 1.7), "#FFC98A", 120, 0.2)            # porch lamp
        point((bx, by - 2.5, 0.36 + 2.2), "#FFE6C0", 260, 0.25)            # sign light
        area((bx, by - 4.0, 2.8), (65, 0, 0), 1.6, "#FFE6C0", 220)
        # an old pickup-shaped truck (generic, no brand)
        m_tr = mat("truck39", "#7E9784", rough=0.4, noise=0.05, metal=0.2)
        box((0.9, 1.1, 0.75), (0.45, 0.85, 0.22), m_tr, bevel=0.08)
        box((0.9, 1.35, 1.12), (0.4, 0.32, 0.2), m_tr, bevel=0.08)
        for sx in (-0.45, 0.45):
            for sy in (0.5, 1.75):
                cyl((0.9 + sx, sy, 0.6), 0.2, 0.12, mat("tyre", INK, rough=0.8, noise=0.0), verts=20, rot=(0, math.pi / 2, 0))
        sun((72, 0, 120), "#FFA070", 2.6, 6.0)
        area((-3, -8, 6), (50, 0, -20), 8, "#BDB3DA", 650)
    else:
        sun((40, 0, 150), "#FFF2D8", 3.6, 3.0)
        area((-4, -9, 7), (50, 0, -25), 8, "#E6F0FF", 250)


# ---------------------------------------------------------------- the rival's office
def set_lawoffice(variant):
    v, layer = _split(variant)
    world("#C9D2CF", "#F4EAD8", 0.35)
    m_floor = mat("lofloor", "#4E4038", rough=0.5, noise=0.1, bricks=dict(scale=4, mortar=0.003, c2="#43372F", mortar_c="#2E2620", w=1.0, h=1.0))
    m_wall = mat("lowall", SAGE, rough=0.7, noise=0.04)
    _room(3.0, 6.0, 3.1, m_floor, m_wall, mat("loside", "#566E63", rough=0.7, noise=0.04), back_y=2.2)
    # wood panelling with raised panels
    m_pan = mat("lopanel", "#4C5E56", rough=0.5, noise=0.05)
    for k in range(-5, 6):
        box((k * 0.55, 2.15, 0.7), (0.22, 0.03, 0.45), m_pan, bevel=0.02)
    box((0, 2.12, 1.25), (3.0, 0.04, 0.03), mat("lorail", WOOD_D, rough=0.4, noise=0.0), bevel=0.0)
    # window with blinds (emissive slats with dark gaps = striped light)
    box((-1.5, 2.16, 2.0), (0.6, 0.02, 0.7), _emit("losky", "#EEF2E6", 3.0), bevel=0.0)
    m_sl = mat("blind", "#E8E0CC", rough=0.6, noise=0.0)
    for k in range(14):
        box((-1.5, 2.1, 1.35 + k * 0.1), (0.62, 0.01, 0.025), m_sl, bevel=0.0, rot=(0.6, 0, 0))
    # tall bookcase (right) with law books in slate/oxblood/ochre
    m_sh = mat("loshelf", WOOD_D, rough=0.5, noise=0.1)
    box((1.6, 1.9, 1.3), (0.8, 0.25, 1.3), m_sh, bevel=0.02)
    rnd = random.Random(391)
    cols = [OXB, "#2F3E38", OCHRE, "#46584F", "#5E3B26", PAPER]
    for z in (0.35, 0.95, 1.55, 2.15):
        x = 0.9
        while x < 2.3:
            bw = rnd.uniform(0.04, 0.06); bh = rnd.uniform(0.38, 0.46)
            box((x + bw, 1.75, z + bh / 2), (bw, 0.12, bh / 2), mat("lbook%d" % (int(x * 97) % 6), cols[int(x * 97) % 6], rough=0.55, noise=0.05), bevel=0.01)
            x += 2 * bw + 0.006
        box((1.6, 1.72, z - 0.03), (0.78, 0.15, 0.025), m_sh, bevel=0.0)
    # framed certificate + clock
    box((0.1, 2.14, 2.2), (0.22, 0.02, 0.16), mat("lfr", BRASS, rough=0.3, noise=0.0, metal=0.8), bevel=0.01)
    box((0.1, 2.12, 2.2), (0.18, 0.01, 0.12), mat("lcert", "#F3EBDA", rough=0.8, noise=0.0), bevel=0.0)
    _clock(-0.35, 2.13, 2.55, r=0.15, face="#F3EBDA", rim=WOOD_D)
    box((0.0, 1.0, 1.0), (0.34, 0.08, 0.45), mat("lochair", OXB, rough=0.4, noise=0.05), bevel=0.08)   # high-backed chair
    # FG desk
    n0 = set(bpy.data.objects.keys())
    m_d = mat("lodesk", WOOD_D, rough=0.35, noise=0.1, scale=2.0)
    box((0, -0.3, 0.78), (1.1, 0.5, 0.04), m_d, bevel=0.02)
    for sx in (-1, 1):
        box((sx * 0.82, -0.3, 0.38), (0.25, 0.46, 0.38), m_d, bevel=0.02)
    box((0, -0.25, 0.825), (0.35, 0.24, 0.006), mat("lblot", "#2F3E38", rough=0.9, noise=0.05), bevel=0.0)
    box((0.45, -0.35, 0.83), (0.16, 0.12, 0.01), mat("lpapers", "#F3EBDA", rough=0.9, noise=0.0), bevel=0.0, rot=(0, 0, -0.2))
    _lamp(-0.78, -0.2, 0.82, on=False, shade_col="#2F3E38")
    fg = [o for o in bpy.data.objects if o.name not in n0]
    _to(_coll("FG"), fg)
    sun((60, 0, -150), "#FFF6E6", 2.6, 2.0)
    area((-1.5, 1.4, 2.0), (90, 0, 180), 1.4, "#F2F6EA", 220)
    area((0, -3.4, 2.8), (40, 0, 0), 4, "#FFF0DE", 300)
    area((2.6, -1.0, 2.5), (60, 0, 60), 2, "#E6E0FF", 90)
    _layers(layer, fg)


# ---------------------------------------------------------------- government records room (ledger close-up)
def set_records(variant):
    world("#D9D3EA", "#F4EEF8", 0.4)
    plane((0, 0, 0), (6, 6), mat("rfloor", "#6B6390", rough=0.6, noise=0.05))
    box((0, 2.4, 1.6), (4, 0.05, 1.6), mat("rwall", LAV, rough=0.85, noise=0.04), bevel=0.0)
    # card-file cabinets (wall of small drawers) behind the desk
    m_cab = mat("rcab", "#7E7598", rough=0.4, noise=0.03, metal=0.2)
    box((0, 2.1, 1.1), (1.6, 0.25, 1.1), m_cab, bevel=0.01)
    m_dr = mat("rdrawer", "#A79FC2", rough=0.4, noise=0.02, metal=0.1)
    for r in range(7):
        for c in range(8):
            x, z = -1.4 + c * 0.4, 0.2 + r * 0.29
            box((x, 1.84, z), (0.17, 0.01, 0.12), m_dr, bevel=0.005)
            box((x, 1.83, z + 0.06), (0.06, 0.008, 0.02), mat("rlabel", "#F3EBDA", rough=0.8, noise=0.0), bevel=0.0)
            box((x, 1.828, z - 0.03), (0.04, 0.01, 0.01), _brass(), bevel=0.0)
    # desk + open ledger (blank pages; entries drawn in 2D)
    box((0, 0.1, 0.76), (1.1, 0.6, 0.04), mat("rdesk", "#5E4A3A", rough=0.4, noise=0.1), bevel=0.02)
    box((0, 0.1, 0.38), (1.0, 0.55, 0.36), mat("rdesk", "#5E4A3A", rough=0.4, noise=0.1), bevel=0.02)
    m_cov = mat("rcover", OXB, rough=0.5, noise=0.08)
    for sx in (-1, 1):
        box((sx * 0.17, 0.15, 0.805), (0.17, 0.23, 0.008), m_cov, bevel=0.005)
        box((sx * 0.165, 0.15, 0.818), (0.155, 0.215, 0.006), mat("rpage", "#F3EBDA", rough=0.9, noise=0.03), bevel=0.0, rot=(0, sx * 0.04, 0))
    box((0, 0.15, 0.818), (0.006, 0.22, 0.008), mat("rspine", "#5A1C24", rough=0.5, noise=0.0), bevel=0.0)
    # rubber stamp + ink pad (right), pen (left)
    box((0.55, 0.0, 0.795), (0.09, 0.06, 0.012), mat("rpad", INK, rough=0.6, noise=0.0), bevel=0.005)
    cyl((0.55, 0.22, 0.83), 0.04, 0.05, mat("rstampbase", WOOD, rough=0.5, noise=0.1), verts=20)
    cyl((0.55, 0.22, 0.9), 0.02, 0.09, mat("rstamph", WOOD_D, rough=0.4, noise=0.0), verts=12)
    sphere((0.55, 0.22, 0.96), 0.035, mat("rknob", WOOD_D, rough=0.4, noise=0.0))
    cyl((-0.5, 0.05, 0.795), 0.008, 0.2, mat("rpen", INK, rough=0.3, noise=0.0), verts=8, rot=(math.pi / 2, 0, 0.4))
    sun((50, 10, -20), "#F4F2FF", 2.2, 3.0)
    area((0, -0.6, 2.6), (20, 0, 0), 2.5, "#F6F2FF", 300)
    area((1.4, 1.0, 2.0), (50, 0, 120), 1.5, "#FFE8CC", 80)


sets.BUILDERS.update({"mapoffice": set_mapoffice, "maptable": set_maptable, "road": set_road, "lawoffice": set_lawoffice, "records": set_records})

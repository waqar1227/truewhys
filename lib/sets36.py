"""Toon sets for A-036 "This Doctor Cracked One Hand 36,500 Times" (Style T, vertical 1080x1920). Registered into sets.BUILDERS on import.
TrueWhys original. Metres, Z up. Palette (episodes/A-036-knuckle-test/look.md): cobalt #2F5DA8, dusty rose #D98B8B, butter cream #F6E7B0,
taupe #8C7B70, X-ray ice #9BE7F0. Variants ending "_bg" hide collection FG, "_fg" render only FG on a transparent film (2D-cast layers).

kitchen  (morning[_bg|_fg])  1950s kitchen. Back wall y=2.0, floor z=0. Table (FG) centre (0,-0.35), top z 0.76. People stand at y~0.3.
    mark: pos (0,-4.6,1.25) tgt (0,1.0,1.12) lens 19 (9:16)
office   (day|dusk[_bg|_fg])  doctor's office. Back wall y=2.2, window left, wall calendar at (0.75,2.17,1.75), desk (FG) at y -0.2.
    mark: pos (0,-4.4,1.3) tgt (0,1.2,1.2) lens 19
xray     (on)                 dark reading room; lightbox (2 film panels) on the back wall x -0.55..0.55, z 1.05..1.85.
    mark: pos (0.35,-3.4,1.4) tgt (0,1.9,1.35) lens 22
mri      (day)                MRI room: white ring scanner (bore axis = y), patient table sliding in toward -y.
    mark: pos (2.6,-4.4,1.6) tgt (0,0.2,1.0) lens 20
joint    (closed|bubble)      giant cutaway of a finger joint (vertical finger), dark cobalt void. Gap centre at (0,0,0).
    mark: pos (0,-6.2,0.2) tgt (0,0,0.1) lens 30
hall     (day)                lecture hall seen from the back rows toward a big blank screen (x -1.8..1.8, z 1.6..3.6, y 7.9).
    mark: pos (0,-1.0,2.6) tgt (0,7.9,2.2) lens 18
"""
import math, random
import bpy
import sets
from sets import mat, cyl, sphere, world, sun, area, point, hexrgb

COBALT, ROSE, BUTTER, TAUPE, ICE = "#2F5DA8", "#D98B8B", "#F6E7B0", "#8C7B70", "#9BE7F0"


def box(loc, half, m, bevel=0.03, rot=(0, 0, 0)):
    return sets.box(loc, [2 * h for h in half], m, bevel, rot)


def plane(loc, half, m, rot=(0, 0, 0)):
    return sets.plane(loc, [2 * half[0], 2 * half[1]], m, rot)


def _coll(name):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c


def _to(coll, objs):
    for o in objs:
        for c in list(o.users_collection):
            c.objects.unlink(o)
        coll.objects.link(o)


def _emit(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = hexrgb(color); e.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
    return m


def _checker(name, c1, c2, scale=6.0, rough=0.35):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = rough
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ck = nt.nodes.new("ShaderNodeTexChecker")
    ck.inputs["Scale"].default_value = scale
    ck.inputs["Color1"].default_value = hexrgb(c1); ck.inputs["Color2"].default_value = hexrgb(c2)
    nt.links.new(tc.outputs["Object"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def _stripes(name, c1, c2, n=40.0):
    """Vertical wallpaper stripes (wave texture along x) with small dots feel."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.75
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"
    wv.inputs["Scale"].default_value = n; wv.inputs["Distortion"].default_value = 0.0
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.interpolation = "CONSTANT"
    rp.color_ramp.elements[0].color = hexrgb(c1); rp.color_ramp.elements[1].position = 0.62; rp.color_ramp.elements[1].color = hexrgb(c2)
    nt.links.new(wv.outputs["Fac"], rp.inputs["Fac"])
    nt.links.new(rp.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def _glass(name, color, alpha=0.25, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexrgb(color)
    b.inputs["Roughness"].default_value = 0.15
    b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = hexrgb(color); b.inputs["Emission Strength"].default_value = emit
    try:
        m.blend_method = "BLEND"
    except Exception:
        pass
    return m


def _layers(layer, fg):
    if layer == "bg":
        for o in fg:
            o.hide_render = True
    elif layer == "fg":
        keep = set(fg)
        for o in bpy.context.scene.objects:
            if o.type == "MESH" and o not in keep:
                o.visible_camera = False
        bpy.context.scene.render.film_transparent = True


def _split(variant):
    for suf in ("_bg", "_fg"):
        if variant.endswith(suf):
            return variant[:-3], suf[1:]
    return variant, None


def _room(w, d, h, m_floor, m_back, m_side, back_y, front_y=-6.0):
    plane((0, (back_y + front_y) / 2, 0), (w, (back_y - front_y) / 2), m_floor)
    box((0, back_y + 0.05, h / 2), (w, 0.05, h / 2), m_back, bevel=0.0)
    for sx in (-1, 1):
        box((sx * w, (back_y + front_y) / 2, h / 2), (0.05, (back_y - front_y) / 2, h / 2), m_side, bevel=0.0)
    box((0, (back_y + front_y) / 2, h + 0.05), (w, (back_y - front_y) / 2, 0.05), mat("ceil", "#F4EEE2", rough=0.9, noise=0.02), bevel=0.0)


def _window(x, y, z, hw, hh, sky_col, strength, frame_col="#FFFFFF"):
    box((x, y, z), (hw, 0.03, hh), _emit("sky_" + sky_col, sky_col, strength), bevel=0.0)
    m_f = mat("wframe" + frame_col, frame_col, rough=0.5, noise=0.02)
    for dz in (-hh, hh):
        box((x, y - 0.04, z + dz), (hw + 0.05, 0.05, 0.04), m_f, bevel=0.01)
    for dx in (-hw, 0, hw):
        box((x + dx, y - 0.04, z), (0.035, 0.05, hh + 0.04), m_f, bevel=0.01)
    box((x, y - 0.04, z), (hw, 0.05, 0.025), m_f, bevel=0.01)
    box((x, y - 0.14, z - hh - 0.06), (hw + 0.12, 0.14, 0.03), m_f, bevel=0.01)   # sill


def _clock(x, y, z, r=0.2, face="#FFFFFF", rim=COBALT):
    o = cyl((x, y, z), r, 0.05, mat("clockrim", rim, rough=0.4, noise=0.0), verts=40, rot=(math.pi / 2, 0, 0))
    cyl((x, y - 0.03, z), r * 0.85, 0.02, mat("clockface", face, rough=0.6, noise=0.0), verts=40, rot=(math.pi / 2, 0, 0))
    m_h = mat("hands", "#22181B", rough=0.5, noise=0.0)
    box((x, y - 0.05, z + r * 0.3), (0.012, 0.01, r * 0.3), m_h, bevel=0.0)
    box((x + r * 0.22, y - 0.05, z), (r * 0.22, 0.01, 0.012), m_h, bevel=0.0)
    return o


def _mug(x, y, z, col):
    cyl((x, y, z + 0.06), 0.045, 0.12, mat("mug" + col, col, rough=0.35, noise=0.0), verts=20)
    bpy.ops.mesh.primitive_torus_add(location=(x + 0.05, y, z + 0.065), major_radius=0.03, minor_radius=0.009, rotation=(math.pi / 2, 0, 0))
    sets.obj_from(bpy.context.active_object, mat("mug" + col, col, rough=0.35, noise=0.0))


def _plant(x, y, z, s=1.0):
    cyl((x, y, z + 0.12 * s), 0.12 * s, 0.24 * s, mat("pot", "#C2643F", rough=0.6, noise=0.1), verts=20, r2=0.09 * s)
    m_l = mat("leaf", "#5E9E6A", rough=0.6, noise=0.15)
    rnd = random.Random(int(x * 100 + y * 10))
    for i in range(7):
        a = i / 7 * math.tau
        sphere((x + 0.1 * s * math.cos(a), y + 0.1 * s * math.sin(a), z + (0.34 + rnd.uniform(0, 0.18)) * s), 0.1 * s, m_l, scale=(1, 1, 1.5))


# ---------------------------------------------------------------- kitchen (1950s, morning)
def set_kitchen(variant):
    v, layer = _split(variant)
    world("#FFE9C7", "#FFF4E0", 0.35)
    m_floor = _checker("kfloor", "#F4EEE2", COBALT, scale=7.0)
    m_wall = _stripes("kwall", ROSE, "#E7A9A4", n=28.0)
    m_side = mat("kside", "#E39E9A", rough=0.8, noise=0.04)
    _room(3.2, 6, 3.0, m_floor, m_wall, m_side, back_y=2.0)
    m_cup = mat("cupboard", BUTTER, rough=0.45, noise=0.03)
    m_top = mat("counter", "#F4F1EA", rough=0.3, noise=0.02)
    m_knob = mat("knob", "#C9A23A", rough=0.3, noise=0.0, metal=0.8)
    # base cabinets + counter along the back wall (left), wall cabinets above
    for i, x in enumerate((-2.6, -1.95, -1.3)):
        box((x, 1.7, 0.45), (0.31, 0.3, 0.45), m_cup, bevel=0.03)
        box((x, 1.39, 0.62), (0.05, 0.01, 0.015), m_knob, bevel=0.005)
        box((x, 1.75, 2.05), (0.31, 0.24, 0.36), m_cup, bevel=0.03)
        box((x, 1.5, 2.0), (0.05, 0.01, 0.015), m_knob, bevel=0.005)
    box((-1.95, 1.7, 0.92), (1.05, 0.33, 0.03), m_top, bevel=0.01)
    box((-1.95, 1.98, 1.2), (1.05, 0.02, 0.26), mat("tiles", "#F4F1EA", rough=0.3, noise=0.0, bricks=dict(scale=8, mortar=0.03, c2="#E9E4DA", mortar_c="#C9C2B8", w=0.5, h=0.5)), bevel=0.0)
    # rounded fridge (right)
    fr = box((2.45, 1.55, 0.95), (0.42, 0.38, 0.95), mat("fridge", "#F4F1EA", rough=0.25, noise=0.0), bevel=0.18)
    box((2.1, 1.16, 1.25), (0.025, 0.03, 0.18), mat("chrome", "#D8DCE0", rough=0.15, noise=0.0, metal=1.0), bevel=0.01)
    # window centre-right with morning sky
    _window(0.75, 1.98, 1.65, 0.62, 0.48, "#FFE2A8", 4.5)
    box((0.75, 1.9, 2.22), (0.8, 0.08, 0.06), mat("curtainrod", TAUPE, rough=0.5, noise=0.0), bevel=0.02)
    for sx in (-1, 1):
        box((0.75 + sx * 0.78, 1.88, 1.62), (0.13, 0.04, 0.62), mat("curtain", BUTTER, rough=0.8, noise=0.06), bevel=0.04)
    _plant(0.75, 1.82, 1.11, s=0.8)
    _clock(-0.35, 1.94, 2.35, r=0.2)
    # framed small picture
    box((1.85, 1.95, 2.15), (0.22, 0.02, 0.17), mat("frame", TAUPE, rough=0.5, noise=0.0), bevel=0.01)
    box((1.85, 1.93, 2.15), (0.17, 0.01, 0.12), mat("pic", "#9BC7D6", rough=0.8, noise=0.1), bevel=0.0)
    # back chairs (behind the people)
    m_ch = mat("chair", COBALT, rough=0.45, noise=0.03)
    m_chrome = mat("chrome", "#D8DCE0", rough=0.15, noise=0.0, metal=1.0)
    for x in (-1.25, 1.25):
        box((x, 0.55, 0.47), (0.22, 0.2, 0.05), m_ch, bevel=0.04)
        box((x, 0.73, 0.82), (0.22, 0.04, 0.22), m_ch, bevel=0.05)
        for dx in (-0.18, 0.18):
            cyl((x + dx, 0.55, 0.22), 0.015, 0.44, m_chrome, verts=10)
    # FG: table (taupe top, chrome legs) + mugs + sugar bowl
    n0 = set(bpy.data.objects.keys())
    box((0, -0.45, 0.74), (0.95, 0.5, 0.035), mat("tabletop", "#E7D7B8", rough=0.4, noise=0.05), bevel=0.03)
    box((0, -0.45, 0.70), (0.97, 0.52, 0.02), m_chrome, bevel=0.01)
    for dx in (-0.85, 0.85):
        for dy in (-0.85, -0.05):
            cyl((dx, dy, 0.35), 0.022, 0.7, m_chrome, verts=12)
    _mug(-0.45, -0.6, 0.775, COBALT); _mug(0.55, -0.35, 0.775, ROSE)
    sphere((0.1, -0.7, 0.83), 0.08, mat("sugar", "#F4F1EA", rough=0.3, noise=0.0), scale=(1, 1, 0.7))
    fg = [o for o in bpy.data.objects if o.name not in n0]
    _to(_coll("FG"), fg)
    sun((55, 0, 25), "#FFE2B8", 3.0, 3.0)
    area((0.75, 1.2, 1.7), (90, 0, 180), 1.6, "#FFE9C7", 160)
    area((0, -3.0, 2.8), (40, 0, 0), 4, "#FFF4E8", 380)
    area((-2.5, -1.0, 2.6), (60, 0, -60), 2, "#FFE7D2", 120)
    _layers(layer, fg)


# ---------------------------------------------------------------- office (day | dusk)
def set_office(variant):
    v, layer = _split(variant)
    dusk = v == "dusk"
    world("#2A3A66" if dusk else "#CFE3F7", "#F2B27A" if dusk else "#FFF4E0", 0.25 if dusk else 0.4)
    m_floor = mat("ofloor", "#A88866", rough=0.5, noise=0.18, scale=2.0,
                  bricks=dict(scale=3, mortar=0.004, c2="#9A7B5A", mortar_c="#6E5640", w=1.0, h=0.18))
    m_wall = mat("owall", COBALT, rough=0.8, noise=0.05)
    m_side = mat("oside", "#3A69B4", rough=0.8, noise=0.05)
    _room(3.0, 6, 3.0, m_floor, m_wall, m_side, back_y=2.2)
    box((0, 2.18, 0.5), (3.0, 0.04, 0.5), mat("wainscot", "#264C8C", rough=0.6, noise=0.04), bevel=0.0)
    box((0, 2.14, 1.0), (3.0, 0.03, 0.025), mat("rail", BUTTER, rough=0.4, noise=0.0), bevel=0.0)
    # window (left)
    _window(-1.45, 2.18, 1.75, 0.55, 0.6, "#F49A5C" if dusk else "#BFE6FF", 3.0 if dusk else 4.0, frame_col=BUTTER)
    # bookshelf (right)
    m_sh = mat("shelf", TAUPE, rough=0.5, noise=0.1)
    box((2.2, 1.95, 1.1), (0.55, 0.2, 1.1), m_sh, bevel=0.02)
    rnd = random.Random(36)
    book_cols = [ROSE, BUTTER, ICE, "#F4F1EA", "#5E9E6A", COBALT, "#C2643F"]
    for k, z in enumerate((0.25, 0.75, 1.25, 1.75)):
        box((2.2, 1.78, z - 0.2), (0.5, 0.02, 0.02), m_sh, bevel=0.0)
        x = 1.72
        while x < 2.65:
            bw = rnd.uniform(0.035, 0.06); bh = rnd.uniform(0.25, 0.36)
            box((x + bw, 1.9, z - 0.18 + bh / 2), (bw, 0.13, bh / 2), mat("book%d" % (int(x * 100) % 7), book_cols[int(x * 100) % 7], rough=0.6, noise=0.05), bevel=0.01)
            x += 2 * bw + 0.008
    # diplomas
    for x in (-0.2, 0.25):
        box((x, 2.14, 2.2), (0.17, 0.02, 0.13), mat("dframe", "#3A2A1E", rough=0.4, noise=0.0), bevel=0.01)
        box((x, 2.12, 2.2), (0.13, 0.01, 0.09), mat("dpaper", "#F4F1EA", rough=0.8, noise=0.02), bevel=0.0)
    # wall calendar (blank big page: the year is drawn in 2D)
    box((0.75, 2.15, 1.72), (0.3, 0.02, 0.38), mat("calpaper", "#FBF6EA", rough=0.85, noise=0.02), bevel=0.0)
    box((0.75, 2.13, 2.02), (0.3, 0.02, 0.08), mat("calhead", ROSE, rough=0.6, noise=0.0), bevel=0.0)
    m_grid = mat("calgrid", "#C9C2B8", rough=0.8, noise=0.0)
    for r in range(4):
        for c in range(5):
            box((0.53 + c * 0.11, 2.125, 1.45 + r * 0.1), (0.045, 0.004, 0.038), m_grid, bevel=0.0)
    _clock(-0.6, 2.14, 2.45, r=0.16, rim=BUTTER)
    # filing cabinet + plant (left)
    box((-2.35, 1.85, 0.62), (0.32, 0.3, 0.62), mat("cab", "#7E8C9A", rough=0.35, noise=0.02, metal=0.3), bevel=0.02)
    for z in (0.35, 0.8):
        box((-2.35, 1.54, z + 0.12), (0.08, 0.01, 0.015), mat("chrome", "#D8DCE0", rough=0.15, noise=0.0, metal=1.0), bevel=0.0)
    _plant(-2.35, 1.85, 1.24)
    # skeleton-free anatomy: a framed hand chart (generic)
    box((1.4, 2.14, 2.25), (0.18, 0.02, 0.22), mat("chartframe", TAUPE, rough=0.4, noise=0.0), bevel=0.01)
    box((1.4, 2.12, 2.25), (0.14, 0.01, 0.18), mat("chartpaper", ICE, rough=0.8, noise=0.02), bevel=0.0)
    # back chair for the doctor
    m_ch = mat("ochair", "#6E3A3A", rough=0.4, noise=0.05)
    box((0.0, 1.0, 0.95), (0.3, 0.06, 0.38), m_ch, bevel=0.08)
    # FG: desk with lamp, papers, phone
    n0 = set(bpy.data.objects.keys())
    m_desk = mat("desk", "#7A5A3A", rough=0.45, noise=0.12, scale=2.5)
    box((0, -0.25, 0.78), (1.05, 0.48, 0.04), m_desk, bevel=0.02)
    box((0, 0.2, 0.4), (1.0, 0.03, 0.36), m_desk, bevel=0.01)
    for sx in (-1, 1):
        box((sx * 0.8, -0.25, 0.4), (0.22, 0.45, 0.38), m_desk, bevel=0.02)
        for z in (0.2, 0.5):
            box((sx * 0.8, -0.71, z + 0.1), (0.07, 0.01, 0.012), mat("brass", "#C9A23A", rough=0.3, noise=0.0, metal=0.9), bevel=0.0)
    box((0.25, -0.35, 0.83), (0.2, 0.15, 0.008), mat("papers", "#FBF6EA", rough=0.9, noise=0.0), bevel=0.0, rot=(0, 0, 0.15))
    box((0.0, -0.2, 0.825), (0.32, 0.22, 0.006), mat("blotter", "#2F5F3A", rough=0.9, noise=0.05), bevel=0.0)
    # lamp
    m_lamp = mat("lampg", "#2F6B4A", rough=0.3, noise=0.0, metal=0.4)
    cyl((-0.7, -0.15, 0.84), 0.09, 0.03, mat("brass", "#C9A23A", rough=0.3, noise=0.0, metal=0.9), verts=20)
    cyl((-0.7, -0.15, 1.0), 0.012, 0.32, mat("brass", "#C9A23A", rough=0.3, noise=0.0, metal=0.9), verts=8)
    sh = cyl((-0.7, -0.22, 1.18), 0.15, 0.08, m_lamp, verts=24, rot=(math.radians(-10), 0, 0))
    if dusk:
        cyl((-0.7, -0.22, 1.135), 0.13, 0.01, _emit("bulb", "#FFE0A0", 8.0), verts=20)
    fg = [o for o in bpy.data.objects if o.name not in n0]
    _to(_coll("FG"), fg)
    if dusk:
        sun((80, 0, -50), "#FF9A5A", 1.6, 4.0)
        point((-0.7, -0.3, 1.05), "#FFC98A", 90, 0.15)
        area((0, -3.2, 2.7), (40, 0, 0), 4, "#FFD9B0", 140)
        area((-1.45, 1.4, 1.8), (90, 0, 180), 1.2, "#FFB07A", 120)
    else:
        sun((50, 0, -40), "#FFF4DA", 3.0, 3.0)
        area((-1.45, 1.4, 1.8), (90, 0, 180), 1.4, "#E6F4FF", 220)
        area((0, -3.2, 2.7), (40, 0, 0), 4, "#FFF6EA", 380)
    _layers(layer, fg)


# ---------------------------------------------------------------- X-ray reading room
def set_xray(variant):
    world("#1A2C55", "#22407A", 0.35)
    m_wall = mat("xwall", "#1E3C70", rough=0.8, noise=0.05)
    _room(3.0, 6, 3.0, mat("xfloor", "#2A3346", rough=0.4, noise=0.08), m_wall, mat("xside", "#22437A", rough=0.8, noise=0.05), back_y=2.2)
    # lightbox: metal frame + two glowing panels + clips
    box((0, 2.12, 1.45), (0.72, 0.07, 0.48), mat("lbframe", "#C9CED6", rough=0.3, noise=0.0, metal=0.6), bevel=0.03)
    for sx in (-1, 1):
        box((sx * 0.35, 2.04, 1.45), (0.32, 0.01, 0.42), _emit("lbglow", ICE, 3.2 if variant == "on" else 0.2), bevel=0.0)
        for dx in (-0.12, 0.12):
            box((sx * 0.35 + dx, 2.03, 1.88), (0.03, 0.015, 0.025), mat("clip", "#8A929C", rough=0.3, noise=0.0, metal=0.8), bevel=0.005)
    box((0, 2.0, 0.9), (0.72, 0.12, 0.025), mat("lbshelf", "#C9CED6", rough=0.3, noise=0.0, metal=0.6), bevel=0.01)
    # film envelopes on a side counter
    box((-1.9, 1.7, 0.45), (0.6, 0.4, 0.45), mat("xcounter", "#5A6E8A", rough=0.4, noise=0.03), bevel=0.02)
    for k in range(4):
        box((-1.9 + k * 0.05, 1.7, 0.93 + k * 0.012), (0.3, 0.22, 0.005), mat("env%d" % k, ("#E8D7A8", "#D8C79A")[k % 2], rough=0.9, noise=0.0), bevel=0.0, rot=(0, 0, 0.1 * k))
    box((2.2, 1.9, 1.4), (0.4, 0.25, 1.4), mat("xcab", "#3A4A66", rough=0.4, noise=0.03), bevel=0.02)
    point((0, 1.5, 1.45), ICE, 60, 0.5)
    area((0, -2.6, 2.8), (35, 0, 0), 3, "#8FAFE8", 260)
    area((-2.5, 0, 2.6), (60, 0, -90), 2, "#3A5A9A", 40)


# ---------------------------------------------------------------- MRI room
def set_mri(variant):
    world("#E6EEF8", "#F4F1EA", 0.4)
    _room(3.4, 6, 3.0, mat("mfloor", "#D8DCE0", rough=0.35, noise=0.03), mat("mwall", COBALT, rough=0.8, noise=0.04),
          mat("mside", "#E9EEF4", rough=0.8, noise=0.03), back_y=2.6)
    m_white = mat("mriwhite", "#F7F8FA", rough=0.25, noise=0.0)
    m_grey = mat("mrigrey", "#BFC6D0", rough=0.35, noise=0.0)
    # housing: big rounded box with a bore (boolean)
    hs = box((0, 0.9, 1.15), (1.15, 0.55, 1.15), m_white, bevel=0.3)
    cut = cyl((0, 0.9, 1.05), 0.42, 2.0, None, verts=48, rot=(math.pi / 2, 0, 0))
    mod = hs.modifiers.new("bore", "BOOLEAN"); mod.object = cut; mod.operation = "DIFFERENCE"
    cut.hide_render = True; cut.hide_viewport = True
    bpy.ops.mesh.primitive_torus_add(location=(0, 0.34, 1.05), major_radius=0.47, minor_radius=0.06, rotation=(math.pi / 2, 0, 0))
    sets.obj_from(bpy.context.active_object, mat("borering", ICE, rough=0.3, noise=0.0, emit=ICE, emit_strength=1.5))
    box((0, 0.36, 1.85), (0.5, 0.02, 0.09), m_grey, bevel=0.03)
    # patient table
    box((0, -0.6, 0.85), (0.32, 1.1, 0.05), mat("pad", "#3A69B4", rough=0.6, noise=0.02), bevel=0.04)
    box((0, -0.8, 0.42), (0.26, 0.6, 0.38), m_white, bevel=0.06)
    # hand coil (where the finger goes) at the table head
    bpy.ops.mesh.primitive_torus_add(location=(0.0, -1.45, 1.0), major_radius=0.12, minor_radius=0.035, rotation=(math.pi / 2, 0, 0))
    sets.obj_from(bpy.context.active_object, mat("coil", "#FFC93C", rough=0.3, noise=0.0))
    # control window on the side wall
    box((-3.35, -0.5, 1.6), (0.03, 0.9, 0.45), _emit("ctrl", "#BFE6FF", 1.2), bevel=0.0)
    box((2.6, 2.3, 1.0), (0.45, 0.25, 1.0), mat("mcab", "#E9EEF4", rough=0.4, noise=0.02), bevel=0.02)
    area((0, -1, 2.95), (0, 0, 0), 3, "#FFFFFF", 300)
    area((2.5, -3.5, 2.5), (55, 0, 35), 3, "#FFF4E8", 260)
    point((0, 0.9, 1.05), ICE, 25, 0.3)


# ---------------------------------------------------------------- joint cutaway (giant finger knuckle)
def _bone(z0, z1, r, m_bone, m_cart, head_up):
    """Shaft from z0 to z1 with a rounded joint end at z1 (head_up=True) or at z0."""
    cyl((0, 0, (z0 + z1) / 2), r * 0.78, abs(z1 - z0), m_bone, verts=40)
    zc = z1 if head_up else z0
    sphere((0, 0, zc), r, m_bone, scale=(1, 1, 0.75))
    sphere((0, 0, zc + (0.04 if head_up else -0.04)), r * 0.98, m_cart, scale=(1, 1, 0.62))


def set_joint(variant):
    world("#0B1530", "#1B2E5C", 0.6)
    plane((0, 8, 0), (30, 30), mat("jvoid", "#13224A", rough=1.0, noise=0.1, scale=0.6), rot=(math.pi / 2, 0, 0))
    gap = 0.55 if variant == "bubble" else 0.16
    m_bone = mat("bone", "#F2E6CC", rough=0.55, noise=0.12, scale=4)
    m_cart = mat("cart", "#BFE9F0", rough=0.2, noise=0.04)
    _bone(-4.2, -gap / 2 - 0.55, 1.05, m_bone, m_cart, head_up=True)        # lower bone, head at the top
    _bone(gap / 2 + 0.55, 4.2, 0.95, m_bone, m_cart, head_up=False)          # upper bone, base at the bottom
    # synovial fluid lens between the cartilage caps
    sphere((0, 0, 0), 1.0, _glass("fluid", ICE, 0.35, emit=0.15), scale=(1.05, 0.6, max(0.18, gap * 0.9)))
    # joint capsule: a translucent rose ring bulging round the gap (front half cut away so the inside shows)
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, 0), major_radius=1.12, minor_radius=0.42 + gap * 0.35, major_segments=64, minor_segments=24)
    cap = bpy.context.active_object
    cap.scale = (1, 1, 1.25 + gap)
    sets.obj_from(cap, _glass("capsule", ROSE, 0.55), smooth=True)
    cutter = box((0, -1.8, 0), (2.2, 1.8, 2.0), None, bevel=0.0)
    mod = cap.modifiers.new("open", "BOOLEAN"); mod.object = cutter; mod.operation = "DIFFERENCE"
    cutter.hide_render = True; cutter.hide_viewport = True
    # skin + flesh rim (back half shell, rose/peach) for scale
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=2.0, depth=9.0, location=(0, 0, 0))
    sk = bpy.context.active_object
    sets.obj_from(sk, mat("flesh", "#E9A38E", rough=0.6, noise=0.1), smooth=True)
    c2 = box((0, -2.2, 0), (2.4, 2.2, 5.0), None, bevel=0.0)
    m2 = sk.modifiers.new("open", "BOOLEAN"); m2.object = c2; m2.operation = "DIFFERENCE"
    c2.hide_render = True; c2.hide_viewport = True
    if variant == "bubble":
        sphere((0.05, -0.55, 0.0), 0.42, _glass("bubble", "#EFFFFF", 0.6, emit=1.2), scale=(1.3, 0.9, 0.62), sub=4)
        sphere((0.22, -0.95, 0.1), 0.08, _emit("bubhi", "#FFFFFF", 6.0))
        for k in range(5):
            a = k * 1.3
            sphere((0.75 * math.cos(a), -0.2, 0.18 * math.sin(a * 2)), 0.05 + 0.02 * (k % 2), _glass("mini", "#FFFFFF", 0.5, emit=0.4))
    area((0, -5, 3), (50, 0, 0), 4, "#FFF4E8", 900)
    area((3, -2, -1), (90, 0, 60), 3, "#9BE7F0", 300)
    area((-3, -2, 2), (70, 0, -60), 3, "#D98B8B", 200)


# ---------------------------------------------------------------- lecture hall (bigger studies)
def set_hall(variant):
    world("#F4F1EA", "#FFF4E0", 0.3)
    w = 4.5
    plane((0, 3, 0), (w, 6), mat("hfloor", "#7A5A3A", rough=0.5, noise=0.12, scale=2))
    box((0, 8.2, 2.5), (w, 0.05, 2.5), mat("hwall", COBALT, rough=0.8, noise=0.04), bevel=0.0)
    for sx in (-1, 1):
        box((sx * w, 3, 2.5), (0.05, 6, 2.5), mat("hside", "#D9C9A8", rough=0.8, noise=0.04), bevel=0.0)
        for k in range(3):
            box((sx * (w - 0.04), 1.0 + k * 2.4, 2.6), (0.02, 0.5, 0.7), _emit("hwin", "#FFF1D0", 2.2), bevel=0.0)
    box((0, 7.95, 2.6), (1.9, 0.03, 1.05), _emit("screen", "#F4F8FB", 1.2), bevel=0.0)
    box((0, 7.97, 2.6), (1.98, 0.02, 1.12), mat("sframe", "#22181B", rough=0.5, noise=0.0), bevel=0.0)
    box((0, 7.3, 0.55), (0.45, 0.3, 0.55), mat("lectern", TAUPE, rough=0.5, noise=0.08), bevel=0.03)
    # tiered rows of seats (rows rise toward the camera)
    m_seat = mat("hseat", ROSE, rough=0.6, noise=0.04)
    m_desk = mat("hdesk", "#B08A5E", rough=0.5, noise=0.08)
    for r in range(6):
        y = 5.6 - r * 1.05; z = r * 0.28
        box((0, y, z / 2), (w, 0.52, max(0.01, z / 2)), mat("tier", "#8C6E4E", rough=0.6, noise=0.1), bevel=0.0) if r else None
        box((0, y - 0.35, z + 0.72), (w * 0.86, 0.14, 0.03), m_desk, bevel=0.01)
        for k in range(-7, 8):
            x = k * 0.52
            box((x, y + 0.15, z + 0.45), (0.2, 0.18, 0.05), m_seat, bevel=0.04)
            box((x, y + 0.33, z + 0.75), (0.2, 0.04, 0.26), m_seat, bevel=0.05)
    area((0, 3, 4.9), (0, 0, 0), 6, "#FFF4E0", 600)
    area((0, -2, 3.5), (60, 0, 0), 4, "#FFF6EA", 250)


sets.BUILDERS.update({"kitchen": set_kitchen, "office": set_office, "xray": set_xray, "mri": set_mri, "joint": set_joint, "hall": set_hall})

"""A-040 Style R scenes (Blender), objects only: "This Candle Relights Itself Through Its Own Smoke".
/opt/c3d/bin/python -I scene.py <shots.json> <out_dir> [--w 540 --h 960 --samples 12 --step 3 --shots a,b --gpu --part 0/2 --mblur]
Our own set (look.md): a dark spruce plaster wall, a slate sill, a brass dish with an oxblood pillar candle. A long wooden match
(its hand stays out of frame) touches the white "smoke" ~5 cm above the wick and the flame runs down it to relight the wick
(Faraday: "two or three inches", sources.md). No people, brands, logos or religious context.

The smoke is a procedural volume (lib/style_r/sr_smoke.py): a thin rising ribbon whose parcels are tracked by their emission time,
so blow-out, ignition, the flame front running down and the burnt-out gap are exact functions of one event clock `tau` (seconds).
Each shot maps its own frames to tau (slow motion = slow tau), so the same physical event can be shown from several angles.
"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "..", "..", "lib", "style_r"), os.path.join(HERE, "..", "..", "lib")):
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)
import bpy
from mathutils import Vector
import sr_common as C, sr_props as P, sr_smoke as S
from sr_shot import key_obj, cam_move, ease

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]

SPRUCE, OXBLOOD, SMOKE, SAFFRON, BRASS = "#0F2A2B", "#6E1A26", "#F2EEE6", "#FFB347", "#A0763B"
FPS = 30
CB = 0.006                       # candle bottom (on the brass dish)
ZPOOL = 0.100                    # melt-pool surface
ZW = ZPOOL + 0.0095              # wick tip (smoke source, flame base)
R_C = 0.031                      # pillar radius

# one physical event per timeline (seconds): TB blow-out, TI ignition at height ZI above the wick tip,
# U flame-front speed down the vapour, V rise speed of the vapour, DU how far the flash also burns upwards
EV_A = dict(TB=-1.5, TI=0.10, ZI=0.055, U=0.5, V=0.17, DU=0.018, seed=1)
EV_B = dict(TB=0.20, TI=1.05, ZI=0.050, U=0.5, V=0.17, DU=0.016, seed=7)


def mats():
    return dict(
        wax=C.pbr("wax", OXBLOOD, 0.42, sss=0.5, sss_radius=(1.0, 0.25, 0.18), sss_scale=0.006, bump="noise", bscale=900, bstr=0.03,
                  cvar=0.06, cscale=40),
        pool=C.pbr("pool", "#4A0F18", 0.04, sss=0.3, sss_radius=(1.0, 0.25, 0.18), sss_scale=0.004, coat=0.6),
        brass=C.pbr("brass", BRASS, 0.30, metal=1.0, bump="noise", bscale=400, bstr=0.04, cvar=0.12, cscale=30, color2="#6E5026"),
        slate=C.pbr("slate", "#2A2F33", 0.62, bump="noise", bscale=120, bstr=0.10, cvar=0.18, cscale=9, color2="#1C2023"),
        wall=C.pbr("plaster", SPRUCE, 0.92, bump="noise", bscale=45, bstr=0.12, cvar=0.10, cscale=3),
        char=C.pbr("char", "#151110", 0.85),
        wood=C.pbr("matchwood", "#C9A877", 0.6, bump="noise", bscale=900, bstr=0.05, stretch=(1, 1, 12), cvar=0.15, cscale=60),
        head=C.pbr("matchhead", "#5A1E14", 0.55, bump="noise", bscale=2500, bstr=0.2),
    )


# ------------------------------------------------------------------ set

def annulus(name, r0, r1, z0, z1, mat, seg=96):
    verts, faces = [], []
    for k, zz in enumerate((z0, z1)):
        for r in (r1, r0):
            for i in range(seg):
                a = 2 * math.pi * i / seg; verts.append((r * math.cos(a), r * math.sin(a), zz))
    idx = lambda k, ri, i: k * 2 * seg + ri * seg + i % seg
    for i in range(seg):
        faces.append((idx(0, 0, i), idx(0, 0, i + 1), idx(1, 0, i + 1), idx(1, 0, i)))     # outer
        faces.append((idx(0, 1, i + 1), idx(0, 1, i), idx(1, 1, i), idx(1, 1, i + 1)))     # inner
        faces.append((idx(1, 0, i), idx(1, 0, i + 1), idx(1, 1, i + 1), idx(1, 1, i)))     # top
    o = C.mesh_obj(name, verts, faces, mat=mat, sharp=60)
    b = o.modifiers.new("bev", "BEVEL"); b.width = 0.0009; b.segments = 3; b.limit_method = "ANGLE"
    return o


def candle_set(wall_y=0.42):
    M = mats(); P.world("#06090A", 0.08)
    C.rbox("sill", (0.9, 0.5, 0.03), (0, 0.12, -0.015), mat=M["slate"], bevel=0.004)
    C.rbox("wall", (2.0, 0.04, 1.4), (0, wall_y, 0.6), mat=M["wall"], bevel=0.0)
    C.cyl("dish", 0.050, 0.004, (0, 0, 0.002), mat=M["brass"], verts=96, bevel=0.0012)
    annulus("dishlip", 0.047, 0.050, 0.0, 0.009, M["brass"])
    C.cyl("candle", R_C, ZPOOL - CB, (0, 0, (ZPOOL + CB) / 2), mat=M["wax"], verts=128, bevel=0.0015)
    annulus("rim", R_C - 0.0045, R_C, ZPOOL - 0.002, ZPOOL + 0.0022, M["wax"])
    C.cyl("pool", R_C - 0.0044, 0.0006, (0, 0, ZPOOL + 0.0002), mat=M["pool"], verts=96)
    # wick: slightly curled cotton, charred top
    pts = [(0.0, 0.0, ZPOOL - 0.001), (0.0001, 0, ZPOOL + 0.003), (0.0004, 0, ZPOOL + 0.006), (0.0011, 0, ZPOOL + 0.0085), (0.0018, 0, ZW)]
    C.tube("wick", pts, 0.00065, mat=M["char"], n=10)
    return M


def lights(flame_warm=True):
    def spot(nm, loc, tgt, energy, col, size_deg=30, blend=0.6, radius=0.02):
        d = bpy.data.lights.new(nm, "SPOT"); d.energy = energy; d.color = C.srgb(col)[:3]
        d.spot_size = math.radians(size_deg); d.spot_blend = blend; d.shadow_soft_size = radius
        o = bpy.data.objects.new(nm, d); C.link(o); o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        return o
    def aimed(nm, loc, tgt, size, col, en):
        o = C.area(nm, loc, (0, 0, 0), size, col, en)
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    # cool "window" back light that makes the smoke ribbon glow against the dark wall (forward scattering)
    spot("smokekey", (-0.34, 0.30, 0.36), (0.0, 0.0, 0.17), float(os.environ.get("TW_KEY", 160)), "#D6E4FF", 26, 0.7, 0.03)
    aimed("fill", (0.35, -0.40, 0.14), (0, 0, 0.10), 0.35, "#FFD8B4", 1.6)
    aimed("wallwash", (0.25, 0.05, 0.75), (0.05, 0.42, 0.25), 0.8, "#BFD6CF", 24)


# ------------------------------------------------------------------ flames

def flame_mat(name, hot=1.0):
    """Candle flame as an emissive VOLUME inside the teardrop (soft edges and glow come for free): thin blue base, a dim inner
    zone around the wick (where the wax turns to gas), a bright yellow-white luminous body with orange edges.
    Shape test on Generated coords: d = radial distance / teardrop radius at that height."""
    import sr_smoke as SS
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); b = SS.NB(nt)
    tc = b.N("ShaderNodeTexCoord"); gx, gy, gz = b.sep(tc.outputs["Generated"])
    x = b.mul(b.sub(gx, 0.5), 2.0); y = b.mul(b.sub(gy, 0.5), 2.0)
    z = b.clamp01(gz)
    up = b.pw(b.add(b.div(z, 0.28), 0.0001), 0.6)
    dn = b.pw(b.add(b.div(b.sub(1.0, z), 0.72), 0.0001), 1.35)
    rp = b.m("MAXIMUM", b.m("MINIMUM", up, dn), 0.02)
    d = b.div(b.m("SQRT", b.add(b.mul(x, x), b.mul(y, y))), rp)
    shape = b.ramp(d, 1.0, 0.30)
    lum = b.add(b.mul(b.ramp(z, 0.08, 0.40), 0.85), 0.15)
    lum = b.mul(lum, b.add(b.mul(b.ramp(z, 1.0, 0.70), 0.7), 0.3))
    core = b.mul(b.ramp(d, 0.62, 0.18), b.ramp(z, 0.42, 0.10))          # dim gas zone around the wick
    lum = b.mul(lum, b.sub(1.0, b.mul(core, 0.78)))
    base = b.mul(b.ramp(z, 0.16, 0.0), b.ramp(d, 0.45, 0.85))           # blue skirt at the very bottom
    hot_ = b.N("ShaderNodeMix"); hot_.data_type = "RGBA"
    b.L(b.pw(shape, 1.6), hot_.inputs["Factor"])
    hot_.inputs["A"].default_value = (1.0, 0.36, 0.05, 1); hot_.inputs["B"].default_value = (1.0, 0.80, 0.42, 1)
    blue = b.N("ShaderNodeMix"); blue.data_type = "RGBA"
    b.L(b.clamp01(b.mul(base, 1.4)), blue.inputs["Factor"]); b.L(hot_.outputs["Result"], blue.inputs["A"])
    blue.inputs["B"].default_value = (0.15, 0.32, 1.0, 1)
    em = b.N("ShaderNodeEmission"); b.L(blue.outputs["Result"], em.inputs["Color"])
    stren = b.mul(b.add(b.mul(shape, lum), b.mul(base, 0.35)), 4200.0 * hot)
    b.L(stren, em.inputs["Strength"])
    o = b.N("ShaderNodeOutputMaterial"); b.L(em.outputs[0], o.inputs["Volume"])
    return m


def teardrop(name, h=0.030, r=0.0050, mat=None, seg=48, rings=40):
    """Candle-flame solid of revolution, base at local z=0 (sits just below the wick tip)."""
    prof = []
    for i in range(rings + 1):
        t = i / rings
        if t < 0.28:
            rr = r * math.sin(0.5 * math.pi * (t / 0.28)) ** 0.75
        else:
            rr = r * ((1 - t) / 0.72) ** 1.35
        prof.append((max(rr, 1e-5), t * h))
    verts, faces = [(0, 0, 0)], []
    for (rr, z) in prof:
        for k in range(seg):
            a = 2 * math.pi * k / seg; verts.append((rr * math.cos(a), rr * math.sin(a), z))
    for i in range(seg):
        faces.append((0, 1 + (i + 1) % seg, 1 + i))
    for j in range(rings):
        for k in range(seg):
            a0 = 1 + j * seg + k; a1 = 1 + j * seg + (k + 1) % seg
            faces.append((a0, a1, a1 + seg, a0 + seg))
    return C.mesh_obj(name, verts, faces, mat=mat, sharp=180)


def flame_state(tau, ev):
    """Candle flame on the wick: returns (scale, lean, alive). Lit before the blow-out, a gust bends it out in 0.06 s,
    dark until the front reaches the wick, then it grows back in ~0.35 s."""
    TB, TW = ev["TB"], ev["TI"] + ev["ZI"] / ev["U"]
    if tau < TB - 0.06:
        return 1.0, 0.0, True
    if tau < TB:
        k = (tau - (TB - 0.06)) / 0.06
        return 1.0 - 0.85 * k, 0.9 * k, True
    if tau < TW:
        return 0.0, 0.0, False
    k = min(1.0, (tau - TW) / 0.35)
    return 0.35 + 0.65 * ease(k), 0.0, True


def candle_flame(n, taus, ev, M):
    fm = flame_mat("candleflame")
    fl = teardrop("flame", mat=fm)
    lamp = bpy.data.lights.new("flamelight", "POINT"); lamp.shadow_soft_size = 0.004; lamp.color = C.srgb("#FFB25C")[:3]
    lo = bpy.data.objects.new("flamelight", lamp); C.link(lo)
    emb = C.emission("ember", "#FF5A14", 0.0)
    node = emb.node_tree.nodes["Emission"].inputs["Strength"]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.00085, segments=16, ring_count=8, location=(0.0018, 0, ZW))
    tip = bpy.context.object; tip.data.materials.append(emb)
    rnd = random.Random(ev["seed"] + 11)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    for f in range(n + 1):
        tau = taus[min(f, len(taus) - 1)]
        sc, lean, alive = flame_state(tau, ev)
        fl_ = 0.035 * math.sin(tau * 23 + ph[0]) + 0.02 * math.sin(tau * 41 + ph[1])       # gentle flicker (event time, so slow-mo slows it)
        sw = 0.0006 * math.sin(tau * 9 + ph[2]) + 0.0003 * math.sin(tau * 17 + ph[3])
        s = max(sc, 0.0005)
        key_obj(fl, f, loc=(0.0016 + sw + 0.004 * lean, 0, ZW - 0.0035 * s), rot=(0, 0.9 * lean, 0),
                scale=(s * (1 - 0.3 * lean), s * (1 - 0.3 * lean), s * (1 + fl_) * (1 - 0.35 * lean)))
        lamp.energy = 0.55 * sc * (1 + fl_); lamp.keyframe_insert("energy", frame=f)
        key_obj(lo, f, loc=(0.0016, 0, ZW + 0.011 * s))
        # ember on the charred wick tip after the blow-out: bright, fading over ~2 s
        TB = ev["TB"]
        e = 0.0 if tau < TB else 9.0 * math.exp(-(tau - TB) / 1.6) * (0.85 + 0.15 * math.sin(tau * 13))
        node.default_value = e if not alive or sc < 0.02 else 1.5
        node.keyframe_insert("default_value", frame=f)
    C.set_interp(fl)
    return fl


def match(n, head_path, taus, ev, length=0.11, angle=(-0.55, 0.0), lit=True):
    """Wooden match, head first; the stick runs up and away (hand off frame). head_path(f) -> head location.
    angle = (elevation, azimuth) of the stick direction from the head to its tail (radians)."""
    M = mats()
    root = C.empty("matchroot")
    d = Vector((math.cos(angle[0]) * math.cos(angle[1]), math.cos(angle[0]) * math.sin(angle[1]), math.sin(angle[0])))   # head -> tail
    rot = Vector((0, 0, 1)).rotation_difference(d).to_euler()
    stick = C.rbox("stick", (0.0023, 0.0023, length), (0, 0, 0), mat=M["wood"], bevel=0.0003)
    stick.parent = root; stick.rotation_euler = rot; stick.location = d * (length / 2 + 0.002)
    chr_ = C.rbox("charred", (0.0024, 0.0024, 0.007), (0, 0, 0), mat=M["char"], bevel=0.0003)
    chr_.parent = root; chr_.rotation_euler = rot; chr_.location = d * 0.0045
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0024, segments=24, ring_count=12, location=(0, 0, 0))
    hd = bpy.context.object; hd.data.materials.append(M["char"]); hd.scale = (1, 1, 1.25); hd.parent = root
    if lit:
        fm = flame_mat("matchflame", hot=0.9)
        mf = teardrop("matchflame", h=0.026, r=0.0058, mat=fm)
        mf.parent = root; mf.location = (0, 0, -0.0035)
        lamp = bpy.data.lights.new("matchlight", "POINT"); lamp.energy = 0.5; lamp.shadow_soft_size = 0.004; lamp.color = C.srgb("#FFB25C")[:3]
        lo = bpy.data.objects.new("matchlight", lamp); C.link(lo); lo.parent = root; lo.location = (0, 0, 0.008)
        rnd = random.Random(5)
        for f in range(n + 1):
            tau = taus[min(f, len(taus) - 1)]
            fl_ = 0.05 * math.sin(tau * 29 + 1.3) + 0.03 * math.sin(tau * 47)
            key_obj(mf, f, scale=(1, 1, 1 + fl_))
    for f in range(n + 1):
        key_obj(root, f, loc=head_path(f))
    C.set_interp(root)
    return root


# ------------------------------------------------------------------ shots

def tau_map(points, n):
    """points [(shot_seconds, tau)] -> per-frame tau list (piecewise linear)."""
    out = []
    for f in range(n + 1):
        t = f / FPS
        if t <= points[0][0]:
            out.append(points[0][1]); continue
        for (t0, a), (t1, b) in zip(points, points[1:]):
            if t0 <= t <= t1:
                out.append(a + (b - a) * (t - t0) / (t1 - t0)); break
        else:
            t0, a = points[-2]; t1, b = points[-1]
            out.append(b + (b - a) / (t1 - t0) * (t - t1))
    return out


def head_A(tau):
    """Match head path for event A: glides in from the right, its flame meets the vapour ~5.5 cm above the wick at TI,
    holds, then drifts away up-right."""
    TI, ZI = EV_A["TI"], EV_A["ZI"]
    p0, p1, p2 = Vector((0.085, -0.008, ZW + ZI + 0.030)), Vector((0.0065, -0.002, ZW + ZI - 0.004)), Vector((0.030, -0.004, ZW + ZI + 0.012))
    if tau < TI:
        k = ease(min(1.0, max(0.0, (tau - (TI - 0.40)) / 0.40)))
        k = 1 - (1 - k) ** 2
        return p0.lerp(p1, k)
    k = ease(min(1.0, max(0.0, (tau - TI - 0.12) / 0.6)))
    return p1.lerp(p2, k)


def head_B(tau):
    """Match for event B (side angle): comes down from the upper left."""
    TI, ZI = EV_B["TI"], EV_B["ZI"]
    p0, p1, p2 = Vector((-0.045, -0.010, ZW + ZI + 0.030)), Vector((-0.0062, -0.002, ZW + ZI - 0.004)), Vector((-0.028, -0.006, ZW + ZI + 0.016))
    if tau < TI:
        k = ease(min(1.0, max(0.0, (tau - (TI - 0.45)) / 0.45)))
        return p0.lerp(p1, k)
    k = ease(min(1.0, max(0.0, (tau - TI - 0.10) / 0.5)))
    return p1.lerp(p2, k)


def event_scene(n, taus, ev, head, match_angle, length=0.11):
    M = candle_set(); lights()
    S.smoke(n, taus, ev, origin=(0.0018, 0, ZW), color=SMOKE, dens=float(os.environ.get("TW_DENS", 900)))
    candle_flame(n, taus, ev, M)
    match(n, lambda f: head(taus[min(f, len(taus) - 1)]), taus, ev, length=length, angle=match_angle)


HOOK_CAM = ((0.010, -0.315, 0.183), (0.004, 0.0, 0.186), 80)


def hook_jump(sh, cam, n):
    """Frame 0: candle already out, white ribbon rising, the lit match gliding in. At 0.4 s it touches the vapour, the flame
    runs down the ribbon and the wick lights at ~0.85 s (0.25x slow motion). Slow push-in."""
    taus = tau_map([(0, 0.0), (2.0, 0.5)], n)
    event_scene(n, taus, EV_A, head_A, (0.62, 0.15))
    cam_move(cam, n, HOOK_CAM, ((0.008, -0.300, 0.176), (0.003, 0.0, 0.178), 84), focus=(0.0, 0.0, ZW + 0.04), fstop=7.0)


def slowmo_macro(sh, cam, n):
    """1/25 slow motion macro: the flame front crawls down the vapour ribbon, the camera tilts down with it to the wick."""
    taus = tau_map([(0, 0.088), (4.0, 0.248)], n)
    event_scene(n, taus, EV_A, head_A, (0.62, 0.15))
    zi = ZW + EV_A["ZI"]
    cam_move(cam, n, ((0.040, -0.140, zi + 0.004), (0.002, 0.0, zi - 0.006), 100), ((0.030, -0.150, ZW + 0.016), (0.002, 0.0, ZW + 0.010), 100),
             focus=(0.001, 0.0, (zi + ZW) / 2), fstop=8.0)


def wick_macro(sh, cam, n):
    """'...it's burning wax gas.': the relit flame up close: shiny melt pool, the dim zone around the wick where the
    wax turns to gas, the bright body above it."""
    taus = tau_map([(0, 1.5), (3.5, 3.25)], n)
    M = candle_set(); lights()
    candle_flame(n, taus, EV_A, M)
    cam_move(cam, n, ((-0.030, -0.092, ZW + 0.004), (0.001, 0.0, ZW + 0.011), 100), ((-0.022, -0.084, ZW + 0.006), (0.001, 0.0, ZW + 0.011), 100),
             focus=(0.0016, 0.0, ZW + 0.006), fstop=9.0)


def side_repeat(sh, cam, n):
    """Another angle, low from the left: the lit candle is blown out by a gust, the ribbon rises, the match comes down
    from the upper left and the fire jumps down again (slowed only during the jump)."""
    taus = tau_map([(0, 0.0), (0.5, 0.35), (1.6, 0.98), (2.2, 1.10), (3.0, 1.50)], n)
    event_scene(n, taus, EV_B, head_B, (1.05, math.pi - 0.25), length=0.22)
    cam_move(cam, n, ((-0.150, -0.235, 0.085), (0.0, 0.0, 0.150), 56), ((-0.135, -0.220, 0.090), (0.0, 0.0, 0.152), 58),
             focus=(0.0, 0.0, 0.14), fstop=6.0)


def loop_top(sh, cam, n):
    """Loop: hook framing, the candle burning; a gust blows it out, the ribbon rises fast and the match glides in,
    ending exactly one frame before the hook's frame 0."""
    last = (n - 1) / FPS
    taus = tau_map([(0, -1.75), (0.25, -1.60), (last, -0.25 / FPS)], n)
    event_scene(n, taus, EV_A, head_A, (0.62, 0.15))
    cam_move(cam, n, HOOK_CAM, None, focus=(0.0, 0.0, ZW + 0.04), fstop=7.0)


SHOTS = {f.__name__: f for f in (hook_jump, slowmo_macro, wick_macro, side_repeat, loop_top)}


if __name__ == "__main__":
    from sr_shot import run
    run(SHOTS, argv)

"""A-037 Style R scenes (Blender), objects only: "Why is this magnet falling so slowly?" (magnet in a copper pipe, Lenz's law).
/opt/c3d/bin/python -I scene.py <shots.json> <out_dir> [--w 540 --h 960 --samples 12 --step 3 --shots a,b --gpu --part 0/2 --mblur]
Our own set (look.md): a night workbench (walnut-black wood, graphite wall), two short copper pipes in a wooden stand (non-magnetic,
like real lab demos), shown as a clean cutaway (back half only) so the inside is visible. Left pipe: a nickel-plated disc magnet that
glides down; right pipe: a brass coin that drops straight through. Eddy currents drawn as electric-blue rings in the copper wall.
No people, brands or logos. Facts in sources.md (magnet terminal speed ~6 cm/s in a demo tube; a non-magnetic object falls freely).
"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "..", "..", "lib", "style_r"), os.path.join(HERE, "..", "..", "lib")):
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)
import bpy
from mathutils import Vector
import sr_common as C, sr_props as P
from sr_shot import key_obj, cam_move, W_, ease

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]

COPPER, GRAPHITE, MIST, BLUE, NICKEL = "#B87333", "#2B2D31", "#E9EEF2", "#1E90FF", "#7A8B99"
FPS = 30
R_OUT, R_IN = 0.0285, 0.0250          # copper pipe (cutaway), short and fat so the magnet reads in a vertical frame
Z0, PH = 0.06, 0.40                   # pipe bottom (raised on the stand) and length
XM, XC = -0.055, 0.055                # magnet pipe (left), coin pipe (right)
MR, MH = 0.0222, 0.030                # disc magnet radius / height
V_MAG = 0.035                         # magnet glide speed, m/s (thick-walled copper; demo tubes report ~6 cm/s or slower)
G = 9.81


def mats():
    return dict(
        copper=C.pbr("copper", COPPER, 0.22, metal=1.0, bump="noise", bscale=260, bstr=0.04, cvar=0.10, cscale=6.0, color2="#9A5A2A"),
        cut=C.pbr("coppercut", "#D08A4C", 0.14, metal=1.0),
        nickel=C.pbr("nickel", "#C3C9CF", 0.16, metal=1.0, bump="noise", bscale=500, bstr=0.02),
        brass=C.pbr("brass", "#C9A548", 0.28, metal=1.0, bump="noise", bscale=300, bstr=0.05),
        walnut=C.pbr("walnut", "#3A3430", 0.5, bump="noise", bscale=60, bstr=0.12, cvar=0.2, cscale=3.0, color2="#1A130E", stretch=(1, 14, 1)),
        oak=C.pbr("stand", "#2B2420", 0.45, bump="noise", bscale=60, bstr=0.12, cvar=0.18, cscale=3.0, color2="#1C1714", stretch=(1, 10, 1)),
        wall=C.pbr("wall", GRAPHITE, 0.9, bump="noise", bscale=200, bstr=0.06, cvar=0.06),
    )


def cut_tube(name, x, mat_curve, mat_cut, z0=Z0, h=PH, a0=0.0, a1=math.pi, seg=48, full=False):
    """Back half of a pipe (angles a0..a1, y >= 0 faces away from the camera) with machined cut faces and end rings."""
    verts, faces = [], []
    n = seg + 1
    for k, (zz) in enumerate((z0, z0 + h)):
        for r in (R_OUT, R_IN):
            for i in range(n):
                a = a0 + (a1 - a0) * i / seg
                verts.append((x + r * math.cos(a), r * math.sin(a), zz))
    idx = lambda k, ri, i: k * 2 * n + ri * n + i
    curve, cut = [], []
    for i in range(seg):
        curve.append((idx(0, 0, i), idx(0, 0, i + 1), idx(1, 0, i + 1), idx(1, 0, i)))         # outer
        curve.append((idx(0, 1, i + 1), idx(0, 1, i), idx(1, 1, i), idx(1, 1, i + 1)))         # inner
        cut.append((idx(1, 0, i), idx(1, 0, i + 1), idx(1, 1, i + 1), idx(1, 1, i)))           # top ring
        cut.append((idx(0, 0, i + 1), idx(0, 0, i), idx(0, 1, i), idx(0, 1, i + 1)))           # bottom ring
    if not full:
        cut.append((idx(0, 1, 0), idx(0, 0, 0), idx(1, 0, 0), idx(1, 1, 0)))                   # section faces
        cut.append((idx(0, 0, seg), idx(0, 1, seg), idx(1, 1, seg), idx(1, 0, seg)))
    o = C.mesh_obj(name, verts, curve + cut, mat=mat_curve, sharp=50)
    o.data.materials.append(mat_cut)
    for p in o.data.polygons[len(curve):]:
        p.material_index = 1
    return o


def magnet(loc):
    M = mats()
    o = C.cyl("magnet", MR, MH, loc, mat=M["nickel"], verts=64, bevel=0.0016)
    return o


def coin(loc):
    M = mats()
    return C.cyl("coin", 0.0145, 0.0022, loc, mat=M["brass"], verts=48, bevel=0.0005)


def bench(stand=True, full=False):
    """Night workbench: walnut top, graphite wall, wooden stand with two clamp blocks (non-magnetic) holding the pipes."""
    M = mats(); P.world("#0B0C0F", 0.12)
    C.rbox("top", (2.0, 1.2, 0.04), (0, 0.2, -0.02), mat=M["walnut"], bevel=0.0)
    C.rbox("wall", (3.0, 0.05, 2.0), (0, 0.55, 0.9), mat=M["wall"], bevel=0.0)
    if stand:
        C.rbox("base", (0.30, 0.12, 0.018), (0, 0.02, 0.009), mat=M["oak"], bevel=0.003)
        C.rbox("upright", (0.30, 0.02, 0.50), (0, 0.075, 0.25), mat=M["oak"], bevel=0.003)
        for zc in (0.13, 0.40):
            C.rbox("clamp", (0.26, 0.012, 0.022), (0, R_OUT + 0.012, zc), mat=M["oak"], bevel=0.002)
        for x in (XM, XC):
            if full:
                cut_tube(f"pipe{x}", x, M["copper"], M["cut"], a1=2 * math.pi, seg=96, full=True)
            else:
                cut_tube(f"pipe{x}", x, M["copper"], M["cut"])
    # light: soft warm key from front-left, cool rim from back-right, a dim warm practical glow on the wall
    def aimed(nm, loc, tgt, size, col, en):
        o = C.area(nm, loc, (0, 0, 0), size, col, en)
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    aimed("key", (-0.45, -0.55, 0.65), (0, 0, 0.25), 0.5, "#FFE9D2", 60)
    aimed("fill", (0.6, -0.5, 0.25), (0, 0, 0.22), 0.6, "#D9E4F0", 7)
    aimed("rim", (0.35, 0.40, 0.75), (0, 0, 0.30), 0.3, "#CFE2FF", 45)
    aimed("wallglow", (0.0, 0.0, 1.0), (0.0, 0.55, 0.45), 1.0, "#C9D6E6", 10)


def ring_set(name, x, zc_fn, n, t_on, strength=6.0, count=10, spin=1, r=R_IN + 0.0018, seed=1):
    """An eddy-current loop: a faint glowing ring + `count` bright sparks running around it (keys every frame).
    zc_fn(f) -> ring height (follows the magnet); spin = +1/-1 (opposite above/below the magnet, like real eddy currents)."""
    em = C.emission(name + "_e", BLUE, 0.0)
    node = em.node_tree.nodes["Emission"].inputs["Strength"]
    for f, s in ((0, 0.0), (max(0, t_on - 1), 0.0), (t_on + 8, strength * 0.35), (n, strength * 0.35)):
        node.default_value = s; node.keyframe_insert("default_value", frame=f)
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.0009, major_segments=96, minor_segments=8, location=(x, 0, zc_fn(0)))
    ring = bpy.context.object; ring.name = name; ring.data.materials.append(em)
    spk = C.emission(name + "_s", "#9FD3FF", 0.0)
    ns = spk.node_tree.nodes["Emission"].inputs["Strength"]
    for f, s in ((0, 0.0), (max(0, t_on - 1), 0.0), (t_on + 6, strength * 3), (n, strength * 3)):
        ns.default_value = s; ns.keyframe_insert("default_value", frame=f)
    rnd = random.Random(seed); sparks = []
    for i in range(count):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0019, segments=12, ring_count=6)
        sp = bpy.context.object; sp.data.materials.append(spk); sparks.append((sp, i / count * 2 * math.pi + rnd.uniform(-0.2, 0.2)))
    for f in range(0, n + 1):
        vis = 1.0 if f >= t_on - 1 else 0.0
        zc = zc_fn(f); key_obj(ring, f, loc=(x, 0, zc), scale=max(vis, 0.001))
        for sp, ph in sparks:
            a = ph + spin * f * 0.35
            key_obj(sp, f, loc=(x + r * math.cos(a), r * math.sin(a), zc), scale=max(vis, 0.001))
    return ring


def mag_z(f, z_start, f_go=0):
    """Magnet bottom height: short ease-in, then the steady slow glide (terminal speed)."""
    t = max(0.0, (f - f_go) / FPS)
    acc = 0.12                                    # ~0.12 s to reach terminal speed
    d = V_MAG * (t - acc / 2) if t > acc else V_MAG * t * t / (2 * acc)
    return z_start - d


TOP = Z0 + PH - MH / 2 - 0.006                   # magnet centre: both objects start just inside the pipe mouths
COIN_REST = 0.018 + 0.0011                       # coin centre lying on the stand base
MAG_REST = 0.018 + MH / 2


def hook_scene(n, frozen=False):
    bench()
    m = magnet((XM, 0, TOP)); c = coin((XC, 0, TOP + 0.012))
    fall = Z0 + PH - 0.018                       # coin free-falls from the top to the stand base (~0.29 s)
    t_land = math.sqrt(2 * (TOP + 0.012 - COIN_REST) / G)
    for f in range(0, n + 1):
        if frozen:
            key_obj(m, f, loc=(XM, 0, TOP)); key_obj(c, f, loc=(XC, 0, TOP + 0.012), rot=(math.radians(72), 0, 0)); continue
        key_obj(m, f, loc=(XM, 0, mag_z(f, TOP)))
        t = f / FPS
        if t < t_land:
            z = TOP + 0.012 - 0.5 * G * t * t; rot = (math.radians(72 - 30 * t / t_land), math.radians(10 * t / t_land), 0)
        else:                                     # lands, one small bounce, settles flat on the base (rotation stays 0: it rings out)
            u = t - t_land; z = COIN_REST + max(0.0, 0.012 * math.sin(min(u, 0.1) / 0.1 * math.pi)) * (1 if u < 0.1 else 0)
            rot = (0, 0, 0)
        key_obj(c, f, loc=(XC, 0, z), rot=rot)
    C.set_interp(m); C.set_interp(c)
    return m, c


def hook_drop(sh, cam, n):
    """'Why is this magnet falling so slowly?': both released at frame 0; the coin crashes through in ~0.3 s, the magnet glides.
    Slow push-in that follows the magnet."""
    m, c = hook_scene(n)
    cam_move(cam, n, ((0.0, -0.55, 0.30), (0.0, 0.0, 0.30), 50), ((-0.035, -0.40, 0.34), (-0.045, 0.0, 0.33), 50),
             focus=(XM, 0.0, 0.36), fstop=8.0)


def loop_top(sh, cam, n):
    """Loop frame: exactly the hook's first frame (both objects held at the pipe mouths), so the Short loops seamlessly."""
    hook_scene(n, frozen=True)
    cam_move(cam, n, ((0.0, -0.55, 0.30), (0.0, 0.0, 0.30), 50), None, focus=(XM, 0.0, 0.36), fstop=8.0)


def inside_fall(sh, cam, n):
    """'As it drops,': looking straight down the left pipe from above; the magnet sinks away into the glowing copper bore."""
    bench(full=True)
    z0 = TOP - 0.06
    m = magnet((XM, 0, z0))
    for f in range(0, n + 1):
        key_obj(m, f, loc=(XM, 0, z0 - V_MAG * f / FPS * 1.6))
    C.set_interp(m)
    lamp = bpy.data.lights.new("bore", "POINT"); lamp.energy = 0.5; lamp.color = C.srgb("#FFE2C2")[:3]; lamp.shadow_soft_size = 0.01
    lo = bpy.data.objects.new("bore", lamp); bpy.context.scene.collection.objects.link(lo); lo.location = (XM - 0.01, -0.004, Z0 + PH + 0.03)
    top = Z0 + PH
    cam_move(cam, n, ((XM + 0.002, -0.035, top + 0.15), (XM, 0.0, top - 0.10), 35), ((XM + 0.002, -0.028, top + 0.11), (XM, 0.0, top - 0.12), 35),
             focus=(XM, 0, z0 - 0.02), fstop=6.0)


def eddy_macro(sh, cam, n):
    """'it makes electric currents swirl in the copper...': macro of the cutaway; blue current loops light up in the copper
    wall just above and below the magnet, running in opposite directions, and follow it down."""
    bench()
    z0 = 0.30
    m = magnet((XM, 0, z0))
    zf = lambda f: z0 - V_MAG * f / FPS
    for f in range(0, n + 1):
        key_obj(m, f, loc=(XM, 0, zf(f)))
    C.set_interp(m)
    on = W_(sh, "currents", 0.5)
    for k, (dz, spin) in enumerate(((MH / 2 + 0.010, 1), (MH / 2 + 0.022, 1), (-MH / 2 - 0.010, -1), (-MH / 2 - 0.022, -1))):
        ring_set(f"ring{k}", XM, (lambda f, dz=dz: zf(f) + dz), n, on + (k % 2) * 4, spin=spin, seed=k + 1)
    e = zf(n)
    cam_move(cam, n, ((XM - 0.035, -0.20, z0 + 0.03), (XM, 0.0, z0 + 0.004), 60), ((XM + 0.035, -0.18, e + 0.02), (XM, 0.0, e - 0.002), 62),
             focus=(XM, 0.0, (z0 + e) / 2), fstop=5.0)


def push_back(sh, cam, n):
    """'and they push back.': the loops flare, a glowing up-arrow under the magnet pushes against it; the magnet barely creeps."""
    bench()
    z0 = 0.22
    m = magnet((XM, 0, z0))
    zf = lambda f: z0 - V_MAG * f / FPS
    for f in range(0, n + 1):
        key_obj(m, f, loc=(XM, 0, zf(f)))
    C.set_interp(m)
    for k, (dz, spin) in enumerate(((MH / 2 + 0.010, 1), (MH / 2 + 0.022, 1), (-MH / 2 - 0.010, -1), (-MH / 2 - 0.022, -1))):
        ring_set(f"ring{k}", XM, (lambda f, dz=dz: zf(f) + dz), n, 0, strength=10.0, spin=spin, seed=k + 3)
    gm = C.ghost("arrow", BLUE, glow=4.0, core=0.15, power=1.5)
    shaft = C.cyl("shaft", 0.0045, 0.05, (XM, 0, z0 - 0.075), mat=gm, verts=24)
    bpy.ops.mesh.primitive_cone_add(radius1=0.011, radius2=0.0, depth=0.018, vertices=32, location=(XM, 0, z0 - 0.016))
    head = bpy.context.object; head.data.materials.append(gm)
    fp = W_(sh, "push", 0.2)
    for o in (shaft, head):
        base = o.location.copy()
        for f in range(0, n + 1):
            u = ease(min(1.0, max(0.0, (f - fp + 4) / 8.0)))
            key_obj(o, f, loc=(XM, 0, base.z - V_MAG * f / FPS - 0.03 * (1 - u)), scale=(1, 1, max(0.001, u)))
    cam_move(cam, n, ((XM + 0.05, -0.24, z0 + 0.0), (XM, 0.0, z0 - 0.02), 50), ((XM + 0.02, -0.21, z0 - 0.01), (XM, 0.0, z0 - 0.025), 52),
             focus=(XM, 0.0, z0 - 0.02), fstop=5.0)


def exit_drop(sh, cam, n):
    """'Like an invisible brake.': the magnet finally slides out of the bottom of the pipe, drops the last few cm onto the stand
    with a clack (the coin is already lying under the other pipe)."""
    bench()
    fb = W_(sh, "brake", 1.0)
    z_out = Z0 - MH * 0.35                            # magnet centre where it leaves the copper -> free fall
    zs = z_out + V_MAG * max(1, fb - 4) / FPS         # so it lands on 'brake'
    m = magnet((XM, 0, zs))
    c = coin((XC, 0, COIN_REST))
    f_out = int((zs - z_out) / V_MAG * FPS)
    for f in range(0, n + 1):
        if f <= f_out:
            z = zs - V_MAG * f / FPS
        else:
            t = (f - f_out) / FPS
            z = max(MAG_REST, z_out - 0.5 * G * t * t - V_MAG * t)
        key_obj(m, f, loc=(XM, 0, z))
    C.set_interp(m)
    cam_move(cam, n, ((-0.01, -0.36, 0.09), (-0.02, 0.0, 0.07), 50), ((-0.02, -0.33, 0.08), (-0.025, 0.0, 0.065), 50),
             focus=(XM, 0.0, 0.06), fstop=6.0)


SHOTS = {f.__name__: f for f in (hook_drop, inside_fall, eddy_macro, push_back, exit_drop, loop_top)}


if __name__ == "__main__":
    from sr_shot import run
    run(SHOTS, argv)

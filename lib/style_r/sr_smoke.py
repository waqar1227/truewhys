"""Procedural candle "smoke" (wax-vapour ribbon) + a flame front that runs down it, for Style R (Blender Cycles, GPU-friendly,
no simulation bake). First used by A-040 (candle relights through its own smoke); reusable for any thin rising plume
(blown-out candle, incense-free steam wisp, match smoke) by changing the event dict.

Model (all metres / seconds, object space = origin at the source, z up):
  every vapour parcel is labelled by its emission time te = T - z / V (it rises at speed V), so
  - smoke exists where te > TB (emitted after the blow-out)
  - after ignition at time TI and height ZI, the front runs down at speed U (ZF = ZI - U (T - TI)) and burns every parcel below
    it on the way; a short flash also burns DU upwards; parcels emitted before TCUT = TI - (ZI + DU) / V survive above the gap.
  - the ribbon wanders more and widens with height (laminar near the source, wavy higher up), domain-warped by advected noise.
Per-frame inputs are keyed Value nodes (T, ZF, TCUT, FL, ZU, FU), so any time map (slow motion) works.
smoke(n, taus, ev, origin, color) builds the volume + the moving front light; ev = dict(TB, TI, ZI, U, V, DU, seed).
"""
import math
import bpy
import sr_common as C

DOM = (0.045, 0.26)        # half-width, height of the volume box


class NB:
    """Tiny node-expression builder for shader math."""
    def __init__(s, nt):
        s.nt, s.N, s.L = nt, nt.nodes.new, nt.links.new

    def _in(s, sock, v):
        if isinstance(v, (int, float)):
            sock.default_value = v
        else:
            s.L(v, sock)

    def m(s, op, a, b=None, c=None):
        n = s.N("ShaderNodeMath"); n.operation = op
        s._in(n.inputs[0], a)
        if b is not None: s._in(n.inputs[1], b)
        if c is not None: s._in(n.inputs[2], c)
        return n.outputs[0]

    def add(s, a, b): return s.m("ADD", a, b)
    def sub(s, a, b): return s.m("SUBTRACT", a, b)
    def mul(s, a, b): return s.m("MULTIPLY", a, b)
    def div(s, a, b): return s.m("DIVIDE", a, b)
    def pw(s, a, b): return s.m("POWER", a, b)

    def clamp01(s, a):
        n = s.N("ShaderNodeClamp"); s._in(n.inputs["Value"], a); return n.outputs[0]

    def ramp(s, x, a, b):
        """smooth 0..1 as x goes a -> b (works for a > b too)."""
        n = s.N("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"; n.clamp = True
        s._in(n.inputs["Value"], x); n.inputs["From Min"].default_value = a; n.inputs["From Max"].default_value = b
        return n.outputs["Result"]

    def gauss(s, x2, w2):
        """exp(-x2 / w2)"""
        return s.m("EXPONENT", s.m("MULTIPLY", s.div(x2, w2), -1.0))

    def vec(s, x, y, z):
        n = s.N("ShaderNodeCombineXYZ")
        for k, v in zip("XYZ", (x, y, z)): s._in(n.inputs[k], v)
        return n.outputs[0]

    def noise(s, vec, w=None, scale=1.0, detail=2.0, rough=0.5, dim="3D", out="Fac"):
        n = s.N("ShaderNodeTexNoise"); n.noise_dimensions = dim
        n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough
        if vec is not None: s.L(vec, n.inputs["Vector"])
        if w is not None: s._in(n.inputs["W"], w)
        return n.outputs[out]

    def sep(s, v):
        n = s.N("ShaderNodeSeparateXYZ"); s.L(v, n.inputs[0]); return n.outputs[0], n.outputs[1], n.outputs[2]

    def sepc(s, c):
        n = s.N("ShaderNodeSeparateColor"); s.L(c, n.inputs[0]); return n.outputs[0], n.outputs[1], n.outputs[2]

    def value(s, name, v=0.0):
        n = s.N("ShaderNodeValue"); n.name = name; n.label = name; n.outputs[0].default_value = v; return n


def smoke_material(ev, color="#F2EEE6", dens=900.0, ems=260.0):
    V, seed = ev["V"], ev.get("seed", 1)
    m = bpy.data.materials.new("vapour"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); b = NB(nt)
    ctl = {k: b.value(k) for k in ("T", "ZF", "TCUT", "FL", "ZU", "FU")}
    T, ZF, TCUT, FL, ZU, FU = (ctl[k].outputs[0] for k in ("T", "ZF", "TCUT", "FL", "ZU", "FU"))
    tc = b.N("ShaderNodeTexCoord")
    x, y, z = b.sep(tc.outputs["Object"])
    te = b.sub(T, b.div(z, V))                                   # emission time of the parcel at this height
    h = b.clamp01(b.div(z, 0.16))
    amp = b.add(0.00045, b.mul(0.0105, b.pw(h, 1.7)))           # centre-line wander grows with height
    o = seed * 3.7
    nx = b.sub(b.noise(b.vec(b.mul(te, 2.6), b.add(b.mul(T, 0.22), o), 0.0), scale=1.0, detail=2.0, dim="2D"), 0.5)
    ny = b.sub(b.noise(b.vec(b.add(b.mul(te, 2.2), 17.0 + o), b.mul(T, 0.19), 0.0), scale=1.0, detail=2.0, dim="2D"), 0.5)
    wave = b.m("SINE", b.mul(te, 44.0))                          # the regular puffing wiggle of a candle plume
    cx = b.mul(amp, b.add(b.mul(nx, 2.4), b.mul(wave, 0.12)))
    cy = b.mul(amp, b.mul(ny, 1.4))
    w = b.add(0.0009, b.mul(0.0030, b.pw(h, 1.2)))             # ribbon half-width
    # domain warp with noise advected upwards with the vapour (wisps ride up the ribbon)
    adv = b.vec(x, y, b.sub(z, b.mul(T, V)))
    nc = b.noise(adv, w=b.add(b.mul(T, 0.35), o), scale=55.0, detail=1.5, rough=0.5, dim="4D", out="Color")      # big slow curls
    wr, wg, wb = b.sepc(nc)
    nd = b.noise(adv, w=b.add(b.mul(T, 0.6), o + 5), scale=210.0, detail=3.0, rough=0.6, dim="4D", out="Color")    # fine wisps
    dr, dg, db = b.sepc(nd)
    wa = b.add(0.0001, b.mul(0.016, b.pw(h, 2.2)))
    wd = b.add(0.00008, b.mul(0.0035, b.pw(h, 1.6)))
    qx = b.add(b.add(b.sub(x, cx), b.mul(wa, b.sub(wr, 0.5))), b.mul(wd, b.sub(dr, 0.5)))
    qy = b.add(b.add(b.sub(y, cy), b.mul(wa, b.sub(wg, 0.5))), b.mul(wd, b.sub(dg, 0.5)))
    r2 = b.add(b.mul(qx, qx), b.mul(qy, qy))
    # a thin SHEET that slowly twists as it rises (the bright/dim banding of real candle smoke in back-light)
    th = b.add(b.mul(te, 7.0), b.mul(b.noise(b.vec(b.mul(te, 1.3), o + 9.0, 0.0), scale=1.0, detail=1.0, dim="2D"), 9.0))
    ct, st = b.m("COSINE", th), b.m("SINE", th)
    ua = b.add(b.mul(qx, ct), b.mul(qy, st))
    va = b.sub(b.mul(qy, ct), b.mul(qx, st))
    wu = b.mul(w, b.add(1.0, b.mul(h, 1.6)))                     # wide across the sheet higher up ...
    wv = b.mul(w, b.sub(1.0, b.mul(h, 0.55)))                    # ... and thin through it
    g = b.m("EXPONENT", b.mul(b.add(b.div(b.mul(ua, ua), b.mul(wu, wu)), b.div(b.mul(va, va), b.mul(wv, wv))), -1.0))
    fine = b.noise(adv, w=b.mul(T, 0.5), scale=150.0, detail=1.0, rough=0.4, dim="4D")       # soft density variation (a finer one reads as grain)
    body = b.mul(g, b.pw(b.div(0.0009, w), 0.9))
    body = b.mul(body, b.add(0.55, b.mul(fine, 0.9)))
    body = b.mul(body, b.ramp(z, 0.25, 0.15))                    # thins out near the top of the box
    body = b.mul(body, b.ramp(z, 0.0, 0.0015))
    body = b.mul(body, b.add(0.30, b.mul(b.ramp(z, 0.004, 0.03), 0.70)))
    # event mask
    alive_t = b.ramp(te, ev["TB"], ev["TB"] + 0.025)
    up = b.N("ShaderNodeMapRange"); up.interpolation_type = "SMOOTHSTEP"; up.clamp = True    # 1 where te < TCUT
    b.L(te, up.inputs["Value"]); b.L(b.add(TCUT, 0.012), up.inputs["From Min"]); b.L(TCUT, up.inputs["From Max"])
    low = b.N("ShaderNodeMapRange"); low.interpolation_type = "SMOOTHSTEP"; low.clamp = True  # 1 where z < ZF
    b.L(z, low.inputs["Value"]); b.L(b.add(ZF, 0.0012), low.inputs["From Min"]); b.L(b.sub(ZF, 0.0008), low.inputs["From Max"])
    keep = b.clamp01(b.add(up.outputs["Result"], low.outputs["Result"]))
    density = b.mul(b.mul(body, b.mul(alive_t, keep)), dens)
    # flame front: blue leading edge at ZF, yellow-orange tail above it, plus the short upward flash at ZU
    dzf = b.sub(z, ZF)
    front = b.mul(b.gauss(b.mul(dzf, dzf), 0.0026 ** 2), 1.4)
    tail = b.mul(b.m("EXPONENT", b.mul(b.div(b.m("MAXIMUM", dzf, 0.0), 0.0060), -1.0)), b.ramp(dzf, -0.002, 0.0005))
    dzu = b.sub(z, ZU)
    upf = b.mul(b.gauss(b.mul(dzu, dzu), 0.004 ** 2), FU)
    wf = b.add(b.mul(w, 1.9), 0.0024)
    gf = b.gauss(r2, b.mul(wf, wf))
    E = b.mul(b.add(b.mul(FL, b.add(front, b.mul(tail, 0.75))), upf), gf)
    cr = b.N("ShaderNodeValToRGB"); b.L(b.ramp(dzf, -0.003, 0.014), cr.inputs["Fac"])
    e = cr.color_ramp; e.elements[0].color = (0.18, 0.35, 1.0, 1); e.elements[1].position = 1.0; e.elements[1].color = (1.0, 0.82, 0.45, 1)
    el = e.elements.new(0.22); el.color = (0.55, 0.45, 0.95, 1)
    el = e.elements.new(0.42); el.color = (1.0, 0.55, 0.16, 1)
    pv = b.N("ShaderNodeVolumePrincipled")
    pv.inputs["Color"].default_value = C.srgb(color)
    pv.inputs["Anisotropy"].default_value = 0.55
    b.L(density, pv.inputs["Density"])
    b.L(cr.outputs["Color"], pv.inputs["Emission Color"])
    b.L(b.mul(E, ems), pv.inputs["Emission Strength"])
    out = b.N("ShaderNodeOutputMaterial"); b.L(pv.outputs[0], out.inputs["Volume"])
    return m, ctl


def event_values(tau, ev):
    TB, TI, ZI, U, V, DU = (ev[k] for k in ("TB", "TI", "ZI", "U", "V", "DU"))
    if tau < TI:
        return dict(T=tau, ZF=1.0, TCUT=-100.0, FL=0.0, ZU=1.0, FU=0.0)
    dt = tau - TI
    zf = ZI - U * dt
    tw = ZI / U
    fl = min(1.0, dt / 0.012) * (1.0 if dt < tw else max(0.0, 1 - (dt - tw) / 0.03))
    zu = ZI + U * 1.4 * dt
    fu = min(1.0, dt / 0.012) * max(0.0, 1 - (zu - ZI) / max(DU, 1e-4)) if zu < ZI + DU else 0.0
    return dict(T=tau, ZF=max(zf, -0.01), TCUT=TI - (ZI + DU) / V, FL=fl, ZU=zu, FU=fu)


def smoke(n, taus, ev, origin=(0, 0, 0), color="#F2EEE6", dens=900.0, ems=260.0, light=True):
    hw, ht = DOM
    import bmesh
    me = bpy.data.meshes.new("vapour"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= 2 * hw; v.co.y *= 2 * hw; v.co.z = (v.co.z + 0.5) * ht
    bm.to_mesh(me); bm.free()          # outward normals (Cycles needs them to know where the volume is)
    o = bpy.data.objects.new("vapour", me); C.link(o); o.location = origin
    m, ctl = smoke_material(ev, color, dens, ems)
    me.materials.append(m)
    try:
        o.visible_shadow = False        # the thin vapour should not cast visible shadows on the wall
    except Exception:
        pass
    lamp = lo = None
    if light:
        lamp = bpy.data.lights.new("frontlight", "POINT"); lamp.shadow_soft_size = 0.004; lamp.color = C.srgb("#FFB060")[:3]
        lo = bpy.data.objects.new("frontlight", lamp); C.link(lo)
    for f in range(n + 1):
        tau = taus[min(f, len(taus) - 1)]
        vals = event_values(tau, ev)
        for k, node in ctl.items():
            node.outputs[0].default_value = vals[k]; node.outputs[0].keyframe_insert("default_value", frame=f)
        if light:
            zf = max(vals["ZF"], 0.0) if vals["FL"] > 0 else ev["ZI"]
            lo.location = (origin[0], origin[1], origin[2] + min(zf, 0.2)); lo.keyframe_insert("location", frame=f)
            lamp.energy = 0.35 * (vals["FL"] + vals["FU"]); lamp.keyframe_insert("energy", frame=f)
    return o

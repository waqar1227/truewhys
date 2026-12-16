"""A-038 "The Fake Army That Lifted Tanks With Their Hands" — standalone Short (audit NEW-1, Story lane), Style T (3D toon plates + cast v2.2
acting pack), 1080x1920. python episodes/A-038-ghost-army/make.py sheet|qa|still <t> <out>|anim|render
Plates: plates.py (lib/sets38.py) — Kaggle finals in renders/plates, local previews in plates_lo. No word captions (owner 22 Nov): short labels only.
Story: the impossible lift (hook) -> witnesses = problem -> stakes -> RUBBER reveal (Pierre falls off his bike) -> Ghost Army 1944 (1,100 -> 30,000)
-> balloon tanks/trucks/cannons -> speakers -> fake radio -> deflate + move every night -> twist: lives saved, secret for 50 years -> button -> loop.
"""
import os, sys, math
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *
from cast2_flat import char2, pose_at, turn_at
import cairocffi as _cairo

STRAW, OLIVE, CORN, SLATE, HEATHER = "#E6C566", "#5E6B2E", "#7FA7E0", "#4F5B66", "#9C8AC9"
SWEAT = "#BFE6FF"
PL_DIR = EP / "renders" / "plates" if (EP / "renders" / "plates" / "road_morning.png").exists() else EP / "plates_lo"
_PL = {}


def _img(key):
    if key not in _PL:
        _PL[key] = _cairo.ImageSurface.create_from_png(str(PL_DIR / f"{key}.png"))
    return _PL[key]


def plate(g, key, a=1.0, s=1.0, x=0.0, y=0.0):
    """3D plate over the whole frame in world space (the 2D camera moves over it)."""
    if a <= 0: return
    im = _img(key)
    k = W / im.get_width() * s
    c = g.c
    c.save(); c.translate(x - (s - 1) * W / 2, y - (s - 1) * H / 2); c.scale(k, k)
    c.set_source_surface(im, 0, 0); c.get_source().set_filter(_cairo.FILTER_GOOD)
    c.paint_with_alpha(a) if a < 1 else c.paint()
    c.restore()


def cut(g, key, x, y, w, rot=0.0, sx=1.0, sy=1.0, a=1.0):
    """A transparent 3D cut-out (dummy tank/truck/cannon) with its ground line at (x, y), width w; sx < 0 mirrors (turns)."""
    if a <= 0 or abs(sx) < 0.01: return
    im = _img(key)
    iw, ih = im.get_width(), im.get_height()
    k = w / iw
    base = ih * 0.80                                   # ground line in the cut-out (camera framing in plates.py)
    c = g.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * sx, k * sy); c.translate(-iw / 2, -base)
    c.set_source_surface(im, 0, 0); c.get_source().set_filter(_cairo.FILTER_GOOD)
    c.paint_with_alpha(a) if a < 1 else c.paint()
    c.restore()


def tint(g, col, a):
    if a <= 0: return
    with g.screen():
        g.rect(-40, -40, W + 80, H + 80, col, None, a=a)


def label(g, txt, x, y, size, k=1.0, col=STRAW, stroke=SLATE, rot=-0.03, t=0.0):
    """Balloon labels: inflate in (k from pop()) and wobble slightly."""
    if k <= 0: return
    with g.screen():
        g.text(txt, x, y, size, col, stroke=stroke, sw=size * 0.2, depth=size * 0.07, sc=k * (1 + 0.012 * math.sin(t * 5)),
               rot=rot + 0.015 * math.sin(t * 3.1))


def sweat(g, x, y, t, t0=0.0, s=1.0):
    k = seg(t, t0, 0.6)
    if k <= 0 or k >= 1: return
    yy = y + 90 * s * ease_in(k)
    with g.at(x, yy, 0, s):
        g.path("M0 -26 Q16 0 10 12 Q0 22 -10 12 Q-16 0 0 -26 Z", SWEAT, INK, lw=5, a=1 - k * 0.6)


def burst(g, x, y, t, t0, r=60, col="#FFFFFF", n=7, w=9):
    k = seg(t, t0, 0.35)
    if k <= 0 or k >= 1: return
    for i in range(n):
        a = i / n * TAU + 0.3
        r0, r1 = r * (0.4 + 0.9 * k), r * (0.8 + 1.4 * k)
        g.line(f"M{x + r0 * math.cos(a):.1f} {y + r0 * math.sin(a):.1f} L{x + r1 * math.cos(a):.1f} {y + r1 * math.sin(a):.1f}",
               col, w=w * (1 - k) + 3, a=1 - k)


def strain(g, x, y, t, s=1.0):
    """Little effort marks by a head (comic strain)."""
    for i, a in enumerate((-0.6, 0.0, 0.6)):
        k = 0.5 + 0.5 * math.sin(t * 16 + i)
        g.line(f"M{x + 40 * s * math.sin(a):.1f} {y - 40 * s * math.cos(a):.1f} L{x + 62 * s * math.sin(a):.1f} {y - 62 * s * math.cos(a):.1f}",
               INK, w=6 * s, a=0.4 + 0.5 * k)


# ------------------------------------------------------------------ bicycles (front view, rider coming toward the camera)
def bike_back(g, x, fy, h):
    """Rear wheel peeking out behind the rider (draw before the rider)."""
    g.ellipse(x, fy - 0.20 * h, 0.03 * h, 0.17 * h, None, INK, lw=0.022 * h)


def bike_front(g, x, fy, h, wob=0.0):
    """Handlebar + fork + front wheel (draw after the rider: the hands sit on the bar)."""
    hy = fy - 0.43 * h
    hw = 0.27 * h
    with g.at(x, fy, wob):
        g.ellipse(0, -0.17 * h, 0.035 * h, 0.17 * h, "#2B2F33", INK, lw=0.018 * h)          # tyre
        g.ellipse(0, -0.17 * h, 0.012 * h, 0.14 * h, "#9AA3AD", None)                        # rim glint
        g.line(f"M{-0.03 * h:.1f} {-0.17 * h:.1f} L{-0.02 * h:.1f} {-0.43 * h + 0.02 * h:.1f} M{0.03 * h:.1f} {-0.17 * h:.1f} L{0.02 * h:.1f} {-0.41 * h:.1f}",
               "#3A4048", w=0.016 * h)
        g.ellipse(0, -0.34 * h, 0.05 * h, 0.03 * h, "#C9CED6", INK, lw=0.008 * h)          # lamp
        g.line(f"M{-hw:.1f} {-0.43 * h + 0.02 * h:.1f} Q0 {-0.47 * h:.1f} {hw:.1f} {-0.43 * h + 0.02 * h:.1f}", INK, w=0.03 * h)
        g.line(f"M{-hw:.1f} {-0.43 * h + 0.02 * h:.1f} Q0 {-0.47 * h:.1f} {hw:.1f} {-0.43 * h + 0.02 * h:.1f}", "#9AA3AD", w=0.016 * h)
        for sd in (-1, 1):
            g.rc(sd * hw, -0.43 * h + 0.02 * h, 0.06 * h, 0.035 * h, "#5A3A2C", INK, lw=0.008 * h, r=0.015 * h)


def rider(g, cid, x, fy, h, expr, t, rot=0.0, pose="handlebar", hop=0.0, view="front", flip=False):
    y = fy - hop
    with g.at(x, y, rot):
        bike_back(g, 0, 0, h)
        char2(g, cid, 0, -0.05 * h, h, expr, pose, pose, t=t, legs="ride", view=view, flip=flip)
        bike_front(g, 0, 0, h)


# ------------------------------------------------------------------ the lift (hook + loop)
GI4 = ("sarge", "lanky", "red", "doc")


def lift_scene(g, c, t, lift=1.0, turn=0.0, h=560, fy=1420, tx=540, tw=980, exprs=("squint", "deadpan", "grin", "deadpan")):
    """Four GIs carrying the dummy tank at shoulder height across the road. lift 0..1 raises it; turn -1..1 swings it (x-scale)."""
    up = ease_out(clamp(lift))
    bob = 6 * math.sin(t * 6.0)
    ty = fy - h * (0.52 + 0.40 * up) + bob
    sx = math.cos(turn * math.pi * 0.5) if abs(turn) < 1 else 0.02
    sx = max(0.25, abs(sx)) * (1 if turn >= 0 else -1)
    # two GIs behind the tank
    for i, (cid, dx) in enumerate((("lanky", -0.27), ("doc", 0.27))):
        char2(g, cid, tx + dx * tw * abs(sx), fy - 60, h * 0.94, exprs[i * 2 + 1 if i else 1], "lift", "lift", t=t, view="front", legs="squat")
    cut(g, "dummy_tank_full_3q", tx, ty, tw, rot=0.03 * math.sin(t * 3) + 0.06 * turn, sx=sx)
    for i, (cid, dx) in enumerate((("sarge", -0.32), ("red", 0.30))):
        char2(g, cid, tx + dx * tw * abs(sx), fy, h, exprs[0] if i == 0 else exprs[2], "lift", "lift", t=t, view="front", legs="squat",
              squash=0.04 * up)
        strain(g, tx + dx * tw * abs(sx), fy - h * 1.02, t, s=h / 470)


def frenchmen_fg(g, c, t, expr_p="jawdrop", expr_m="jawdrop", brake=0.0, h=1350, cap_k=0.0):
    """Pierre (left) and Marcel (right) huge in the foreground on their bikes, braking hard (lean forward then snap back)."""
    lean = 0.12 * math.sin(clamp(brake) * math.pi) * (1 - clamp(brake) * 0.5)
    rider(g, "pierre", 150, 2620, h, expr_p, t, rot=-lean, view="3q", flip=False)
    rider(g, "marcel", 950, 2650, h * 1.03, expr_m, t, rot=lean, view="3q", flip=True)


def k_hook(g, c):
    plate(g, "road_morning")
    lift_scene(g, c, c.t, lift=0.75 + 0.25 * seg(c.t, 0.0, 0.5), turn=0.35 * math.sin(c.t * 1.4))
    frenchmen_fg(g, c, c.t, brake=seg(c.t, 0.0, 0.5))
    label(g, "30 TONS?", W / 2, 300, 168, k=1.0 if c.t < 0.05 else 1 + 0.08 * math.sin(c.t * 9) * (1 - seg(c.t, 0, 0.6)), t=c.t)


def k_loop(g, c):
    plate(g, "road_morning")
    lift_scene(g, c, c.gt, lift=1.0, turn=0.35 * math.sin(c.t * 1.4 + 0.6), exprs=("deadpan", "deadpan", "grin", "deadpan"))
    frenchmen_fg(g, c, c.gt, brake=1.0)


# ------------------------------------------------------------------ L01: witnesses -> problem
def cu_frenchmen(g, c):
    plate(g, "road_cu", s=1.15)
    t = c.t
    capk = ease_out(seg(t, 0.35, 0.35))
    rider(g, "pierre", 300, 2350, 1700, "jawdrop", c.gt, rot=-0.04, view="3q")
    if capk > 0:    # the cap pops off (rule of three #1)
        with g.at(300 + 30 * capk, 2350 - 1700 * 1.0 - 170 * capk, -0.5 * capk):
            g.path("M-80 10 Q-76 -60 0 -62 Q90 -60 104 0 Q20 16 -80 10 Z", "#7C7F84", INK, lw=9)
        burst(g, 300, 2350 - 1700 * 0.98, t, 0.35, r=90, col=STRAW)
    rider(g, "marcel", 820, 2380, 1760, "panic" if t > 0.6 else "jawdrop", c.gt, rot=0.04, view="3q", flip=True)


def sarge_mcu(g, c, plate_key="road_cu", expr_seq=((0, "deadpan"), (0.4, "squint")), turn_t=0.15, sweat_t=0.5, pose=None, h=2500, x=560):
    plate(g, plate_key, s=1.3)
    with g.screen():
        g.rect(-40, -40, W + 80, H + 80, "#2A2F1E", None, a=0.18)
    e = expr_seq[0][1]
    for tk, ek in expr_seq:
        if c.t >= tk: e = ek
    view, flip = turn_at(c.t, turn_t, to_left=True) if turn_t is not None else ("front", False)
    pl, pr = pose or ("down", "down")
    char2(g, "sarge", x, 2900, h, e, pl, pr, t=c.gt, view=view, flip=flip)
    if sweat_t is not None:
        sweat(g, x + 0.14 * h, 2900 - h * 0.93, c.t, sweat_t, s=h / 1400)
        sweat(g, x - 0.12 * h, 2900 - h * 0.95, c.t, sweat_t + 0.5, s=h / 1600)


def s_problem(g, c):
    sarge_mcu(g, c, expr_seq=((0, "deadpan"), (0.35, "squint"), (0.9, "wince")), turn_t=0.1, sweat_t=0.55)


# ------------------------------------------------------------------ L02: stakes (binoculars)
def binoc(g, c):
    pan = ease_io(seg(c.t, 0.0, c.T))
    plate(g, "meadow_low", s=1.5, x=200 - 400 * pan, y=-60)
    tint(g, "#FFFFFF", 0.08)
    with g.screen():
        g.c.save()
        cx, cy, r = W / 2, H * 0.47, 330
        g.c.rectangle(-40, -40, W + 80, H + 80)
        for dx in (-r * 0.62, r * 0.62):
            g.c.new_sub_path(); g.c.arc_negative(cx + dx, cy, r, TAU, 0)
        g.c.set_fill_rule(_cairo.FILL_RULE_EVEN_ODD)
        g.c.set_source_rgba(0.07, 0.06, 0.1, 0.96); g.c.fill()
        g.c.restore()
        for dx in (-r * 0.62, r * 0.62):
            g.circle(cx + dx, cy, r, None, "#0E0C14", lw=24)


def s_stakes(g, c):
    sarge_mcu(g, c, expr_seq=((0, "wince"),), turn_t=None, sweat_t=0.1, pose=("down", "cover_mouth"), h=2700)


# ------------------------------------------------------------------ L03: RUBBER (poke) + Pierre falls off
def poke(g, c):
    plate(g, "road_cu", s=1.25)
    t = c.t
    tp = c.w("Rubber") - 0.25 if True else 0.4
    k = ease_io(seg(t, max(0.05, tp - 0.4), 0.35))           # finger travels in
    dent = clamp((t - tp) / 0.15) * (1 - 0.6 * seg(t, tp + 0.9, 0.5))
    wob = 0.025 * math.sin((t - tp) * 22) * math.exp(-max(0, t - tp) * 3) if t > tp else 0
    cut(g, "dummy_tank_full_side", W / 2 + 140, 1500, 1900, sx=1 + wob, sy=1 - wob)
    x0 = -260 + 700 * k
    if dent > 0:                                             # the dent where the finger pushes in
        g.ellipse(x0 + 260, 1060, 120 * dent, 80 * dent, "#2E363E", None, a=0.55)
        for i in range(5):
            a = i / 5 * TAU
            g.line(f"M{x0 + 260 + 80 * math.cos(a) * dent:.1f} {1060 + 55 * math.sin(a) * dent:.1f} L{x0 + 260 + 150 * math.cos(a) * dent:.1f} {1060 + 100 * math.sin(a) * dent:.1f}",
                   "#3A444E", w=8, a=0.5 * dent)
    # Marcel's finger + hand coming in from the left (blue sleeve)
    with g.at(x0, 1060, 0.04):
        g.rc(-340, 30, 420, 230, CORN, INK, lw=12, r=60)
        g.path("M-160 -70 Q-40 -110 60 -80 L60 60 Q-60 120 -160 90 Z", "#E9BC98", INK, lw=12)
        g.path("M40 -36 L250 -34 Q296 -20 290 6 Q284 30 250 32 L40 34 Z", "#E9BC98", INK, lw=12)
        g.path("M240 -24 Q272 -20 274 4 Q270 22 240 22 Z", "#F7DCCB", INK, lw=5)
    label(g, "RUBBER", W / 2, 380, 170, k=pop(t, c.w("Rubber") - 0.05), t=t)


def fall(g, c):
    plate(g, "road_cu", s=1.12)
    t = c.t
    k = seg(t, 0.15, 0.55)                                    # anticipation (0-0.15), fall, follow-through bounce
    ant = 0.06 * math.sin(clamp(t / 0.15) * math.pi)
    rot = ant - 1.35 * ease_in(k) + (0.08 * math.sin((t - 0.7) * 14) * math.exp(-(t - 0.7) * 4) if t > 0.7 else 0)
    fy = 2300 + 200 * ease_in(k)
    with g.at(380, fy, rot):
        bike_back(g, 0, 0, 1500)
        char2(g, "pierre", 0, -70, 1500, "panic" if k > 0.05 else "jawdrop", "flail" if k > 0.05 else "handlebar",
              "flail" if k > 0.05 else "handlebar", t=c.gt, legs="kick" if k > 0.1 else "ride")
        bike_front(g, 0, 0, 1500)
    if t > 0.7:
        burst(g, 520, 1900, t, 0.7, r=160, col=STRAW, n=9, w=14)
    rider(g, "marcel", 860, 2380, 1700, "jawdrop", c.gt, rot=0.03, view="3q", flip=True)


# ------------------------------------------------------------------ L04: the Ghost Army, 1944
def meadow_wide(g, c):
    plate(g, "meadow_dusk")
    # two GIs trot across the foreground carrying a folded (flat) decoy between them
    x = -300 + 1700 * c.u
    for i, dx in enumerate((-170, 170)):
        b = abs(math.sin(c.t * 9 + i)) * 18
        char2(g, ("red", "lanky")[i], x + dx, 1830 - b, 640, ("grin", "deadpan")[i], "carry", "carry", t=c.gt, view="3q", legs="step" if int(c.t * 4.5 + i) % 2 else "stand")
    cut(g, "dummy_tank_flat_side", x, 1830 - 640 * 0.45, 520)
    label(g, "1944", W / 2, 330, 190, k=pop(c.t, c.w("France") - 0.05), t=c.t)


def inflate_k(t, t0, d=0.5):
    """flat -> full with an overshoot (balloon)."""
    k = seg(t, t0, d)
    return 0 if k <= 0 else back_out(k, 2.2)


def balloon(g, kind, x, y, w, k, t):
    """Draw a decoy inflating: flat cut-out until 40 %, then the full one growing with a squash bounce."""
    if k <= 0.02:
        cut(g, f"dummy_{kind}_flat_side", x, y, w)
    elif k < 0.4:
        cut(g, f"dummy_{kind}_flat_side", x, y, w, a=1 - k / 0.4)
        cut(g, f"dummy_{kind}_full_side", x, y, w, sy=max(0.05, k / 0.4 * 0.6), a=k / 0.4)
    else:
        cut(g, f"dummy_{kind}_full_side", x, y, w, sx=1 + 0.06 * (1 - k), sy=min(1.15, 0.6 + (k - 0.4) / 0.6 * 0.4 + 0.15 * max(0, k - 1)))


def pump(g, cid, x, fy, h, t, rate=7.0, expr="grin"):
    ph = 0.5 + 0.5 * math.sin(t * rate)
    char2(g, cid, x, fy, h, expr, ("down", "hold", ph), ("down", "hold", ph), t=t, squash=0.05 * ph, legs="squat")
    g.rc(x, fy - h * 0.46 + 60 * ph, 34, 160, "#9AA3AD", INK, lw=7, r=8)
    g.line(f"M{x} {fy - h * 0.32} Q{x + 150} {fy} {x + 300} {fy - 40}", "#2E3238", w=10)


def army(g, c):
    plate(g, "meadow_low")
    t = c.t
    balloon(g, "tank", 700, 1480, 900, inflate_k(t, 0.2, 0.8), t)
    pump(g, "red", 260, 1560, 520, c.gt)
    label(g, "1,100", W / 2, 330, 170, k=pop(t, c.w("eleven") - 0.05), t=t)
    k2 = pop(t, c.w("thirty") - 0.05)
    if k2 > 0:
        label(g, "= 30,000", W / 2, 520, 150, k=k2, col="#FFFFFF", t=t)


# ------------------------------------------------------------------ L05: balloon tanks / trucks / cannons
def balloons3(g, c):
    plate(g, "meadow_low", s=1.08)
    t = c.t
    kt, kr, kc = (inflate_k(t, c.w("tanks") - 0.1, 0.45), inflate_k(t, c.w("trucks") - 0.1, 0.45), inflate_k(t, c.w("cannons") - 0.1, 0.45))
    balloon(g, "truck", 330, 1260, 700, kr, t)
    balloon(g, "cannon", 790, 1340, 620, kc, t)
    balloon(g, "tank", 560, 1640, 980, kt, t)
    char2(g, "doc", 150, 1900, 760, "grin" if t > c.w("cannons") else "deadpan", "hip", ("down", "thumbs", clamp((t - c.w("cannons")) / 0.3)),
          t=c.gt, view="3q")


# ------------------------------------------------------------------ L06: speakers
def speakers(g, c):
    t = c.t
    shake = 6 * math.sin(t * 47) * seg(t, 0.4, 0.2)
    plate(g, "truck", x=shake, y=shake * 0.5)
    hx, hy = 420, 760                                          # horn mouths (preview estimate)
    for i in range(6):
        k = ((t * 1.3 + i / 6) % 1.0)
        if t < 0.35: break
        g.circle(hx + 220 * k, hy, 120 + 900 * k, None, STRAW, lw=26 * (1 - k) + 4, a=0.75 * (1 - k))
    char2(g, "lanky", 860, 1900, 820, "wince" if t > 0.5 else "deadpan", "ears" if t > 0.45 else "down", "ears" if t > 0.45 else "down",
          t=c.gt, view="3q", flip=True, squash=0.03 * math.sin(t * 30) * seg(t, 0.45, 0.2))
    label(g, "15 MILES", W / 2, 330, 160, k=pop(t, c.w("miles") - 0.1), t=t)


# ------------------------------------------------------------------ L07: fake radio
def radio(g, c, pull=0.0):
    plate(g, "tent")
    t = c.t
    talk = 0.5 + 0.5 * math.sin(t * 11)
    e = "laugh" if (int(t * 3) % 3 == 0 and t < c.w("with")) else "grin"
    if t >= c.w("with"):
        e = "smug"
    talking = t < c.w("with")
    char2(g, "doc", 400, 2150, 1500, e, "mic" if talking else "shrug", "down" if talking else "shrug", t=c.gt, view="3q",
          squash=0.02 * talk)
    # headphones over the helmet (band + two cups)
    hx, hy, hh = 400, 2150, 1500
    g.path(f"M{hx - 150} {hy - hh * 0.86} Q{hx} {hy - hh * 1.16} {hx + 150} {hy - hh * 0.86}", None, "#2E3238", lw=26)
    for sd in (-1, 1):
        g.rc(hx + sd * 140 + 14, hy - hh * 0.84, 70, 110, "#3A4048", INK, lw=9, r=26)
    for i in range(3):                                        # little 'chatter' arcs from the mic
        k = (t * 1.6 + i / 3) % 1
        if t < c.w("with"):
            g.path(f"M{600 + 60 * k} {1000 - 30 * k} q 30 {-20 - 30 * k} 0 {-50 - 40 * k}", None, CORN, lw=8, a=1 - k)
    if t >= c.w("nobody") - 0.15:
        k = pop(t, c.w("nobody") - 0.15)
        label(g, "?", 820, 900, 220, k=k, col="#FFFFFF", t=t)


# ------------------------------------------------------------------ L08: deflate + move every night
def night_deflate(g, c):
    plate(g, "road_night")
    t = c.t
    kd = seg(t, 0.25, 1.2)
    tx, ty, tw = 560, 1420, 920
    if kd < 0.5:
        cut(g, "dummy_tank_full_3q", tx, ty, tw, sy=1 - 0.25 * kd, a=1)
        cut(g, "dummy_tank_sag_side", tx, ty, tw, a=clamp(kd * 2 - 0.4))
    else:
        cut(g, "dummy_tank_sag_side", tx, ty, tw, a=clamp(2 - kd * 2 + 0.3))
        cut(g, "dummy_tank_flat_side", tx, ty, tw * (1 + 0.1 * kd), a=clamp(kd * 2 - 1))
    if 0.25 < t < 1.6:                                         # air puffs at the valve
        for i in range(4):
            k = ((t * 2.2 + i / 4) % 1)
            g.circle(tx - tw * 0.3 - 80 * k, ty - 260 * (1 - kd) - 60 * k, 20 + 40 * k, "#E8E4FF", None, a=0.5 * (1 - k))
    fold = seg(t, c.w("packed") - 0.2, 0.6)
    char2(g, "sarge", 220, 1900, 980, "deadpan", "carry" if fold > 0 else "hip", "carry" if fold > 0 else "down", t=c.gt, view="3q")
    char2(g, "red", 880, 1900, 950, "grin" if fold > 0 else "deadpan", "carry" if fold > 0 else "down", "carry" if fold > 0 else "down",
          t=c.gt, view="3q", flip=True)
    g.glow(560, 1250, 520, "#FFD9A0", a=0.18)


def again(g, c):
    plate(g, "meadow_low")
    tint(g, "#FFB878", 0.10)
    t = c.t
    balloon(g, "tank", 560, 1500, 960, inflate_k(t, 0.15, 0.55), t)
    hop = 160 * math.sin(clamp((t - 0.55) / 0.5) * math.pi) if t > 0.55 else 0
    char2(g, "lanky", 860, 1820 - hop, 700, "grin", "thumbs", "hip", t=c.gt, view="3q", flip=True, legs="jump" if hop > 20 else "stand")


# ------------------------------------------------------------------ L09: the twist (lives saved) — triumph
def triumph(g, c):
    plate(g, "meadow_dawn")
    t = c.t
    tw = c.w("thousands")
    for i, (cid, x, ph) in enumerate((("sarge", 190, 0.0), ("lanky", 430, 0.15), ("red", 670, 0.3), ("doc", 900, 0.1))):
        k = clamp((t - tw + 0.3 - ph) / 0.55)
        crouch = 0.08 * math.sin(clamp((t - tw + 0.55 - ph) / 0.25) * math.pi) if 0 < (t - tw + 0.55 - ph) < 0.25 else 0
        hop = 260 * math.sin(k * math.pi) if 0 < k < 1 else 0
        up = t > tw - 0.3 + ph
        char2(g, cid, x, 1880 - hop, 780, "laugh" if up else "smile", "flail" if up else "down", "flail" if up else "down", t=c.gt,
              legs="jump" if hop > 30 else "stand", squash=crouch - (0.05 if hop > 30 else 0))
    label(g, "THOUSANDS SAVED", W / 2, 360, 120, k=pop(t, tw - 0.05), t=t)


# ------------------------------------------------------------------ L10: secret for ~50 years
def secret(g, c):
    plate(g, "archive", s=1.0 + 0.05 * c.u)
    t = c.t
    yr = int(1945 + 51 * ease_io(seg(t, 0.35, c.T - 0.7)))
    with g.screen():
        with g.at(W / 2, 1180, -0.05, back_out(clamp(seg(t, 0.1, 0.35)), 2.0)):
            g.rc(0, 0, 640, 440, "#D9C08A", INK, lw=12, r=18)
            g.rc(-200, -240, 220, 60, "#D9C08A", INK, lw=10, r=12)
            ks = pop(t, 0.45, 0.25)
            if ks > 0:
                g.text("SECRET", 0, 20, 120 * ks, "#B5313A", stroke=None, rot=-0.12, font="Lilita One")
                g.rc(0, 18, 470 * ks, 150 * ks, None, "#B5313A", lw=12, r=10, rot=-0.12)
    label(g, str(yr), W / 2, 420, 190, k=pop(t, 0.3), col="#FFFFFF", t=t)


# ------------------------------------------------------------------ L11 / L12: the button
def question(g, c):
    plate(g, "road_cu", s=1.2)
    t = c.t
    char2(g, "sarge", W / 2, 2350, 1500, "deadpan", "down", "down", t=c.gt)
    rider(g, "pierre", 150, 2450, 1650, "suspicious", c.gt, view="3q")
    rider(g, "marcel", 950, 2460, 1700, "suspicious", c.gt, view="3q", flip=True)


def answer(g, c):
    t = c.t
    flex = seg(t, c.w("strong") - 0.35, 0.3)
    sarge_mcu(g, c, expr_seq=((0, "deadpan"), (c.w("strong") - 0.2, "smug")), turn_t=None, sweat_t=None,
              pose=("hip", ("down", "flex", flex) if flex > 0 else "down"), h=2300)
    if flex > 0.95:
        burst(g, 560 + 380, 2900 - 2300 * 0.95, t, c.w("strong") + 0.05, r=110, col=STRAW, n=8, w=12)


# ------------------------------------------------------------------ shots
V = Video(EP, title=None, keys=set(), gap=0.12, music="mysterious/hard_boiled", amb="amb_park", badge=0.7, captions=False)


def cpush(z0=1.0, z1=1.06, focus=(W / 2, H / 2)):
    """push() whose focus is clamped so the zoomed frame never leaves the plate (no empty band at the edges)."""
    base = push(z0, z1, focus)

    def cam(c):
        x, y, z, r = base(c)
        mx, my = W / (2 * z), H / (2 * z)
        return (clamp(x, mx, W - mx), clamp(y, my, H - my), z, r)
    return cam


def S(line, part, fn, sfx=(), cam=None, tr="punch", amb=None, music=None, name=None):
    V.shot(line, fn, part, cam=cam, sfx=list(sfx), tr=tr, amb=amb, music=music, name=name)


S("H1", (0, 1), k_hook, [(0.0, "bike_brakes", 0.9), (0.15, "balloon_squeak", 0.35)], cam=cpush(1.0, 1.07, (560, 1000)), tr="cut", name="hook")
S("L01", (0, "and"), cu_frenchmen, [(0.38, "whoosh_cloth", 0.35), (0.62, "bike_bell", 0.3)], cam=cpush(1.0, 1.06, (540, 900)), tr="cut")
S("L01", ("and", 1), s_problem, [("problem", "gulp", 0.45)], cam=cpush(1.02, 1.12, (560, 820)), tr="cut")
S("L02", (0, "the"), binoc, [(0.1, "cloth_rustle", 0.3)], cam=still(540, 960, 1.0), tr="cut", amb="amb_wind")
S("L02", ("the", 1), s_stakes, [("dead", "gulp", 0.4)], cam=cpush(1.05, 1.14, (560, 760)), tr="cut", amb="amb_park")
S("L03", (0, "Full"), poke, [("Rubber", "balloon_squeak", 0.7)], cam=cpush(1.0, 1.05, (520, 1060)), tr="cut")
S("L03", ("Full", 1), fall, [(0.2, "air_hiss", 0.5), (0.72, "body_fall", 0.6), (0.78, "bicycle", 0.35)], cam=cpush(1.0, 1.04, (540, 1000)))
S("L04", (0, "About"), meadow_wide, [("France", "whoosh_cloth", 0.25)], cam=cpush(1.15, 1.0, (540, 900)), tr="cut", amb="amb_wind",
  music="mysterious/hard_boiled")
S("L04", ("About", 1), army, [(0.2, "air_compressor", 0.45), ("thirty", "balloon_squeak", 0.3)], cam=cpush(1.0, 1.06, (560, 1100)), tr="cut")
S("L05", (0, 1), balloons3, [("tanks", "balloon_squeak", 0.5), ("trucks", "balloon_squeak", 0.45), ("cannons", "balloon_squeak", 0.5)],
  cam=cpush(1.04, 1.0, (540, 1200)))
S("L06", (0, 1), speakers, [(0.4, "engine_rumble", 0.55)], cam=cpush(1.0, 1.08, (500, 900)), tr="cut")
S("L07", (0, 1), radio, [(0.05, "radio_static", 0.35), (0.6, "morse_key", 0.3), ("nobody", "crickets", 0.4)],
  cam=push(1.12, 1.0, (460, 1050), (540, 1000)), tr="cut", amb="amb_night")
S("L08", (0, "and"), night_deflate, [(0.25, "air_hiss", 0.6), (1.2, "balloon_squeak", 0.5), ("packed", "cloth_flap", 0.4)],
  cam=cpush(1.0, 1.05, (560, 1300)), tr="cut", amb="amb_night")
S("L08", ("and", 1), again, [(0.2, "air_compressor", 0.35), (0.6, "balloon_squeak", 0.4)], cam=cpush(1.06, 1.0, (560, 1300)), tr="cut",
  amb="amb_park")
S("L09", (0, 1), triumph, [("thousands", "crowd_cheer", 0.3)], cam=cpush(1.0, 1.05, (540, 1200)), tr="cut", music="warm/wholesome")
S("L10", (0, 1), secret, [(0.1, "drawer_open", 0.5), (0.45, "stamp", 0.5), (0.9, "page_flip", 0.25)], cam=still(540, 960, 1.0), tr="cut",
  amb="amb_room_quiet")
S("L11", (0, 1), question, [(0.1, "birds_chirp", 0.25)], cam=cpush(1.0, 1.06, (540, 1100)), tr="cut", amb="amb_park", music="mysterious/hard_boiled")
S("L12", (0, "strong"), answer, [("strong", "cloth_rustle", 0.3)], cam=cpush(1.0, 1.04, (560, 820)), tr="cut")
S("L12", ("strong", 1), k_loop, [(0.05, "balloon_squeak", 0.3)], cam=cpush(1.0, 1.07, (560, 1000)), tr="cut", name="loop")
V.pause["L12"] = 1.0          # hold the frame-0 composition after the button so the loop reads (~1.4 s)
V.build()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if cmd == "sheet":
        V.sheet(str(EP / "animatic/sheet.jpg"), per_shot=1, cols=7, scale=0.2)
    elif cmd == "qa":
        V.qa_numbers(str(EP / "animatic/frame1.jpg"))
    elif cmd == "still":
        V.still(float(sys.argv[2]), sys.argv[3], 0.5)
    elif cmd == "anim":
        V.load_env(); V.mix()
        V.render(str(EP / "animatic/animatic.mp4"), crf=26, preset="veryfast")
    elif cmd == "render":
        V.load_env(); V.mix()
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / "final/A-038.mp4"))

"""Cartoon rats for flat2d scenes (A-041, reusable): cute toon rats, never gross. TrueWhys original design
(big round ears, pear body, buck teeth, pink tail / tail-less stump with a plaster). All functions draw at feet (x, y) in design units.

rat_side(g, x, y, s, t, flip, run, tail, expr, ...)   side view facing right; run 0..1 = gallop cycle; tail 1 = pink tail, 0 = stump + plaster
rat_front(g, x, y, s, t, expr, pose, tail, ...)       standing upright, facing camera; pose: idle|wave|salute|thumbs|shrug|hips|coin|cheer
tail_pile(g, x, y, n, s, seed, k)                    heap of loose pink cartoon tails (noodle-like strings), k 0..1 grows the heap
crate_eyes(g, x, y, t, n, seed, w, h)                pairs of glinting eyes blinking in a dark gap (rat farm crates)
expr: deadpan | smug | grin | wink | shock | panic | happy
"""
import math
from flat2d import INK, clamp, ease_io, ease_out, rnd, back_out

RAT = dict(fur="#8E7F86", dark="#6E6068", light="#C9BEC2", pink="#EE8FA0", pink_d="#C96E80", iris="#22181B", tooth="#FFFDF4")
LW = 7


def _eye(g, x, y, r, expr, t=0.0, look=(0.0, 0.0), blink=None, side=False):
    b = blink if blink is not None else (1.0 if (t * 0.53 + x * 0.001) % 3.1 < 0.12 else 0.0)
    if expr == "happy" or b > 0.5 or (expr == "wink" and x > 0 and not side):
        g.path(f"M{x - r} {y + 2} Q{x} {y - r * 0.9} {x + r} {y + 2}", None, INK, lw=6)
        return
    big = expr in ("shock", "panic")
    rr = r * (1.25 if big else 1.0)
    g.ellipse(x, y, rr * 0.85, rr, "#FFFFFF", INK, lw=5)
    pr = rr * (0.42 if big else 0.55)
    g.circle(x + look[0] * rr * 0.3, y + look[1] * rr * 0.3, pr, RAT["iris"], None)
    g.circle(x + look[0] * rr * 0.3 + pr * 0.35, y + look[1] * rr * 0.3 - pr * 0.4, pr * 0.32, "#FFFFFF", None)
    lid = {"deadpan": 0.45, "smug": 0.55, "grin": 0.12, "wink": 0.2}.get(expr, 0.0)
    if lid:
        top = y - rr
        g.path(f"M{x - rr} {top - 4} L{x + rr} {top - 4} L{x + rr} {top + 2 * rr * lid} Q{x} {top + 2 * rr * lid + 4} {x - rr} {top + 2 * rr * lid} Z",
               RAT["fur"], None)
        g.line(f"M{x - rr * 0.9} {top + 2 * rr * lid} Q{x} {top + 2 * rr * lid + 4} {x + rr * 0.9} {top + 2 * rr * lid}", INK, w=5)


def _mouth_front(g, expr, open_=0.0):
    if expr in ("shock", "panic") or open_ > 0.15:
        o = max(open_, 0.7 if expr in ("shock", "panic") else 0.0)
        g.ellipse(0, 26 + 10 * o, 18 + 6 * o, 10 + 22 * o, "#5A1E26", INK, lw=5)
        g.rect(-11, 10, 10, 15, RAT["tooth"], INK, lw=3)
        g.rect(1, 10, 10, 15, RAT["tooth"], INK, lw=3)
        return
    if expr in ("grin", "happy", "wink"):
        g.path("M-30 14 Q0 44 30 14 Q0 26 -30 14 Z", "#5A1E26", INK, lw=5)
        g.rect(-10, 16, 9, 13, RAT["tooth"], INK, lw=3); g.rect(1, 16, 9, 13, RAT["tooth"], INK, lw=3)
    elif expr == "smug":
        g.path("M-22 18 Q8 30 28 10", None, INK, lw=6)
        g.rect(-6, 20, 9, 12, RAT["tooth"], INK, lw=3)
    else:
        g.line("M-18 20 L18 20", INK, w=6)
        g.rect(-9, 21, 8, 11, RAT["tooth"], INK, lw=3); g.rect(1, 21, 8, 11, RAT["tooth"], INK, lw=3)


def _head_front(g, expr, t, look=(0, 0), ear=0.0, open_=0.0, col=RAT, tilt=0.0):
    with g.at(0, 0, tilt):
        for sx in (-1, 1):                                    # big round ears
            with g.at(sx * 62, -58, sx * (0.25 + 0.2 * ear)):
                g.circle(0, 0, 44, col["fur"], INK, lw=LW)
                g.circle(0, 2, 28, col["pink"], None)
        g.path("M-70 -10 Q-72 -78 0 -80 Q72 -78 70 -10 Q60 40 0 58 Q-60 40 -70 -10 Z", col["fur"], INK, lw=LW)
        g.ellipse(0, 22, 40, 26, col["light"], None)
        _eye(g, -28, -22, 17, expr, t, look)
        _eye(g, 28, -22, 17, expr, t, look)
        brow = {"shock": -14, "panic": -16, "smug": 6, "deadpan": 2, "grin": -4}.get(expr, 0)
        for sx in (-1, 1):
            inner = brow + (8 if expr == "panic" else 0) * 0
            g.line(f"M{sx * 14} {-46 + (brow if expr != 'smug' or sx < 0 else -6)} L{sx * 40} {-50 + brow * 0.6}", INK, w=6)
        g.ellipse(0, 6, 13, 9, col["pink"], INK, lw=4)       # nose
        for sx in (-1, 1):
            for k in (-1, 1):
                g.line(f"M{sx * 30} {12 + k * 6} L{sx * 82} {4 + k * 14}", INK, w=3, a=0.85)
        _mouth_front(g, expr, open_)


def _stump(g, x, y, ang=0.0, col=RAT, plaster=True):
    """Tail-less behind: a short rounded pink stump with a little cross plaster (cartoon, no blood)."""
    with g.at(x, y, ang):
        g.path("M0 -12 Q-26 -14 -30 0 Q-26 14 0 12 Z", col["pink"], INK, lw=5)
        if plaster:
            g.rc(-16, 0, 30, 11, "#F4E4C8", INK, lw=3, r=3, rot=0.6)
            g.rc(-16, 0, 30, 11, "#F4E4C8", INK, lw=3, r=3, rot=-0.6)


def rat_side(g, x, y, s=1.0, t=0.0, flip=False, run=0.0, tail=1.0, expr="grin", col=RAT, seed=0.0, look=(1.0, 0.0), skid=0.0, plaster=True):
    """Side-view rat facing right, feet at (x, y). run 0..1 gallop; skid 0..1 leans back with front paws braced."""
    T = t or 0.0
    with g.at(x, y, -0.25 * skid, -s if flip else s, s):
        ph = T * 18 + seed
        by = -62 - 10 * run * abs(math.sin(ph)) + 2 * math.sin(T * 3 + seed)
        stretch = 1 + 0.12 * run * math.sin(ph)

        def leg(lx, p, near, front):
            a = 0.8 * run * math.sin(ph + p) - (0.5 if front else -0.3) * skid
            c = col["fur"] if near else col["dark"]
            with g.at(lx, by + 22, a):
                g.limb([(0, 0), (4, 22), (2, 40 + by + 62)], c, 18 if near else 15, lw=5)
                g.ellipse(10, 40 + by + 62, 14, 7, col["pink"], INK, lw=4)
        leg(-58, math.pi, False, False); leg(48, 0.4, False, True)
        if tail > 0.02:                                        # long pink tail
            sw = math.sin(T * 5 + seed) * 18
            L = 170 * tail
            g.line(f"M-88 {by + 10} Q{-88 - L * 0.5} {by + 40 + sw} {-88 - L} {by - 10 - sw}", INK, w=17)
            g.line(f"M-88 {by + 10} Q{-88 - L * 0.5} {by + 40 + sw} {-88 - L} {by - 10 - sw}", col["pink"], w=10)
        else:
            _stump(g, -92, by + 4, 0.1, col, plaster)
        with g.at(0, by, 0, stretch, 1 / stretch):
            g.ellipse(0, 0, 98, 54, col["fur"], INK, lw=LW)
            g.ellipse(14, 24, 62, 20, col["light"], None)
        leg(-78, 0.0, True, False); leg(66, math.pi + 0.4, True, True)
        # head
        hx, hy = 92, by - 34
        with g.at(hx, hy, 0.12 * skid):
            g.circle(-26, -40, 34, col["fur"], INK, lw=LW)        # ear
            g.circle(-26, -38, 21, col["pink"], None)
            g.path("M-52 0 Q-52 -50 0 -50 Q36 -48 70 -6 Q84 8 70 18 Q40 34 0 32 Q-52 30 -52 0 Z", col["fur"], INK, lw=LW)
            g.ellipse(76, 6, 11, 9, col["pink"], INK, lw=4)       # nose
            for k in (-1, 1):
                g.line(f"M60 {14 + k * 4} L{116} {6 + k * 14}", INK, w=3, a=0.85)
            _eye(g, 18, -16, 14, expr, T, look, side=True)
            if expr in ("shock", "panic"):
                g.ellipse(46, 24, 11, 14, "#5A1E26", INK, lw=4)
            elif expr in ("grin", "happy", "wink"):
                g.path("M30 18 Q50 34 66 18", None, INK, lw=5)
            g.rect(52, 22, 9, 12, col["tooth"], INK, lw=3)


def rat_front(g, x, y, s=1.0, t=0.0, expr="grin", pose="idle", tail=0.0, col=RAT, look=(0.0, 0.0), open_=0.0, k=1.0, tilt=0.0, plaster=True,
              hop=0.0):
    """Upright rat facing the camera, feet at (x, y), ~300 units tall at s=1. pose blends via k (0 = idle, 1 = pose)."""
    T = t or 0.0
    with g.at(x, y - 60 * hop, 0, s, s):
        bob = 3 * math.sin(T * 3.1)
        if tail > 0.02:
            sw = math.sin(T * 4) * 20
            g.line(f"M30 -40 Q{140} {-10 + sw} {170} {-120 - sw}", INK, w=17)
            g.line(f"M30 -40 Q{140} {-10 + sw} {170} {-120 - sw}", col["pink"], w=10)
        else:
            _stump(g, 58, -40, 3.0, col, plaster)
        for sx in (-1, 1):                                    # feet
            g.ellipse(sx * 36, -6, 30, 13, col["pink"], INK, lw=5)
        g.path(f"M-70 -40 Q-84 {-140 + bob} -50 {-190 + bob} L50 {-190 + bob} Q84 {-140 + bob} 70 -40 Q0 -12 -70 -40 Z", col["fur"], INK, lw=LW)
        g.ellipse(0, -100 + bob, 44, 58, col["light"], None)
        kk = ease_io(clamp(k))

        def arm(sx, pose_):
            sh = (sx * 52, -170 + bob)
            targets = {"idle": (sx * 70, -100), "wave": (sx * 96, -270 + 18 * math.sin(T * 14)), "salute": (sx * -6, -268),
                       "thumbs": (sx * 104, -150), "shrug": (sx * 120, -200), "hips": (sx * 84, -110), "coin": (sx * 40, -150),
                       "cheer": (sx * 90, -300)}
            tx, ty = targets.get(pose_, targets["idle"])
            ix, iy = targets["idle"]
            hx, hy = ix + (tx - ix) * kk, iy + (ty - iy) * kk
            ex, ey = (sh[0] + hx) / 2 + sx * 22, (sh[1] + hy) / 2 + 10
            g.limb([sh, (ex, ey), (hx, hy)], col["fur"], 20, lw=5)
            g.circle(hx, hy, 14, col["pink"], INK, lw=4)
            if pose_ == "thumbs" and kk > 0.5:
                g.rc(hx, hy - 20, 9, 22, col["pink"], INK, lw=3, r=4)
            if pose_ == "coin" and kk > 0.5:
                g.circle(hx, hy - 24, 22, "#D9A13A", INK, lw=5)
                g.circle(hx, hy - 24, 12, None, "#A87420", lw=3)
        left = pose if pose in ("shrug", "hips", "cheer") else "idle"
        up = ("wave", "salute", "cheer")
        if left not in up: arm(-1, left)
        if pose not in up: arm(1, pose)
        with g.at(0, -230 + bob):
            _head_front(g, expr, T, look, open_=open_, col=col, tilt=tilt)
        if left in up: arm(-1, left)
        if pose in up: arm(1, pose)


def tail_pile(g, x, y, n=40, s=1.0, seed=3, k=1.0, col=RAT):
    """Heap of loose pink tails (rounded noodle strings), bottom centre at (x, y). k grows the heap (count + height)."""
    r = rnd(seed).random
    m = max(0, int(n * clamp(k)))
    hk = 0.35 + 0.65 * ease_out(clamp(k))
    with g.at(x, y, 0, s, s):
        g.ellipse(0, 6, 230 * hk, 22, INK, None, a=0.16)
        for i in range(m):
            u = i / max(1, n)
            yy = -170 * hk * u * (0.6 + 0.4 * r())
            spread = 220 * hk * (1 - 0.8 * u)
            x0 = (r() - 0.5) * 2 * spread
            a = r() * math.tau
            L = 90 + 50 * r()
            c = math.cos(a); sn = math.sin(a) * 0.45
            x1, y1 = x0 + L * c, yy + L * sn
            cx, cy = (x0 + x1) / 2 + (r() - 0.5) * 70, (yy + y1) / 2 - 30 * r()
            d = f"M{x0:.0f} {yy:.0f} Q{cx:.0f} {cy:.0f} {x1:.0f} {y1:.0f}"
            g.line(d, INK, w=15)
            g.line(d, col["pink"] if i % 3 else col["pink_d"], w=9)


def crate_eyes(g, x, y, t, n=3, seed=1, w=140, h=60, a=1.0):
    """Pairs of round eyes glinting and blinking in a dark crate gap centred at (x, y)."""
    r = rnd(seed).random
    for i in range(n):
        ex, ey = x + (r() - 0.5) * w, y + (r() - 0.5) * h
        bl = (t * 0.9 + r() * 3) % 2.6 < 0.14
        for sx in (-1, 1):
            if bl:
                g.line(f"M{ex + sx * 11 - 6} {ey} l 12 0", "#FFE9A8", w=4, a=a)
            else:
                g.circle(ex + sx * 11, ey, 6, "#FFE9A8", None, a=a)
                g.circle(ex + sx * 11 + 1, ey + 1, 2.5, INK, None, a=a)

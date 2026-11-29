"""A-036 "This Doctor Cracked One Hand 36,500 Times to Test a Myth" — standalone Short, Style T (3D toon plates + cast v2.2), 1080x1920.
python episodes/A-036-knuckle-test/make.py sheet|qa|still <t> <out>|anim|render
Plates: plates.py (lib/sets36.py) — Kaggle finals in renders/plates, local previews in plates_lo. No word captions (owner 22 Nov): short labels only.
Story: Mum's warning (kitchen) -> one-hand test (office, 50-year time-lapse) -> X-ray verdict -> bigger studies (hall) -> MRI + joint bubble -> loop.
"""
import os, sys, math
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *
from cast2_flat import char2, pose_at
import cairocffi as _cairo

COBALT, ROSE, BUTTER, TAUPE, ICE = "#2F5DA8", "#D98B8B", "#F6E7B0", "#8C7B70", "#9BE7F0"
NAVY = "#14254A"
SKIN = "#EDC3A2"
PL_DIR = EP / "renders" / "plates" if (EP / "renders" / "plates" / "kitchen_bg.png").exists() else EP / "plates_lo"
_PL = {}


def plate(g, key, a=1.0, s=1.0, x=0.0, y=0.0):
    """3D plate over the whole frame in world space (the 2D camera moves over it)."""
    if a <= 0: return
    if key not in _PL:
        _PL[key] = _cairo.ImageSurface.create_from_png(str(PL_DIR / f"{key}.png"))
    im = _PL[key]
    k = W / im.get_width() * s
    c = g.c
    c.save(); c.translate(x - (s - 1) * W / 2, y - (s - 1) * H / 2); c.scale(k, k)
    c.set_source_surface(im, 0, 0); c.get_source().set_filter(_cairo.FILTER_GOOD)
    c.paint_with_alpha(a) if a < 1 else c.paint()
    c.restore()


def wd(c, word, n=0, frac=0.5):
    try:
        return c.w(word, n)
    except Exception:
        return c.T * frac


def label(g, txt, x, y, size, k=1.0, col=ICE, stroke=COBALT, rot=-0.03):
    if k <= 0: return
    with g.screen():
        g.text(txt, x, y, size, col, stroke=stroke, sw=size * 0.2, depth=size * 0.07, sc=k, rot=rot)


def pops(g, x, y, t, t0, r=60, col=ICE, n=6):
    """Crack burst: short lines flying out from a knuckle at t0."""
    k = seg(t, t0, 0.35)
    if k <= 0 or k >= 1: return
    for i in range(n):
        a = i / n * TAU + 0.4
        r0, r1 = r * (0.4 + 0.9 * k), r * (0.8 + 1.4 * k)
        g.line(f"M{x + r0 * math.cos(a):.1f} {y + r0 * math.sin(a):.1f} L{x + r1 * math.cos(a):.1f} {y + r1 * math.sin(a):.1f}",
               col, w=10 * (1 - k) + 3, a=1 - k)


# ------------------------------------------------------------------ big drawn hands (inserts)
def finger(g, x, y, ang, L, wdt, bend, skin, xray=False):
    """One finger from the knuckle (x, y) pointing at angle ang (rad), 2 segments; bend (rad) curls the tip."""
    pts = [(x, y)]
    a = ang
    for i, l in enumerate((L * 0.55, L * 0.45)):
        a += bend * (i + 1) * 0.5
        x, y = x + l * math.cos(a), y + l * math.sin(a)
        pts.append((x, y))
    d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    if xray:
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            g.line(f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}", "#EAFBFF", w=wdt * 0.42, a=0.95)
            g.circle(x0, y0, wdt * 0.3, "#FFFFFF", None, a=0.9)
        return pts
    g.line(d, INK, w=wdt + 12)
    g.line(d, skin, w=wdt)
    g.circle(pts[1][0], pts[1][1], wdt * 0.12, shade(skin, 0.82), None)
    return pts


def hand(g, cx, cy, s=1.0, side=1, bend=0.0, skin=SKIN, xray=False, glow=0.0, rot=0.0, cuff="#FBFAF6", knit=BUTTER):
    """Back of a hand, fingers up. side=+1 right hand (thumb on the left of the picture), -1 left hand. Returns knuckle points."""
    with g.at(cx, cy, rot, s):
        if glow > 0:
            g.glow(0, -120, 360, ICE, a=0.55 * glow)
        if xray:
            g.ellipse(0, 40, 150, 175, "#24406E", None, a=0.55)
            for i in range(4):
                x0 = -84 + i * 56
                g.line(f"M{x0 * 0.55:.1f} 190 L{x0:.1f} -40", "#EAFBFF", w=26, a=0.9)
        else:
            g.rc(0, 330, 196, 260, skin, INK, lw=12, r=30)                 # wrist
            g.rc(0, 520, 270, 260, cuff, INK, lw=12, r=26)                 # shirt / coat cuff
            if knit:
                g.rc(0, 700, 300, 200, knit, INK, lw=12, r=20)             # knit sleeve beyond the cuff
            g.path("M-130 -50 Q-140 120 -90 220 L90 220 Q140 120 130 -50 Q0 -90 -130 -50 Z", skin, INK, lw=12)
        kn = []
        for i in range(4):
            x0 = -96 + i * 64
            L = (150, 175, 165, 130)[i if side > 0 else 3 - i]
            a = -math.pi / 2 + (i - 1.5) * 0.08
            pts = finger(g, x0, -40, a, L, 54, bend * (1 if i % 2 == 0 else 0.85), skin, xray)
            kn.append((x0, -40))
        # thumb
        tx = -140 * side
        th = finger(g, tx, 90, math.pi / 2 + side * 2.2, 120, 58, 0.25 * bend * side, skin, xray)
        if not xray:
            for x0, y0 in kn:
                g.path(f"M{x0 - 14} {y0 + 10} Q{x0} {y0 - 2} {x0 + 14} {y0 + 10}", None, shade(skin, 0.7), lw=6)
    return [(cx + (x * math.cos(rot) - y * math.sin(rot)) * s, cy + (x * math.sin(rot) + y * math.cos(rot)) * s) for x, y in kn]


def blur_bg(g, key, dark=0.45, col=NAVY, s=1.25):
    plate(g, key, s=s)
    with g.screen():
        g.rect(-40, -40, W + 80, H + 80, col, None, a=dark)


def check(g, x, y, k, good=True, r=70):
    if k <= 0: return
    with g.screen():
        with g.at(x, y, 0, back_out(clamp(k), 2.0)):
            g.circle(0, 0, r, "#3FBF7F" if good else "#D64A3B", INK, lw=10)
            if good:
                g.line(f"M{-r * 0.45} 0 L{-r * 0.1} {r * 0.35} L{r * 0.5} {-r * 0.35}", "#FFFFFF", w=r * 0.22)
            else:
                g.line(f"M{-r * 0.38} {-r * 0.38} L{r * 0.38} {r * 0.38} M{r * 0.38} {-r * 0.38} L{-r * 0.38} {r * 0.38}", "#FFFFFF", w=r * 0.22)


# ------------------------------------------------------------------ shots
V = Video(EP, title=("ARTHRITIS?",), keys=set(), gap=0.12, music="curious/onion_capers", amb="amb_kitchen", title_out=1.45, badge=0.7, captions=False)
V.title_y = 0.155

HAL = (680, 1560, 960)        # kitchen: x, feet y, height
MUM = (310, 1470, 840)


def kitchen(c, g, crack_t=(0.0,), hal_expr="smug", mum_expr="shocked", mum_pose="wag", push_k=None):
    plate(g, "kitchen_bg")
    t = c.t
    pk = 0.0
    for t0 in crack_t:
        if t0 - 0.25 <= t <= t0 + 0.45:
            pk = max(pk, 1 - abs(t - t0) / 0.45)
    pose = ("clasp", "push", clamp(pk * 1.6)) if push_k is None else push_k
    mx, my, mh = MUM
    char2(g, "mum", mx, my, mh, mum_expr, "hip" if mum_pose == "wag" else "down", mum_pose, t=c.gt)
    hx, hy, hh = HAL
    char2(g, "hal_young", hx, hy, hh, hal_expr, pose, pose, t=c.gt, view="front", squash=-0.015 * pk)
    plate(g, "kitchen_fg")
    for t0 in crack_t:
        pops(g, hx, hy - hh * 0.62, t, t0 + 0.02, r=70)


def k_hook(g, c):
    kitchen(c, g, crack_t=(0.0, wd(c, "knuckles") + 0.05), mum_expr="shocked")


def k_warn(g, c):
    kitchen(c, g, crack_t=(), hal_expr="bored", mum_expr="angry", mum_pose=pose_at(c.t, [(0, "down"), (0.15, "wag")]),
            push_k="down")
    # the wag: a little side-to-side tick drawn as motion marks by the finger
    mx, my, mh = MUM
    k = 0.5 + 0.5 * math.sin(c.t * 14)
    g.line(f"M{mx + 150} {my - mh * 1.02} q 20 -10 40 0", INK, w=7, a=0.6 * k)


def k_loop(g, c):
    kitchen(c, g, crack_t=(wd(c, "left") - 0.1, c.T - 0.25), mum_expr="suspicious")


def office(g, c, era=0.0, hal="hal_young", expr="smug", pl="down", pr="down", cal=None):
    """era 0 = day/young, 1 = dusk/old (crossfade)."""
    plate(g, "office_day_bg")
    plate(g, "office_dusk_bg", a=clamp(era))
    if cal:
        with g.at(0, 0):
            g.text(cal, 728, 1130, 54, COBALT, stroke=None, font="Lilita One")
    if era < 0.5:
        char2(g, "hal_young", 540, 1640, 1080, expr, pl, pr, t=c.gt, a=1.0)
    if era > 0.35:
        char2(g, "hal_old", 540, 1640, 1080, expr, pl, pr, t=c.gt, a=clamp((era - 0.35) / 0.3))
    plate(g, "office_day_fg")
    plate(g, "office_dusk_fg", a=clamp(era))


def o_test(g, c):
    # his LEFT hand = the screen-right arm (he faces us)
    office(g, c, expr="smug", pl="hip", pr=pose_at(c.t, [(0, "down"), (wd(c, "himself") - 0.3, "up")]))
    if c.t > wd(c, "himself"):
        x, y = 540 + 175, 1640 - 1080 * 0.98
        g.glow(x, y, 120, ICE, a=0.5 * ease_out(seg(c.t, wd(c, "himself"), 0.3)))


def o_years(g, c):
    era = ease_io(seg(c.t, 0.25, c.T - 0.6))
    yrs = int(round(50 * era))
    office(g, c, era=era, expr="deadpan", pl="down", pr="down", cal=None)
    # calendar page flips (paper rectangles flying off the wall calendar)
    for i in range(10):
        k = seg(c.t, 0.25 + i * (c.T - 0.8) / 10, 0.5)
        if 0 < k < 1:
            with g.at(728 + 260 * k, 1080 - 380 * k + 300 * k * k, 1.6 * k):
                g.rc(0, 0, 120, 150, "#FBF6EA", INK, lw=5, a=1 - k)
    label(g, f"{yrs} YEARS", W / 2, 470, 150, k=pop(c.t, 0.05, 0.3))


def h_left(g, c):
    blur_bg(g, "office_day_bg")
    b = 0.55 * (0.5 + 0.5 * math.sin(c.t * 9.0)) if c.t < wd(c, "Twice") else 0.55 * (0.5 + 0.5 * math.sin(c.t * 18))
    kn = hand(g, 540, 1180, 1.65, side=-1, bend=b, glow=1.0)
    for i, t0 in enumerate((wd(c, "left") + 0.05, wd(c, "Twice") + 0.05, wd(c, "day"))):
        x, y = kn[(i * 2 + 1) % 4]
        pops(g, x, y, c.t, t0, r=60)
    label(g, "LEFT", W / 2, 420, 140, k=pop(c.t, wd(c, "left") - 0.1))
    label(g, "2× A DAY", W / 2, 1690, 120, k=pop(c.t, wd(c, "Twice") - 0.1), col=BUTTER)


def h_right(g, c):
    blur_bg(g, "office_day_bg", dark=0.62)
    hand(g, 540, 1180, 1.65, side=1, bend=0.0)
    label(g, "RIGHT", W / 2, 420, 140, k=pop(c.t, 0.05), col=BUTTER)
    check(g, 790, 760, pop(c.t, wd(c, "Never") - 0.05, 0.3), good=False, r=90)


def h_count(g, c):
    blur_bg(g, "office_dusk_bg")
    b = 0.55 * (0.5 + 0.5 * math.sin(c.t * 16))
    kn = hand(g, 540, 1240, 1.5, side=-1, bend=b, glow=0.8, skin="#E8BC9C", cuff="#F4F1EA", knit=None)
    for i in range(8):
        t0 = 0.12 + i * 0.22
        x, y = kn[i % 4]
        pops(g, x, y, c.t, t0, r=55)
    n = int(36500 * ease_out(seg(c.t, 0.05, max(0.6, wd(c, "cracks") - 0.05))))
    label(g, f"{n:,}", W / 2, 470, 190, k=pop(c.t, 0.02, 0.3))


def xray_films(g, k=1.0, marks=(0, 0), t=0.0):
    """Two X-ray hands on the lightbox panels (left = cracked hand, right = never)."""
    if k <= 0: return
    with g.group(alpha=k):
        hand(g, 372, 960, 0.62, side=-1, xray=True)
        hand(g, 735, 960, 0.62, side=1, xray=True)
    check(g, 372, 700, marks[0], r=62)
    check(g, 735, 700, marks[1], r=62)


def x_compare(g, c):
    plate(g, "xray")
    xray_films(g, k=ease_out(seg(c.t, 0.25, 0.4)))
    char2(g, "hal_old", 150, 1980, 1180, "suspicious", "down", "point", t=c.gt)


def x_verdict(g, c):
    plate(g, "xray")
    xray_films(g, marks=(pop(c.t, wd(c, "No") + 0.1), pop(c.t, wd(c, "either") + 0.05)))
    label(g, "NO ARTHRITIS", W / 2, 1450, 118, k=pop(c.t, wd(c, "arthritis") - 0.05), col=BUTTER)


def hall(g, c):
    plate(g, "hall")
    # the screen: 215 people -> no link
    k = ease_out(seg(c.t, 0.1, 0.9))
    sx0, sy0 = 270, 300
    for i in range(215):
        r_, q = divmod(i, 22)
        if i / 215 > k: break
        x, y = 318 + q * 21, 748 + r_ * 25
        g.circle(x, y, 8, COBALT if i % 3 else ROSE, None)
    label(g, "215 PEOPLE", W / 2, 620, 110, k=pop(c.t, 0.25))
    check(g, W / 2 - 250, 1190, pop(c.t, wd(c, "Same") - 0.05), r=85)
    label(g, "NO LINK", W / 2 + 70, 1190, 130, k=pop(c.t, wd(c, "answer") - 0.05), col=BUTTER)


def mri(g, c):
    plate(g, "mri")
    # scanner running: the bore ring pulses ice blue
    k = 0.5 + 0.5 * math.sin(c.t * 7.0)
    g.glow(668, 880, 230, ICE, a=0.25 + 0.3 * k)
    label(g, "2015 · MRI", W / 2, 420, 100, k=pop(c.t, wd(c, "MRI") - 0.1), col=BUTTER)


def joint(g, c, k_open, k_bubble, timer=None):
    plate(g, "joint_closed", s=1.0 + 0.04 * c.u)
    plate(g, "joint_bubble", a=clamp(k_bubble), s=1.0 + 0.04 * c.u)
    if timer is not None:
        with g.screen():
            x, y = W / 2, 1600
            g.circle(x, y, 110, "#FBF6EA", INK, lw=12)
            n = max(2, int(48 * timer))
            pts = [(x, y)] + [(x + 106 * math.sin(timer * TAU * i / n), y - 106 * math.cos(timer * TAU * i / n)) for i in range(n + 1)]
            g.poly(pts, ICE, None)
            g.line(f"M{x} {y} L{x + 90 * math.sin(timer * TAU):.1f} {y - 90 * math.cos(timer * TAU):.1f}", INK, w=12)
            g.rc(x, y - 130, 40, 24, INK, None)


def j_pull(g, c):
    joint(g, c, 0, 0)
    label(g, "?", W / 2, 960, 220, k=pop(c.t, 0.05) * (1 - seg(c.t, c.T - 0.2, 0.2)), col=BUTTER)
    # pull arrows
    k = ease_out(seg(c.t, 0.05, 0.5))
    for sgn in (-1, 1):
        y0 = 960 + sgn * 360
        g.line(f"M{W / 2 + 330} {y0} L{W / 2 + 330} {y0 + sgn * 160 * k}", BUTTER, w=24, a=k)
        g.poly([(W / 2 + 330 - 34, y0 + sgn * 160 * k), (W / 2 + 330 + 34, y0 + sgn * 160 * k), (W / 2 + 330, y0 + sgn * (160 * k + 50))], BUTTER, INK, lw=6, a=k)


def j_bubble(g, c):
    kb = clamp(seg(c.t, 0.0, 0.08))
    joint(g, c, 1, kb)
    if c.t < 0.45:
        g.circle(W / 2, 960, 60 + 900 * seg(c.t, 0.0, 0.45), None, "#FFFFFF", lw=16, a=1 - seg(c.t, 0.0, 0.45))
    label(g, "POP!", W / 2 + 250, 760, 130, k=pop(c.t, 0.03, 0.25) * (1 - seg(c.t, c.T - 0.25, 0.25)), col=BUTTER)


def j_wait(g, c):
    kb = 1 - ease_io(seg(c.t, 0.4, c.T - 0.4))
    joint(g, c, 1, kb, timer=ease_io(seg(c.t, 0.2, c.T - 0.3)))
    label(g, "20 MIN", W / 2, 420, 150, k=pop(c.t, wd(c, "twenty") - 0.1))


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


S("H1", (0, 1), k_hook, [(0.0, "knuckle_crack", 0.9), ("knuckles", "finger_crack", 0.6)], cam=cpush(1.0, 1.06, (600, 900)), tr="cut", name="hook")
S("L01", (0, "So"), k_warn, [(0.1, "tap_table", 0.25)], cam=cpush(1.12, 1.18, (380, 900)))
S("L01", ("So", 1), o_test, [("himself", "cloth_rustle", 0.3)], cam=cpush(1.0, 1.08, (540, 900)), amb="amb_office", tr="cut")
S("L02", (0, 1), h_left, [("left", "knuckle_crack", 0.7), ("Twice", "finger_crack", 0.5)], cam=cpush(1.0, 1.05), amb="amb_office")
S("L03", (0, 1), h_right, [("Never", "tap_table", 0.35)], cam=cpush(1.04, 1.0))
S("L04", (0, 1), o_years, [(0.25, "page_flip", 0.4), (0.9, "page_flip", 0.3), ("years", "clock_tick", 0.35)], cam=still(540, 960, 1.035), tr="cut")
S("L05", (0, 1), h_count, [(0.12, "finger_crack", 0.55), ("cracks", "knuckle_crack", 0.6)], cam=cpush(1.0, 1.07))
S("L06", (0, 1), x_compare, [(0.25, "switch_light", 0.45), (0.5, "paper_rustle", 0.3)], cam=cpush(1.0, 1.05, (520, 960)), amb="amb_hospital", tr="cut")
S("L07", (0, 1), x_verdict, [("No", "tap_glass", 0.35), ("either", "tap_glass", 0.3)], cam=cpush(1.08, 1.16, (550, 960)))
S("L08", (0, 1), hall, [(0.1, "page_flip", 0.3), ("Same", "hand_clap", 0.25)], cam=cpush(1.1, 1.16, (540, 1010)), amb="amb_classroom", tr="cut")
S("L09", (0, "pull"), mri, [], cam=cpush(1.0, 1.08, (480, 1000)), amb="amb_hospital", tr="cut")
S("L09", ("pull", "bubble"), j_pull, [("pull", "rope_stretch", 0.35)], cam=cpush(1.0, 1.06), amb="amb_room_quiet", tr="cut")
S("L09", ("bubble", 1), j_bubble, [(0.0, "pop_cork", 0.55), (0.02, "bubbles_water", 0.25)], cam=cpush(1.06, 1.14))
S("L10", (0, 1), j_wait, [("twenty", "clock_tick", 0.4)], cam=cpush(1.0, 1.05))
S("L11", (0, "tell"), k_warn, [(0.1, "tap_table", 0.25)], cam=cpush(1.12, 1.18, (380, 900)), amb="amb_kitchen", tr="cut")
S("L11", ("tell", 1), k_loop, [("left", "knuckle_crack", 0.8)], cam=cpush(1.0, 1.06, (600, 900)), tr="cut", name="loop")
V.build()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if cmd == "sheet":
        V.sheet(str(EP / "animatic/sheet.jpg"), per_shot=1, cols=8, scale=0.2)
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
        V.render(str(EP / "final/A-036.mp4"))

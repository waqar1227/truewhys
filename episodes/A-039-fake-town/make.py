"""A-039 "The Fake Town That Accidentally Became Real" — NEW-2 Story Short, Style T (3D toon plates + acting cast v2.2), 1080x1920.
python episodes/A-039-fake-town/make.py sheet|qa|still <t> <out>|anim|render
Plates: plates.py (lib/sets39.py) — Kaggle finals in renders/plates, local previews in plates_lo. No word captions (owner 22 Nov): short labels only.
Story: pen stamps AGLOE (hook) -> copycats -> the trap town (initials) -> rival map shows Agloe -> Gotcha! -> lawyers: it's real ->
the business named after the map -> his map (gasp) -> USGS list "not official" -> the trap caught itself -> loop to the pen.
"""
import os, sys, math
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *
from cast2_flat import char2, pose_at
import cairocffi as _cairo
import cast2
cast2.CAST["dot_map"] = dict(cast2.CAST["dot"], prop="roadmap")          # Dot holding up the gas-station road map
cast2.CAST["lawyer"] = dict(cast2.CAST["lawyer"], prop="briefcase")

OXB, OCHRE, SAGE, PLUM, PAPER = "#7A2631", "#C98B2B", "#5F7A6E", "#5E3A6E", "#DDE3C8"
OXB_D = "#4A1820"
PL_DIR = EP / "renders" / "plates" if (EP / "renders" / "plates" / "office_bg.png").exists() else EP / "plates_lo"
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


def tag(g, txt, x, y, size, k=1.0, col=PAPER, ink=OXB, rot=-0.025, road=True, t=0.0):
    """Map-style label: paper tag with an oxblood outline and a dotted road underline that draws itself (look.md)."""
    if k <= 0: return
    with g.screen():
        with g.at(x, y, rot, back_out(clamp(k), 1.6)):
            w_ = g.text_w(txt, size) + size * 0.7
            g.rc(0, 0, w_, size * 1.25, col, ink, lw=size * 0.09, r=size * 0.18)
            g.text(txt, 0, size * 0.04, size, ink, stroke=None)
            if road:
                u = ease_out(clamp(k * 1.4 - 0.3))
                g.line(f"M{-w_ / 2 + size * 0.3:.0f} {size * 0.85:.0f} L{-w_ / 2 + size * 0.3 + (w_ - size * 0.6) * u:.0f} {size * 0.85:.0f}",
                       OCHRE, w=size * 0.12, dash=([size * 0.22, size * 0.18], 0))


def hook_text(g, txt, k, y=300):
    if k <= 0: return
    with g.screen():
        g.text(txt, W / 2, y, 150, OCHRE, stroke=OXB_D, sw=30, depth=10, sc=back_out(clamp(k), 1.8), rot=-0.03)


def stamp(g, txt, x, y, size, k, rot=-0.18, col=OXB):
    """Rubber-stamp mark: slams in big, lands with a slight bounce, inky double border."""
    if k <= 0: return
    s = 1 + 1.6 * (1 - ease_out(clamp(k * 1.8)))
    a = clamp(k * 4)
    with g.screen():
        with g.at(x, y, rot, s):
            w_ = g.text_w(txt, size) + size * 0.8
            g.rc(0, 0, w_, size * 1.5, None, col, lw=size * 0.12, r=size * 0.12, a=a * 0.92)
            g.rc(0, 0, w_ - size * 0.32, size * 1.18, None, col, lw=size * 0.05, r=size * 0.08, a=a * 0.92)
            g.text(txt, 0, size * 0.05, size, col, stroke=None, a=a * 0.92)
            rr = rnd(7).random
            for i in range(26):                        # ink speckle gaps
                g.circle((rr() - 0.5) * w_, (rr() - 0.5) * size * 1.3, size * 0.05 * rr(), PAPER, None, a=a * 0.8)


# ------------------------------------------------------------------ the map (drawn over the blank sheet of plate table_day)
# sheet in design units: x 234..846, y 418..1502 (camera straight down, 695 px per metre)
DOT = (585, 985)          # the crossroads where AGLOE goes
ROADS = [
    "M600 418 C590 560 610 700 590 840 C575 940 590 1000 585 1060 C580 1180 620 1320 600 1502",        # main road (the dirt road)
    "M234 1000 C330 990 440 1000 585 985 C700 975 780 990 846 970",                                      # the lane
    "M234 620 C350 640 430 700 520 760 C560 790 580 820 590 840",
    "M846 640 C760 700 700 760 640 900",
    "M234 1300 C330 1280 420 1300 600 1340",
    "M700 1502 C720 1400 760 1300 846 1240",
]
RIVER = "M234 520 C330 560 380 470 470 500 C560 530 620 470 700 520 C760 560 800 520 846 540"
TOWNS = [(470, 560, "o"), (720, 760, "o"), (360, 1290, "o"), (760, 1300, "o"), (420, 760, "o")]


def map_lines(g, roads_k=1.0, dot_k=0.0, name_k=0.0, name="AGLOE", rival=False, ink=OXB):
    road_col = "#9A6A2A" if rival else OCHRE
    g.line(RIVER, "#7F9CB0", w=16, a=0.8)
    for i, d in enumerate(ROADS):
        u = clamp(roads_k * 1.4 - i * 0.08)
        if u <= 0: continue
        g.line(path_part(d, 0, u), shade(road_col, 0.75), w=26 if i < 2 else 18)
        g.line(path_part(d, 0, u), road_col, w=16 if i < 2 else 10)
    for x, y, _ in TOWNS:
        g.circle(x, y, 13, ink, None)
        for j in range(3):                                # fake place names as small grey squiggles (unreadable on purpose)
            g.line(f"M{x + 22} {y - 12 + j * 9} l {28 - j * 6} 0", "#8E9480", w=4)
    if dot_k > 0:
        r = 22 * back_out(clamp(dot_k), 2.2)
        g.circle(*DOT, r + 8, PAPER, None)
        g.circle(*DOT, r, ink, INK, lw=5)
    if name_k > 0:
        n = max(1, int(round(len(name) * clamp(name_k))))
        g.text(name[:n], DOT[0] + 92, DOT[1] - 34, 50, ink, stroke=None, anchor="m")


def map_table(g, c, roads_k=1.0, dot_k=1.0, name_k=1.0, rival=False):
    plate(g, "table_day")
    if rival:                                           # the rival's map: a slightly different paper + fold lines
        g.rect(240, 424, 600, 1072, "#E4E2C6", None, a=0.9)
        for x in (440, 640):
            g.line(f"M{x} 424 L{x} 1496", "#BDBBA0", w=5)
        for y in (780, 1140):
            g.line(f"M240 {y} L840 {y}", "#BDBBA0", w=5)
    map_lines(g, roads_k, dot_k, name_k, rival=rival)


def pen(g, x, y, lift=0.0, rot=0.55, s=1.0):
    """Giant fountain pen: nib tip at (x, y), lifted by `lift` (design units), barrel to the upper right."""
    with g.at(x, y - lift, rot, s):
        g.ellipse(26, 40 + lift * 0.0, 70, 18, INK, None, a=0.18 * clamp(1 - lift / 300))   # contact shadow
        g.path("M0 0 L-34 -150 Q0 -175 34 -150 Z", "#D9B85A", INK, lw=9)                      # nib
        g.line("M0 -10 L0 -120", INK, w=6)
        g.circle(0, -122, 9, INK, None)
        g.rc(0, -235, 92, 150, "#2A1C1E", INK, lw=9, r=14)                                     # grip section
        g.rc(0, -560, 112, 520, OXB, INK, lw=9, r=40)                                          # barrel
        g.rc(0, -330, 120, 34, "#D9B85A", INK, lw=7, r=8)                                      # gold band
        g.line("M-30 -780 L-30 -360", shade(OXB, 1.35), w=14, a=0.55)                          # highlight


def ink_splash(g, x, y, t, t0, r=90):
    k = seg(t, t0, 0.4)
    if k <= 0 or k >= 1: return
    for i in range(10):
        a = i / 10 * TAU + 0.3
        rr = r * (0.5 + 1.1 * ease_out(k))
        g.circle(x + rr * math.cos(a), y + rr * math.sin(a) * 0.8, 9 * (1 - k) + 2, OXB, None, a=1 - k)
    g.circle(x, y, r * 0.6 * ease_out(k) + 10, None, INK, lw=6 * (1 - k), a=(1 - k) * 0.6)


# ------------------------------------------------------------------ characters + places
def office_wide(g, c, otis=None, pip=None, fg=True, window=None):
    plate(g, "office_bg")
    if window:
        window(g, c)
    if pip:
        char2(g, "pip", *pip[0], **pip[1])
    if otis:
        char2(g, "otis", *otis[0], **otis[1])
    if fg:
        plate(g, "office_fg")


def office_med(g, c, otis=None, pip=None):
    plate(g, "officemed_bg")
    if pip:
        char2(g, "pip", *pip[0], **pip[1])
    if otis:
        char2(g, "otis", *otis[0], **otis[1])
    plate(g, "officemed_fg")


OT_MED = (560, 1720, 1250)     # officemed: Otis behind his desk (feet hidden), x, feet y, height
PIP_MED = (215, 1760, 1180)
OT_WIDE = (540, 1500, 760)     # office wide: Otis standing in front of the desk area (full body)


def copycat(g, c):
    """A shadowy copycat in a hat peeking through the office window, tracing (humour)."""
    k = ease_out(seg(c.t, 0.35, 0.5)) * (1 - ease_in(seg(c.t, c.T - 0.35, 0.3)))
    if k <= 0: return
    x, y = 880 + 30 * (1 - k), 880
    with g.clip(rect=(768, 708, 210, 286)), g.at(x, y, 0, 0.62), g.at(-x, -y):
        g.ellipse(x, y + 120, 105, 150, "#2C2440", None, a=0.92 * k)          # shoulders
        g.circle(x, y - 10, 62, "#2C2440", None, a=0.92 * k)                  # head
        g.rc(x, y - 72, 170, 22, "#2C2440", None, r=8, a=0.92 * k)            # hat brim
        g.rc(x, y - 110, 100, 70, "#2C2440", None, r=14, a=0.92 * k)          # hat crown
        g.circle(x - 22, y - 12, 9, "#FFE9A8", None, a=k)                     # eyes glint
        g.circle(x + 14, y - 12, 9, "#FFE9A8", None, a=k)
        px = x - 70 + 20 * math.sin(c.t * 12)                                 # tracing pencil wiggle
        g.line(f"M{px:.0f} {y + 90} l -26 60", OCHRE, w=12, a=k)


def road_scene(g, c, key, s=1.0):
    plate(g, key, s=s)


def crow(g, x, y, t, caw_t=None, s=1.0, flip=False):
    """Small toon crow on the signpost; beak opens on the caw."""
    with g.at(x, y, 0, -s if flip else s, s):
        g.ellipse(0, 0, 46, 30, "#1E1A24", INK, lw=5)
        g.circle(36, -26, 20, "#1E1A24", INK, lw=5)
        g.path("M-40 -6 L-78 -20 L-70 6 Z", "#1E1A24", INK, lw=5)
        open_ = 0.0 if caw_t is None else (1 - abs(t - caw_t - 0.15) / 0.15 if abs(t - caw_t - 0.15) < 0.15 else 0)
        g.path(f"M52 -28 L80 {-24 - 10 * open_:.1f} L54 -20 Z", OCHRE, INK, lw=4)
        g.path(f"M52 -20 L78 {-16 + 8 * open_:.1f} L52 -16 Z", OCHRE, INK, lw=4)
        g.circle(42, -32, 4, "#FFFFFF", None)
        g.line("M-6 26 L-10 48 M10 26 L8 48", OCHRE, w=5)


def ledger(g, c, write_k=0.0, stamp_k=0.0):
    plate(g, "records")
    # handwritten entries (squiggles) on the left page, our new line at the bottom of the right page
    rr = rnd(3).random
    for i in range(8):
        y = 850 + i * 30
        g.line(f"M{262} {y} l {150 + rr() * 80:.0f} 0", "#6E6A80", w=5, a=0.75)
        if i < 5:
            g.line(f"M{575} {y} l {150 + rr() * 90:.0f} 0", "#6E6A80", w=5, a=0.75)
    if write_k > 0:
        txt = "AGLOE"
        n = max(1, int(math.ceil(len(txt) * clamp(write_k))))
        g.text(txt[:n], 660, 1012, 46, OXB_D, stroke=None, font="Lilita One")
        if write_k < 1:
            pen_x = 660 - g.text_w(txt, 46) / 2 + g.text_w(txt[:n], 46)
            with g.at(pen_x, 1018, 0.5, 0.3):
                g.rc(0, -300, 70, 520, INK, INK, lw=6, r=30)
    if stamp_k > 0:
        with g.at(0, 0):
            stamp(g, "NOT OFFICIAL", 700, 1085, 40, stamp_k, rot=-0.14)


# ------------------------------------------------------------------ shots
V = Video(EP, title=None, keys=set(), gap=0.12, music="curious/industrious_ferret", amb="amb_room_quiet", badge=0.7, captions=False)
V.music_changes = True       # one track (Industrious Ferret) that drops out on the hook, "Gotcha!", the gasp and the stamp, then resumes


def s_hook(g, c):
    """0.0: pen already plunging; 0.22 slam + AGLOE; dive into the dot at ~1.05; land on the real place."""
    t = c.t
    dive0 = min(1.05, c.T * 0.42)
    if t < dive0 + 0.35:
        map_table(g, c, roads_k=1.0, dot_k=seg(t, 0.2, 0.25), name_k=seg(t, 0.24, 0.3))
        lift = 150 * (1 - ease_in(seg(t, 0.0, 0.22))) + 120 * ease_out(seg(t, 0.45, 0.4))
        pen(g, DOT[0] + 4, DOT[1] - 6, lift=lift, s=1.35)
        ink_splash(g, *DOT, t, 0.22)
        if t > dive0:                                          # flash into the dot
            with g.screen():
                g.rect(0, 0, W, H, PAPER, None, a=ease_in(seg(t, dive0 + 0.1, 0.25)))
    else:
        u = seg(t, dive0 + 0.35, c.T - dive0 - 0.35)
        plate(g, "road_agloe_hi", s=1.0 + 0.55 * (1 - ease_out(u)))
        with g.screen():
            g.rect(0, 0, W, H, PAPER, None, a=1 - ease_out(seg(t, dive0 + 0.35, 0.25)))
    hook_text(g, "FAKE TOWN?", pop(t, -0.2, 0.28), y=290)


def s_problem(g, c):
    pr = pose_at(c.t, [(0, "thumb"), (wd(c, "problem") - 0.25, "down")])
    ex = "smug" if c.t < wd(c, "That") else ("suspicious" if c.t < wd(c, "problem") else "worried")
    office_med(g, c, otis=(OT_MED, dict(expr=ex, pose_l="down", pose_r=pr, t=c.gt, view="front")))


def s_nightmare(g, c):
    look = c.t > wd(c, "copycats") - 0.3
    office_wide(g, c, window=copycat,
                otis=((560, 1330, 600), dict(expr="worried" if look else "deadpan", pose_l="down", pose_r="explain" if look else "hold",
                                             t=c.gt, view="3q" if look else "front")),
                pip=((180, 1460, 640), dict(expr="curious", pose_l="down", pose_r="hold", t=c.gt)))
    tag(g, "COPYCATS", W / 2, 1640, 92, k=pop(c.t, wd(c, "copycats") - 0.05))


def s_trace(g, c):
    """Tracing paper slides over the map; a pencil copies the main road; the copy slides off beside it."""
    map_table(g, c, dot_k=0, name_k=0)
    k_in = ease_out(seg(c.t, 0.0, 0.45))
    k_tr = seg(c.t, 0.45, c.T - 0.7)
    with g.at(0, -1200 * (1 - k_in)):
        g.rect(250, 440, 580, 1040, "#F4F2EA", INK, lw=5, a=0.55)
        g.line(path_part(ROADS[0], 0, k_tr), "#4A4A58", w=10)
        g.line(path_part(ROADS[1], 0, clamp(k_tr * 1.2 - 0.2)), "#4A4A58", w=8)
        if 0 < k_tr < 1:
            px, py, _ = path_at(ROADS[0], k_tr)
            with g.at(px, py, 0.45, 0.6):
                g.rc(0, -260, 50, 460, OCHRE, INK, lw=7, r=10)
                g.path("M-25 -30 L0 0 L25 -30 Z", "#F3D9A8", INK, lw=6)


def s_shrug(g, c):
    office_med(g, c, otis=(OT_MED, dict(expr="bored", pose_l=pose_at(c.t, [(0, "down"), (0.2, "shrug")]),
                                        pose_r=pose_at(c.t, [(0, "down"), (0.2, "shrug")]), t=c.gt)))
    tag(g, "= REAL ROAD", W / 2, 520, 86, k=pop(c.t, wd(c, "real") - 0.05))


def s_plan(g, c):
    k = ease_out(seg(c.t, 0.0, 0.5))
    office_med(g, c, otis=(OT_MED, dict(expr="smug", pose_l="down", pose_r=pose_at(c.t, [(0, "down"), (0.35, "count")]), t=c.gt)),
               pip=((PIP_MED[0] - 260 * (1 - k), PIP_MED[1], PIP_MED[2]), dict(expr="suspicious", pose_l="down", pose_r="hip", t=c.gt)))


def s_empty_road(g, c):
    road_scene(g, c, "road_empty_eye")
    crow(g, 175, 470, c.t, caw_t=wd(c, "York") - 0.1, s=1.25)


def s_initials(g, c):
    """O.G.L. + E.A. fly onto the map and shuffle into AGLOE at the crossroads."""
    map_table(g, c, dot_k=1.0, name_k=0)
    letters = "OGLEA"
    start = [(380 + i * 70, 640) for i in range(3)] + [(660 + i * 70, 640) for i in range(2)]
    target_order = "AGLOE"
    k_in = [pop(c.t, 0.05 + i * 0.06) for i in range(5)]
    k_mv = ease_io(seg(c.t, wd(c, "scrambled") - 0.15, 0.7))
    end_x0 = DOT[0] + 92 - 2 * 44
    for i, L in enumerate(letters):
        j = target_order.index(L)
        x0, y0 = start[i]
        x1, y1 = end_x0 + j * 44, DOT[1] - 34
        x = lerp(x0, x1, k_mv); y = lerp(y0, y1, k_mv) - 160 * math.sin(math.pi * k_mv) * (1 if i % 2 else -0.6)
        sz = lerp(96, 50, k_mv)
        if k_in[i] > 0:
            g.text(L, x, y, sz * back_out(clamp(k_in[i]), 1.8), OXB, stroke=None)
    if c.t < wd(c, "scrambled"):
        g.text("+", 590, 640, 80, INK, stroke=None, a=clamp(c.t * 3))


def s_pop(g, c):
    office_med(g, c, otis=(OT_MED, dict(expr="smug", pose_l="hip", pose_r="thumb", t=c.gt)),
               pip=(PIP_MED, dict(expr="smile", pose_l="down", pose_r="thumb", t=c.gt)))
    tag(g, "POP. 0", W / 2, 470, 110, k=pop(c.t, wd(c, "zero") - 0.1))


def s_rival_map(g, c):
    """The rival's folded map slaps down on the desk and unfolds."""
    kd = ease_in(seg(c.t, 0.0, 0.3))
    ku = ease_out(seg(c.t, 0.45, 0.6))
    plate(g, "table_day")
    if ku <= 0:
        with g.at(540, 960 - 600 * (1 - kd), 0.15 * (1 - kd), 1 + 0.4 * (1 - kd)):
            g.rc(0, 0, 300, 360, SAGE, INK, lw=8, r=10)
            g.rc(0, -40, 220, 120, PAPER, INK, lw=6, r=8)
            g.line("M-80 -40 C-30 -80 30 0 80 -60", OCHRE, w=10)
    else:
        with g.at(540, 960, 0, lerp(0.5, 1.0, ku), 1.0):
            with g.at(-540, -960):
                map_table(g, c, rival=True, dot_k=1.0, name_k=1.0)


def s_there(g, c):
    map_table(g, c, rival=True, dot_k=1.0, name_k=1.0)
    k = ease_out(seg(c.t, 0.1, 0.6))
    with g.at(lerp(820, DOT[0] + 70, k), lerp(1300, DOT[1] - 20, k)):        # magnifying glass slides over AGLOE
        g.circle(0, 0, 150, "#DDEBEF", "#C9A23A", lw=22, a=0.28)
        g.circle(0, 0, 150, None, "#C9A23A", lw=22)
        g.line("M106 106 L230 230", "#5E3B26", w=40)


def s_gotcha(g, c):
    """BIG REACTION 1: anticipation crouch -> jump with fists up -> land with follow-through; papers fly."""
    t = c.t
    crouch = ease_in(seg(t, 0.0, 0.12)) * (1 - seg(t, 0.12, 0.05))
    air = math.sin(math.pi * clamp(seg(t, 0.14, 0.62))) if t > 0.14 else 0
    land = (1 - seg(t, 0.76, 0.3)) * (t > 0.76) * 1.0
    y = OT_WIDE[1] - 190 * air
    sq = 0.10 * crouch + (-0.06 * air) + 0.08 * land
    pose = "fist" if t > 0.1 else ("down", "fist", clamp(t / 0.1))
    office_wide(g, c, fg=False, otis=((OT_WIDE[0], y, OT_WIDE[2]), dict(expr="triumph", pose_l=pose, pose_r=pose, t=c.gt,
                                                                         squash=sq, rot=0.05 * math.sin(t * 9) * air)))
    rr = rnd(11).random
    for i in range(7):                                   # papers flying off the desk
        k = seg(t, 0.15 + i * 0.03, 1.4)
        if 0 < k < 1:
            x = 540 + (rr() - 0.5) * 900 * k
            yy = 1300 - 700 * math.sin(math.pi * k * 0.8) + 300 * k
            with g.at(x, yy, (rr() - 0.5) * 6 * k):
                g.rc(0, 0, 110, 80, PAPER, INK, lw=5)
    tag(g, "GOTCHA!", W / 2, 1640, 130, k=pop(t, 0.05), col=OCHRE, ink=OXB_D, road=False)


def s_lawyer(g, c):
    real = wd(c, "real") - 0.3
    plate(g, "law_bg")
    plate(g, "law_fg")
    char2(g, "lawyer", 730, 1720, 980, "smile" if c.t < real else "smug", pose_at(c.t, [(0, "down"), (real, "wag")]),
          "hold", t=c.gt, view="3q", flip=True, prop=True)


def s_business_hi(g, c):
    plate(g, "road_agloe_hi", s=1.0 + 0.12 * ease_io(c.u))


def s_dot_wave(g, c):
    plate(g, "road_agloe_eye")
    k = 0.5 + 0.5 * math.sin(c.t * 9)
    char2(g, "dot", 640, 1480, 520, "smile", "down", ("wave", "up", k * 0.6), t=c.gt, view="front")


def s_dot_map(g, c):
    plate(g, "road_agloe_eye")
    char2(g, "dot_map", 640, 1480, 520, "smug", "hip", "hold", t=c.gt, view="front", prop=True)


def s_gasp(g, c):
    """BIG REACTION 2: a small rise (anticipation), hands fly to the cheeks, jaw drops, a shake; his pen drops."""
    t = c.t
    rise = math.sin(math.pi * clamp(t / 0.18)) if t < 0.18 else 0
    shake = 8 * math.sin(t * 60) * (1 - seg(t, 0.2, 0.6)) * (t > 0.2)
    pose = pose_at(t, [(0, "down"), (0.08, "cheeks")], dur=0.14)
    office_wide(g, c, fg=False, otis=((OT_WIDE[0] + shake, OT_WIDE[1] - 40 * rise, OT_WIDE[2]),
                                      dict(expr="gasp", pose_l=pose, pose_r=pose, t=c.gt, squash=-0.05 * rise + 0.04 * (t > 0.2))))
    k = seg(t, 0.15, 0.5)                                  # the pen falls
    if k < 1:
        with g.at(720 + 30 * k, 1050 + 450 * ease_in(k), 2.5 * k, 0.35):
            g.rc(0, -200, 100, 400, OXB, INK, lw=8, r=30)
    tag(g, "HIS MAP", W / 2, 1660, 120, k=pop(t, 0.1), col=OCHRE, ink=OXB_D, road=False)


def s_real(g, c):
    plate(g, "road_agloe_hi", s=1.15 - 0.15 * ease_io(c.u))
    with g.screen():                                       # first stars
        for i, (x, y) in enumerate(((160, 170), (420, 110), (900, 220), (760, 80))):
            g.circle(x, y, 5, "#FFF4D6", None, a=0.8 * pop(c.t, 0.2 + i * 0.25))


def s_list(g, c):
    ledger(g, c, write_k=seg(c.t, wd(c, "list") - 0.4, 0.9))
    tag(g, "2014", 860, 520, 90, k=pop(c.t, wd(c, "Decades")))


def s_stamp(g, c):
    ledger(g, c, write_k=1.0, stamp_k=seg(c.t, wd(c, "not") - 0.12, 0.35))


def s_button(g, c):
    """Otis stares into the lens... then the last 0.65 s is the pen over the map again = frame 0 (loop)."""
    t_loop = c.T - 0.65
    if c.t < t_loop:
        office_med(g, c, otis=(OT_MED, dict(expr="deadpan" if c.t < wd(c, "itself") else "bored", pose_l="down", pose_r="down", t=c.gt)))
    else:
        map_table(g, c, dot_k=1.0, name_k=1.0)
        u = seg(c.t, t_loop, 0.65)
        pen(g, DOT[0] + 4, DOT[1] - 6, lift=20 + 130 * ease_out(u), s=1.35)


def cpush(z0=1.0, z1=1.06, focus=(W / 2, H / 2), focus1=None):
    """push() whose focus is clamped so the zoomed frame never leaves the plate."""
    base = push(z0, z1, focus, focus1)

    def cam(c):
        x, y, z, r = base(c)
        mx, my = W / (2 * z), H / (2 * z)
        return (clamp(x, mx, W - mx), clamp(y, my, H - my), z, r)
    return cam


def shakecam(z, focus, t0, amp=16, d=0.3):
    def cam(c):
        k = (1 - seg(c.t, t0, d)) * (c.t > t0)
        x, y = focus
        mx, my = W / (2 * z), H / (2 * z)
        return (clamp(x + amp * k * wig(c.gt, 21, 1), mx, W - mx), clamp(y + amp * k * wig(c.gt, 19, 2), my, H - my), z, 0.0)
    return cam


def hook_cam(c):
    dive0 = min(1.05, c.T * 0.42)
    t = c.t
    if t < dive0 + 0.35:
        z = 2.3 - 0.2 * ease_out(seg(t, 0, dive0)) + 6.0 * ease_in(seg(t, dive0, 0.35))
        sh = 18 * (1 - seg(t, 0.22, 0.25)) * (t > 0.22)
        x, y = DOT[0] + 70 + sh * wig(c.gt, 23, 1), DOT[1] - 120 + sh * wig(c.gt, 19, 2)
        mx, my = W / (2 * z), H / (2 * z)
        return (clamp(x, mx, W - mx), clamp(y, my, H - my), z, 0.0)
    return (W / 2, H / 2, 1.0, 0.0)


def button_cam(c):
    t_loop = c.T - 0.65
    if c.t < t_loop:
        return cpush(1.15, 1.32, (560, 760))(c)
    z = 2.3
    x, y = DOT[0] + 70, DOT[1] - 120
    return (clamp(x, W / (2 * z), W - W / (2 * z)), clamp(y, H / (2 * z), H - H / (2 * z)), z, 0.0)


def S(line, part, fn, sfx=(), cam=None, tr="punch", amb=None, music=None, name=None):
    V.shot(line, fn, part, cam=cam, sfx=list(sfx), tr=tr, amb=amb, music=music, name=name)


S("H1", (0, 1), s_hook, [(0.2, "slap_table", 0.75), (0.24, "click_pen", 0.5), (1.05, "whoosh_paper", 0.45), (1.45, "birds_chirp", 0.25)],
  cam=hook_cam, tr="cut", amb="amb_office", music="none", name="hook")
S("L01", (0, 1), s_problem, [(0.1, "chair_creak", 0.3)], cam=cpush(1.16, 1.24, (560, 780)), tr="cut", music="curious/industrious_ferret")
S("L02", (0, 1), s_nightmare, [(0.4, "pencil_writing", 0.3), ("copycats", "paper_rustle", 0.35)], cam=cpush(1.0, 1.05, (560, 960), (640, 930)), tr="cut")
S("L03", (0, "how"), s_trace, [(0.05, "whoosh_paper", 0.35), (0.5, "pencil_writing", 0.5)], cam=cpush(1.05, 1.12, (560, 960)), tr="cut")
S("L03", ("how", 1), s_shrug, [("how", "cloth_rustle", 0.3)], cam=cpush(1.22, 1.14, (560, 800)), tr="cut")
S("L04", (0, "On"), s_plan, [(0.05, "chair_slide", 0.3)], cam=cpush(1.12, 1.2, (470, 800)), tr="cut")
S("L04", ("On", 1), s_empty_road, [("York", "birds_chirp", 0.35)], cam=cpush(1.0, 1.08, (540, 900), (480, 860)), amb="amb_wind", tr="cut")
S("L05", (0, 1), s_initials, [(0.05, "paper_rustle", 0.3), ("scrambled", "whoosh_paper", 0.4), ("Agloe", "click_pen", 0.4)],
  cam=cpush(1.35, 1.55, (590, 900), (640, 960)), amb="amb_office", tr="cut")
S("L06", (0, 1), s_pop, [("zero", "tap_table", 0.35)], cam=cpush(1.22, 1.12, (480, 800)), tr="cut")
S("L07", (0, 1), s_rival_map, [(0.28, "slap_table", 0.7), (0.5, "paper_rustle", 0.5)], cam=cpush(1.0, 1.05, (560, 960)), tr="cut")
S("L08", (0, 1), s_there, [(0.15, "glass_set_down", 0.3)], cam=cpush(1.2, 1.9, (560, 960), (DOT[0] + 60, DOT[1] - 10)), tr="cut")
S("L09", (0, 1), s_gotcha, [(0.14, "hand_clap", 0.5), (0.2, "paper_rustle", 0.6), (0.85, "wood_thud", 0.5)],
  cam=shakecam(1.3, (540, 1060), 0.8), tr="cut", music="none")
S("L10", (0, 1), s_lawyer, [(0.1, "clock_tick", 0.35)], cam=cpush(1.0, 1.1, (600, 1000)), amb="amb_office", tr="cut",
  music="curious/industrious_ferret")
S("L11", (0, "and"), s_business_hi, [(0.2, "birds_chirp", 0.3)], cam=cpush(1.0, 1.04), amb="amb_night", tr="cut")
S("L11", ("and", 1), s_dot_wave, [(0.1, "door_creak", 0.35)], cam=cpush(1.45, 1.6, (680, 1180)), tr="cut")
S("L12", (0, "His"), s_dot_map, [(0.15, "paper_rustle", 0.45)], cam=cpush(1.9, 2.05, (650, 1240)), tr="cut")
S("L12", ("His", 1), s_gasp, [(0.05, "whoosh_cloth", 0.4), (0.55, "wood_thud", 0.35)], cam=shakecam(1.45, (540, 1110), 0.2, amp=12),
  amb="amb_office", tr="cut", music="none")
S("L13", (0, 1), s_real, [(0.3, "birds_chirp", 0.2)], cam=still(540, 960, 1.0), amb="amb_night", tr="cut", music="curious/industrious_ferret")
S("L14", (0, 1), s_list, [(0.3, "page_flip", 0.4), ("list", "pencil_writing", 0.5)], cam=cpush(1.05, 1.45, (560, 960), (660, 980)),
  amb="amb_library", tr="cut")
S("L15", (0, 1), s_stamp, [("not", "slap_table", 0.8)], cam=shakecam(1.55, (670, 1010), 0.25), tr="cut", music="none")
S("L16", (0, 1), s_button, [], cam=button_cam, amb="amb_office", tr="cut", name="loop")

def thumbnail(out):
    """Custom Shorts thumbnail (owner 16 Nov / 3 Dec): Otis's extreme gasp, big, + the pen on the AGLOE dot + 2 words (not the title)."""
    import cairocffi as cairo
    from PIL import Image
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); g = G(surf)
    c = g.c
    c.set_matrix(g.base)
    with g.at(W / 2, H / 2, 0, 1.5), g.at(-540, -1010):
        plate(g, "office_bg")
    with g.screen():
        g.rect(0, 0, W, H, OXB_D, None, a=0.35)
        # the map corner with the dot + pen, lower right
        with g.at(830, 1500, -0.08, 0.9):
            g.rc(0, 0, 520, 520, PAPER, INK, lw=10, r=14)
            g.line("M-260 40 C-120 20 40 50 260 10", OCHRE, w=26)
            g.line("M-40 -260 C-20 -100 10 60 -10 260", OCHRE, w=26)
            g.circle(-25, 30, 30, OXB, INK, lw=6)
            g.text("AGLOE", 110, -40, 70, OXB, stroke=None)
        pen(g, 805, 1530, lift=60, s=1.25)
        char2(g, "otis", 470, 2520, 1900, "gasp", "cheeks", "cheeks", t=None, view="front")
        g.text("IT", W / 2, 200, 170, OCHRE, stroke=OXB_D, sw=34, depth=12, rot=-0.04)
        g.text("BACKFIRED", W / 2, 380, 170, OCHRE, stroke=OXB_D, sw=34, depth=12, rot=-0.04)
    im = Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    im.save(out, quality=92)
    return out

V.build()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if cmd == "sheet":
        V.sheet(str(EP / "animatic/sheet.jpg"), per_shot=2, cols=8, scale=0.2)
    elif cmd == "qa":
        V.qa_numbers(str(EP / "animatic/frame1.jpg"))
    elif cmd == "still":
        V.still(float(sys.argv[2]), sys.argv[3], 0.5)
    elif cmd == "anim":
        V.load_env(); V.mix()
        V.render(str(EP / "animatic/animatic.mp4"), crf=26, preset="veryfast")
    elif cmd == "thumb":
        (EP / "final").mkdir(exist_ok=True)
        thumbnail(str(EP / "final/thumb.jpg"))
    elif cmd == "render":
        V.load_env(); V.mix()
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / "final/A-039.mp4"))

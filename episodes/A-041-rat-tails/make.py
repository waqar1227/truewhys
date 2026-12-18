"""A-041 "The Rats That Lost Their Tails On Purpose" — NEW-4 Story Short, Style T (3D toon plates + acting cast v2.2 + lib/flat_rat.py), 1080x1920.
python episodes/A-041-rat-tails/make.py sheet|qa|still <t> <out>|anim|render
Plates: plates.py (lib/sets41.py) — Kaggle finals in renders/plates, local previews in plates_lo. No word captions (owner 22 Nov): short labels only.
Story: stamp slams on a heap of tails, a tailless rat skids past (hook) -> somebody got paid -> Hanoi 1902, new sewers, rats love them ->
plague fear, rat catchers -> 20,000+ a day -> the official's idea: 1 cent a rat, proof = the tail (whole-rat gag) -> tails pour in -> thrilled (reaction 1) ->
rats alive with no tails (reaction 2) -> catch, take the tail, let go -> babies -> rat farms -> paying people to breed rats (reaction 3) ->
"back to work": the same rat strolls past the stamp, the stamp rises = frame 0 (loop).
Ethics: cartoon rats, no cutting shown (a cartoon *pop* behind a crate), no blood; the locals are the clever winners; no flags/insignia/religious items.
"""
import os, sys, math
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *
from cast2_flat import char2, pose_at
from flat_rat import rat_side, rat_front, tail_pile, crate_eyes, RAT
import cairocffi as _cairo

TERRA, LEAF, AQUA, TAMA, PINK = "#B5482E", "#7FAF3F", "#9FD0C7", "#5A3A22", "#EE8FA0"
CREAM, BRASS = "#F2E8D2", "#C9A23A"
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


# ------------------------------------------------------------------ labels (look.md: paper receipt tags with a terracotta stamp border)
def tag(g, txt, x, y, size, k=1.0, rot=-0.04, col=CREAM, ink=TERRA):
    if k <= 0: return
    s = 1 + 0.9 * (1 - ease_out(clamp(k * 2.2)))           # stamps in big, lands with a thud
    with g.screen():
        with g.at(x, y, rot, s):
            w_ = g.text_w(txt, size) + size * 0.8
            g.rc(0, 6, w_, size * 1.35, INK, None, r=size * 0.1, a=0.25)
            g.rc(0, 0, w_, size * 1.35, col, INK, lw=size * 0.06, r=size * 0.1)
            g.rc(0, 0, w_ - size * 0.24, size * 1.1, None, ink, lw=size * 0.06, r=size * 0.06)
            g.text(txt, 0, size * 0.04, size, TAMA, stroke=None)


def hook_text(g, txt, k, y=300, t=0.0):
    if k <= 0: return
    with g.screen():
        g.text(txt, W / 2, y, 170, PINK, stroke=TAMA, sw=32, depth=10, sc=back_out(clamp(k), 1.8), rot=-0.04 + 0.03 * math.sin(t * 7))


# ------------------------------------------------------------------ props
def stamp2d(g, x, y, lift=0.0, s=1.0, rot=0.0):
    """Giant brass-and-wood rubber stamp; rubber face bottom-centre at (x, y - lift)."""
    with g.at(x, y - lift, rot, s):
        g.ellipse(0, lift + 10, 150, 26, INK, None, a=0.22 * clamp(1 - lift / 400))
        g.rc(0, -22, 270, 44, TERRA, INK, lw=8, r=8)                 # rubber
        g.rc(0, -62, 290, 46, BRASS, INK, lw=8, r=10)                # brass plate
        g.line("M-120 -72 L120 -72", "#F2D27A", w=8, a=0.7)
        g.rc(0, -190, 70, 220, TAMA, INK, lw=8, r=20)                # handle
        g.circle(0, -320, 70, TAMA, INK, lw=8)                       # knob
        g.circle(-22, -342, 18, "#8A6A4A", None, a=0.7)


def dust(g, x, y, t, t0, r=160, col=CREAM):
    k = seg(t, t0, 0.45)
    if k <= 0 or k >= 1: return
    for i in range(9):
        a = math.pi + i / 8 * math.pi
        rr = r * (0.4 + 1.0 * ease_out(k))
        g.circle(x + rr * math.cos(a) * 1.3, y + rr * math.sin(a) * 0.5, 26 * (1 - k) + 8, col, None, a=0.8 * (1 - k))


def coin(g, x, y, r=34, rot=0.0):
    with g.at(x, y, 0, max(0.15, abs(math.cos(rot))), 1):
        g.circle(0, 0, r, "#D9A13A", INK, lw=6)
        g.circle(0, 0, r * 0.6, None, "#A87420", lw=4)


def coin_rain(g, t, t0, n=12, seed=5, y1=1150):
    rr = rnd(seed).random
    for i in range(n):
        k = seg(t, t0 + i * 0.07, 0.6)
        if k <= 0: continue
        x = 120 + rr() * 840
        y = lerp(-80, y1 + rr() * 120, ease_in(k)) if k < 1 else y1 + rr() * 120
        coin(g, x, y, 30, rot=t * 9 + i)


def wall_chart(g, n, x=330, y=640, s=1.0):
    """Tally counter on the wall chart (office wide)."""
    with g.at(x, y, -0.02, s):
        g.rc(0, 0, 330, 120, CREAM, INK, lw=6, r=10)
        g.text(f"{int(n):,}", 0, 6, 74, TERRA, stroke=None)


def crate2d(g, x, y, s=1.0):
    with g.at(x, y, 0, s):
        g.rc(0, -120, 300, 240, "#B5824E", INK, lw=8, r=8)
        for k in range(3):
            g.line(f"M-140 {-200 + k * 80} L140 {-200 + k * 80}", "#8A5E34", w=10)
        g.line("M-140 -230 L140 -10", "#8A5E34", w=12)


def bubble(g, x, y, k, kind="heart"):
    if k <= 0: return
    s = back_out(clamp(k), 2.0)
    with g.at(x, y, 0, s):
        if kind == "heart":
            g.path("M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30 Z", PINK, INK, lw=6)
        elif kind == "bulb":
            g.glow(0, 0, 120, "#FFF2A8", 0.6)
            g.circle(0, -10, 54, "#FFE066", INK, lw=7)
            g.rc(0, 52, 46, 34, "#9AA3AD", INK, lw=6, r=6)


# ------------------------------------------------------------------ places + cast staging
DESK_Y = 1110           # desk-top line in the "desk" plate (things on the desk stand here)
OFF_WIDE = (540, 1330, 820)      # office wide: official behind the desk (feet hidden), x, feet y, height
OFF_MED = (540, 2050, 1500)      # official medium (plate official_*): chest-up behind the desk


def office_wide(g, c, off=None, fg=True, extra=None):
    plate(g, "office_bg", s=1.0)
    if extra: extra(g, c)
    if off:
        char2(g, "official", *off[0], **off[1])
    if fg:
        plate(g, "office_fg", s=1.0)


def official_med(g, c, **kw):
    plate(g, "official_bg")
    kw.setdefault("t", c.gt)
    char2(g, "official", *OFF_MED, **kw)
    plate(g, "official_fg")


def official_peek(g, c, expr, k=1.0, pl="cheeks", pr="cheeks"):
    """The official's big head + shoulders rising behind the desk edge in the desk macro (clipped to above the desk)."""
    if k <= 0: return
    with g.clip(rect=(0, 0, W, DESK_Y - 60)):
        char2(g, "official", 560, DESK_Y + 1500 - 520 * ease_out(clamp(k)), 1900, expr, pl, pr, t=c.gt, view="front")


# ------------------------------------------------------------------ shots
V = Video(EP, title=None, keys=set(), gap=0.05, music="curious/mischief_maker", amb="amb_office", badge=0.7, captions=False)
V.music_changes = True       # one track (Mischief Maker) that drops out on the hook, the tailless reveal and the farm reveal, then resumes
# Gemini takes already hold 0.5-0.6 s pauses before the punchlines (voice_human_check 13 Dec): no extra V.pause


def s_hook(g, c):
    """Frame 0 already moving: stamp slams at 0.12 s onto the tail heap; a tailless rat skids across the desk; the official's face rises (1.0 s)."""
    t = c.t
    plate(g, "desk")
    official_peek(g, c, "jawdrop" if t > 1.15 else "shocked", k=seg(t, 0.95, 0.35))
    tail_pile(g, 330, DESK_Y + 60, 52, 1.55, seed=3)
    lift = 300 * (1 - ease_in(seg(t, -0.05, 0.17))) + 160 * ease_out(seg(t, 0.55, 0.5))
    stamp2d(g, 330, DESK_Y - 170, lift=lift, s=1.5)
    dust(g, 330, DESK_Y - 160, t, 0.12, r=220)
    # Ratty: dashes in from the right edge, skids to a stop centre-right, then turns to camera on "on purpose"
    turn = wd(c, "on") - 0.15
    if t < turn:
        x = lerp(980, 770, ease_out(seg(t, 0.0, 0.6)))
        rat_side(g, x, DESK_Y + 40, 1.7, c.gt, flip=True, run=1.0 - seg(t, 0.55, 0.2), skid=seg(t, 0.45, 0.25) * (1 - seg(t, 0.75, 0.2)),
                 tail=0, expr="shock" if t < 0.9 else "deadpan")
    else:
        rat_front(g, 770, DESK_Y + 50, 1.55, c.gt, expr="smug", pose="thumbs", k=seg(t, turn, 0.25), tail=0)
    hook_text(g, "NO TAIL?", pop(t, -0.2, 0.28), y=300, t=t)


def s_paid(g, c):
    """Minh flips a coin, Ratty grinning on his shoulder (street, medium)."""
    plate(g, "street", s=1.35, y=-120)
    char2(g, "minh", 560, 2020, 1450, "grin", "down", pose_at(c.t, [(0, "down"), (0.15, "thumbs")]), t=c.gt, view="front")
    rat_front(g, 800, 905, 0.85, c.gt, expr="wink", pose="coin", k=1.0, tail=0)
    k = seg(c.t, 0.25, 0.9)
    if 0 < k < 1:
        coin(g, 470 + 40 * k, 1180 - 520 * math.sin(math.pi * k), 34, rot=c.gt * 14)


def s_hanoi(g, c):
    plate(g, "street", s=1.0 + 0.08 * ease_io(c.u))
    rr = rnd(2).random
    for i in range(3):                                             # passers-by far down the street (tiny, generic)
        char2(g, ("lan", "bao", "minh")[i], 380 + i * 170 + 30 * math.sin(c.gt + i), 1240 + i * 14, 150, "deadpan", "down", "down", t=c.gt, view="front")
    tag(g, "HANOI, 1902", W / 2, 360, 96, k=pop(c.t, 0.05))


def s_gutter(g, c):
    """Down to the drain grate: rats' door."""
    plate(g, "gutter", s=1.0 + 0.3 * ease_in(c.u))
    k = seg(c.t, 0.3, 0.6)
    if k > 0:
        rat_side(g, lerp(560, 960, k), 1560, 1.2, c.gt, run=1.0, tail=1, expr="grin")


def s_sewer_love(g, c):
    plate(g, "sewer", s=1.0 + 0.05 * ease_io(c.u))
    rat_side(g, lerp(-160, 480, ease_out(seg(c.t, 0.0, 1.2))), 1760, 1.5, c.gt, run=1.0, tail=1, expr="grin", seed=1)
    rat_front(g, 800, 1680, 1.2, c.gt, expr="happy", pose="cheer", k=seg(c.t, 0.2, 0.3), tail=1, hop=abs(math.sin(c.gt * 6)) * 0.6)
    rat_front(g, 330, 1420, 0.7, c.gt, expr="grin", pose="wave", k=1.0, tail=1)
    bubble(g, 800, 1000, pop(c.t, wd(c, "love") - 0.1), "heart")


def s_fear(g, c):
    office_wide(g, c, off=(OFF_WIDE, dict(expr="suspicious", pose_l="down", pose_r=pose_at(c.t, [(0, "down"), (0.2, "think")]), t=c.gt)),
                extra=None)


def s_catchers(g, c):
    """Bao with his lantern charges along the sewer; rats flee past the camera."""
    plate(g, "sewer", s=1.12 - 0.08 * ease_io(c.u))
    run = ease_out(seg(c.t, 0.0, 0.5))
    char2(g, "bao", lerp(260, 470, run), 1760, 980, "grin", "point", "hold", t=c.gt, view="3q", legs="step")
    for i in range(3):
        rat_side(g, lerp(620 + i * 90, 1350 + i * 80, seg(c.t, 0.05 * i, 0.9)), 1700 + i * 80, 1.0 + 0.15 * i, c.gt + i, run=1.0, tail=1,
                 expr="panic", seed=i)


def s_count(g, c):
    """The wall chart counter rolls past 20,000 in a day; the official points at it, smug."""
    n = 20114 * ease_out(seg(c.t, 0.1, wd(c, "In") + 0.2))
    office_wide(g, c, off=(OFF_WIDE, dict(expr="smug", pose_l="hip", pose_r="point", t=c.gt, view="3q", flip=True)),
                extra=lambda g, c: wall_chart(g, n, 330, 640))
    tag(g, "20,000+ A DAY", W / 2, 1640, 86, k=pop(c.t, wd(c, "In") - 0.1))


def s_idea(g, c):
    """Not enough (deflate) -> light-bulb idea (rise)."""
    idea = wd(c, "brilliant") - 0.4
    ex = "bored" if c.t < idea else "triumph"
    pr = pose_at(c.t, [(0, "down"), (idea, "point_up")])
    official_med(g, c, expr=ex, pose_l="down", pose_r=pr, squash=0.04 * (c.t < idea))
    bubble(g, 800, 360, pop(c.t, idea), "bulb")


def s_offer(g, c):
    """1 cent a rat: the stamp slams the offer onto a receipt on the desk, coins rain."""
    plate(g, "desk")
    with g.at(540, DESK_Y - 40, -0.05):
        g.rc(0, 0, 560, 220, CREAM, INK, lw=6, r=8)
    if c.t > 0.23:                                                  # the stamp's print on the receipt
        with g.at(600, DESK_Y - 40, -0.12):
            g.rc(0, 0, 300, 120, None, TERRA, lw=8, r=10, a=0.85)
            g.text("PAID", 0, 6, 70, TERRA, stroke=None, a=0.85)
    lift = 380 * (1 - ease_in(seg(c.t, 0.05, 0.18))) + 500 * ease_out(seg(c.t, 0.45, 0.4))
    stamp2d(g, 600, DESK_Y - 20, lift=lift, s=1.0)
    dust(g, 600, DESK_Y - 10, c.t, 0.23, r=140)
    coin_rain(g, c.t, wd(c, "cent") - 0.2, n=10)
    tag(g, "1¢ = 1 RAT", 540, 420, 110, k=pop(c.t, wd(c, "One") - 0.05))


def s_proof(g, c):
    """Proof? Just the tail: the official holds one tail up with tweezers (his nose wrinkled)."""
    official_med(g, c, expr="squint", pose_l="down", pose_r="up")
    hx, hy = 830, 560
    g.line(f"M{hx} {hy} L{hx + 10} {hy + 120}", "#9AA3AD", w=12)
    g.line(f"M{hx + 8} {hy + 120} Q{hx + 60} {hy + 220} {hx + 20 + 20 * math.sin(c.gt * 5)} {hy + 330}", INK, w=17)
    g.line(f"M{hx + 8} {hy + 120} Q{hx + 60} {hy + 220} {hx + 20 + 20 * math.sin(c.gt * 5)} {hy + 330}", PINK, w=10)
    tag(g, "1¢ = 1 TAIL", W / 2, 1640, 100, k=pop(c.t, wd(c, "tail") - 0.05))


def s_whole_rat(g, c):
    """Gag: a whole rat plops onto the desk with a grin; the official recoils."""
    t = c.t
    office_wide(g, c, off=(OFF_WIDE, dict(expr="wince" if t > 0.35 else "deadpan", pose_l=pose_at(t, [(0, "down"), (0.35, "hands_up")]),
                                          pose_r=pose_at(t, [(0, "down"), (0.35, "hands_up")]), t=c.gt, rot=-0.06 * seg(t, 0.35, 0.2))))
    k = seg(t, 0.15, 0.25)
    y = lerp(500, 1210, ease_in(k)) if k < 1 else 1210 - 30 * abs(math.sin((t - 0.4) * 8)) * max(0, 1 - (t - 0.4) * 2)
    rat_front(g, 560, y, 0.7, c.gt, expr="grin", pose="wave", k=seg(t, 0.5, 0.3), tail=1)


def s_pour(g, c):
    """Tails pour in: the heap grows, the stamp hammers, the tally ticks."""
    plate(g, "desk")
    tail_pile(g, 470, DESK_Y + 40, 70, 1.5, seed=9, k=0.25 + 0.75 * ease_out(seg(c.t, 0.0, c.T * 0.9)))
    rr = rnd(4).random
    for i in range(6):                                              # tails flying in from the top
        k = seg(c.t, 0.1 + i * 0.22, 0.5)
        if 0 < k < 1:
            x0 = 200 + rr() * 700
            x, y = lerp(x0, 470, k), lerp(-100, DESK_Y - 100, ease_in(k))
            g.line(f"M{x:.0f} {y:.0f} q 40 60 -10 120", INK, w=15); g.line(f"M{x:.0f} {y:.0f} q 40 60 -10 120", PINK, w=9)
    ph = (c.t * 2.2) % 1.0
    stamp2d(g, 860, DESK_Y - 30, lift=300 * abs(math.sin(math.pi * ph)) ** 0.6, s=0.8)
    with g.screen():
        g.rc(870, 330, 300, 110, CREAM, INK, lw=6, r=10)
        g.text(f"{int(lerp(3500, 31000, ease_in(seg(c.t, 0, c.T)))):,}", 870, 336, 66, TERRA, stroke=None)


def s_thrilled(g, c):
    """BIG REACTION 1: anticipation crouch -> jump with fists up -> land; papers + coins fly; boater lifts."""
    t = c.t
    crouch = ease_in(seg(t, 0.0, 0.12)) * (1 - seg(t, 0.12, 0.05))
    air = math.sin(math.pi * clamp(seg(t, 0.14, 0.6))) if t > 0.14 else 0
    land = (1 - seg(t, 0.74, 0.3)) * (t > 0.74)
    pose = "fist" if t > 0.1 else ("down", "fist", clamp(t / 0.1))
    office_wide(g, c, fg=False, off=((OFF_WIDE[0], OFF_WIDE[1] - 220 * air, OFF_WIDE[2]),
                                     dict(expr="triumph", pose_l=pose, pose_r=pose, t=c.gt, squash=0.1 * crouch - 0.06 * air + 0.08 * land,
                                          rot=0.05 * math.sin(t * 9) * air)))
    plate(g, "office_fg")
    coin_rain(g, t, 0.2, n=8, seed=8, y1=1180)


def s_streets(g, c):
    """Hushed: the official in the street, squinting at a drain; something pink whips into the grate."""
    plate(g, "street", s=1.15)
    char2(g, "official", 300, 1790, 760, "suspicious", "down", "hold", t=c.gt, view="3q")
    k = seg(c.t, 0.5, 0.35)
    if 0 < k < 1:
        rat_side(g, lerp(520, 820, k), 1760, 0.7, c.gt, run=1, tail=0, expr="grin")


def s_three(g, c):
    """Rats. Alive. With no tails: one rat pops up from the grate per word, the third turns to show the plastered stump."""
    plate(g, "gutter", s=1.12)
    keys = [wd(c, "Rats") - 0.1, wd(c, "Alive") - 0.1, wd(c, "With") - 0.1]
    xs = [640, 820, 980]
    for i, (tk, x) in enumerate(zip(keys, xs)):
        k = seg(c.t, tk, 0.3)
        if k <= 0: continue
        if i < 2:
            rat_front(g, x - 160, 1620 - 30 * back_out(k, 2.0), 0.85 + 0.08 * i, c.gt + i, expr=("grin", "wink")[i],
                      pose=("wave", "thumbs")[i], k=k, tail=0)
        else:
            rat_side(g, x - 230, 1680, 1.1, c.gt, flip=True, tail=0, expr="smug", run=0)
            g.circle(x - 230 + 95 * 1.1, 1610, 90 * back_out(k, 2.0), None, TERRA, lw=12)        # circle the stump


def s_horror2(g, c):
    """BIG REACTION 2: close on the official: anticipation, then the jaw drops, glasses jump, hands fly to the cheeks."""
    t = c.t
    rise = math.sin(math.pi * clamp(t / 0.16)) if t < 0.16 else 0
    shake = 7 * math.sin(t * 60) * (1 - seg(t, 0.2, 0.6)) * (t > 0.2)
    pose = pose_at(t, [(0, "down"), (0.08, "cheeks")], dur=0.14)
    plate(g, "official_bg")
    char2(g, "official", OFF_MED[0] + shake, OFF_MED[1] - 40 * rise, OFF_MED[2], "jawdrop", pose, pose, t=c.gt, squash=-0.05 * rise)
    plate(g, "official_fg")


def s_catch(g, c):
    """Lan catches a rat behind a crate; a cartoon POP (no cutting shown)."""
    plate(g, "street", s=1.3, y=-60)
    char2(g, "lan", 420, 1960, 1250, "smug", "down", "hold", t=c.gt, view="3q", prop=False)
    crate2d(g, 640, 1720, 1.2)
    k = seg(c.t, wd(c, "taking") - 0.1, 0.25)
    if k > 0:
        with g.screen():
            g.text("POP!", 700, 1250, 120 * back_out(clamp(k), 2.0), CREAM, stroke=TAMA, sw=20, rot=0.1)
        g.line("M600 1330 q 50 -60 100 -10", INK, w=15)          # the tail lifted over the crate
        g.line("M600 1330 q 50 -60 100 -10", PINK, w=9)
    else:
        rat_front(g, 640, 1480, 0.5, c.gt, expr="shock", pose="idle", tail=1)


def s_release(g, c):
    """...and letting them go: the rat hops off, tailless and cheerful; Lan waves."""
    plate(g, "street", s=1.3, y=-60)
    char2(g, "lan", 420, 1960, 1250, "smile", "down", ("wave", "up", 0.5 + 0.5 * math.sin(c.gt * 8)), t=c.gt, view="3q", prop=False)
    crate2d(g, 640, 1720, 1.2)
    x = lerp(700, 1200, ease_in(seg(c.t, 0.15, c.T - 0.2)))
    rat_side(g, x, 1740, 0.9, c.gt, run=1.0, tail=0, expr="happy")


def s_income(g, c):
    """Why kill your income? Lan + Minh, smug business partners: coins and the tally book."""
    plate(g, "street", s=1.25, y=-40)
    char2(g, "lan", 330, 1950, 1150, "smug", "hip", "hold", t=c.gt, view="3q")
    char2(g, "minh", 760, 1960, 1180, "grin", "down", pose_at(c.t, [(0, "down"), (0.2, "count")]), t=c.gt, view="3q", flip=True)
    for i in range(4):
        coin(g, 640 + 60 * math.cos(c.gt * 3 + i * 1.6), 1330 - 120 * abs(math.sin(c.gt * 4 + i * 0.8)), 26, rot=c.gt * 6 + i)


def s_babies(g, c):
    """A tailless rat couple, a heart, then babies pop up — all with tails (future income)."""
    plate(g, "sewer", s=1.2)
    rat_front(g, 400, 1700, 0.9, c.gt, expr="happy", pose="idle", tail=0)
    rat_front(g, 640, 1700, 0.9, c.gt + 1, expr="happy", pose="wave", tail=0, k=0.6)
    bubble(g, 520, 1180, pop(c.t, 0.1), "heart")
    bk = wd(c, "babies") - 0.25
    for i in range(5):
        k = seg(c.t, bk + i * 0.08, 0.25)
        if k > 0:
            rat_front(g, 260 + i * 140, 1880, 0.38 * back_out(clamp(k), 2.0), c.gt + i, expr="grin", pose="cheer", k=1.0, tail=1)


def s_farm(g, c):
    """Rat farms outside the city: dusk shed, eyes glinting in every crate; a slow push."""
    plate(g, "farm", s=1.0 + 0.1 * ease_io(c.u))
    for i, (x, y) in enumerate(((330, 1080), (520, 1060), (700, 1080), (430, 950), (620, 945))):
        crate_eyes(g, x, y, c.gt + i, n=3, seed=i + 2, w=110, h=40, a=clamp(c.t * 2 - i * 0.2))
    tag(g, "RAT FARM", W / 2, 360, 104, k=pop(c.t, wd(c, "farms") - 0.1))


def s_horror3(g, c):
    """BIG REACTION 3 (extreme): extreme close-up: panic scream, boater flies off, arms flail, coins spin away."""
    t = c.t
    official_med(g, c, expr="panic", pose_l=pose_at(t, [(0, "cheeks"), (0.15, "flail")]), pose_r=pose_at(t, [(0, "cheeks"), (0.15, "flail")]),
                 rot=0.04 * math.sin(t * 18) * (1 - seg(t, 0.4, 1.0)))
    rr = rnd(12).random
    for i in range(8):
        k = seg(t, 0.15 + i * 0.05, 1.0)
        if 0 < k < 1:
            a = rr() * math.tau
            coin(g, 540 + math.cos(a) * 700 * k, 1450 - 500 * math.sin(math.pi * k) + 300 * k, 32, rot=t * 10 + i)


def s_button(g, c):
    """Back to work: Ratty salutes, strolls off past the stamp; the stamp rises over the heap = frame 0 (loop)."""
    t, T = c.t, c.T
    t_loop = T - 0.6
    plate(g, "desk")
    tail_pile(g, 330, DESK_Y + 60, 52, 1.55, seed=3)
    lift = 30 + 270 * ease_out(seg(t, t_loop - 0.2, 0.6))
    stamp2d(g, 330, DESK_Y - 170, lift=lift, s=1.5)
    walk = wd(c, "Back") - 0.1
    if t < walk:
        rat_front(g, 770, DESK_Y + 50, 1.55, c.gt, expr="grin", pose="salute", k=seg(t, 0.1, 0.3), tail=0)
    else:
        rat_side(g, lerp(770, 1350, ease_in(seg(t, walk, T - walk))), DESK_Y + 40, 1.7, c.gt, run=0.6, tail=0, expr="happy")


def cpush(z0=1.0, z1=1.06, focus=(W / 2, H / 2), focus1=None):
    """push() whose focus is clamped so the zoomed frame never leaves the plate."""
    base = push(z0, z1, focus, focus1)

    def cam(c):
        x, y, z, r = base(c)
        mx, my = W / (2 * z), H / (2 * z)
        return (clamp(x, mx, W - mx), clamp(y, my, H - my), z, r)
    return cam


def shakecam(z, focus, t0, amp=16, d=0.3, z1=None):
    def cam(c):
        k = (1 - seg(c.t, t0, d)) * (c.t > t0)
        zz = z if z1 is None else lerp(z, z1, ease_io(c.u))
        x, y = focus
        mx, my = W / (2 * zz), H / (2 * zz)
        return (clamp(x + amp * k * wig(c.gt, 21, 1), mx, W - mx), clamp(y + amp * k * wig(c.gt, 19, 2), my, H - my), zz, 0.0)
    return cam


def hook_cam(c):
    z = 1.42 - 0.14 * ease_out(seg(c.t, 0, 1.4))
    sh = 26 * (1 - seg(c.t, 0.12, 0.3)) * (c.t > 0.12)
    x, y = 540 + sh * wig(c.gt, 23, 1), 820 + sh * wig(c.gt, 19, 2)
    mx, my = W / (2 * z), H / (2 * z)
    return (clamp(x, mx, W - mx), clamp(y, my, H - my), z, 0.0)


def S(line, part, fn, sfx=(), cam=None, tr="cut", amb=None, music=None, name=None):
    V.shot(line, fn, part, cam=cam, sfx=list(sfx), tr=tr, amb=amb, music=music, name=name)


S("H1", (0, 1), s_hook, [(0.12, "stamp", 0.9), (0.12, "slap_table", 0.5), (0.3, "rat_squeak", 0.5), (1.0, "cloth_rustle", 0.3)],
  cam=hook_cam, amb="amb_office", music="none", name="hook")
S("L01", (0, 1), s_paid, [(0.25, "coin_drop", 0.45), (0.6, "rat_squeak", 0.3)], cam=cpush(1.0, 1.06, (560, 1000)), amb="amb_street",
  music="curious/mischief_maker")
S("L02", (0, "The"), s_hanoi, [(0.1, "stamp", 0.5)], cam=cpush(1.0, 1.05, (540, 900)))
S("L02", ("The", 1), s_gutter, [(0.4, "rat_squeaks", 0.35)], cam=cpush(1.0, 1.25, (700, 1300), (820, 1500)))
S("L03", (0, 1), s_sewer_love, [(0.05, "drip", 0.4), ("love", "rat_squeaks", 0.45)], cam=cpush(1.0, 1.06, (540, 1300)), amb="amb_sewer")
S("L04", (0, "so"), s_fear, [(0.1, "chair_creak", 0.3)], cam=cpush(1.15, 1.25, (540, 860)), amb="amb_office")
S("L04", ("so", 1), s_catchers, [(0.1, "steps_run", 0.4), (0.3, "rat_squeaks", 0.5), (0.2, "splash", 0.3)], cam=cpush(1.05, 1.0, (540, 1300)),
  amb="amb_sewer")
S("L05", (0, 1), s_count, [(0.15, "page_flip", 0.3), ("In", "stamp", 0.5)], cam=cpush(1.0, 1.08, (480, 900)), amb="amb_office")
S("L06", (0, 1), s_idea, [("brilliant", "finger_snap", 0.4)], cam=cpush(1.0, 1.12, (540, 800)))
S("L07", (0, 1), s_offer, [(0.23, "stamp", 0.8), ("cent", "coins_handful", 0.45)], cam=cpush(1.05, 1.1, (560, 950)))
S("L08", (0, "Nobody"), s_proof, [(0.2, "cloth_rustle", 0.3), ("tail", "rubber_squeak", 0.2)], cam=cpush(1.05, 1.18, (620, 760)))
S("L08", ("Nobody", 1), s_whole_rat, [(0.38, "impact_soft", 0.5), (0.45, "rat_squeak", 0.45), (0.5, "paper_rustle", 0.4)],
  cam=shakecam(1.18, (540, 900), 0.4, amp=10))
S("L09", (0, "Thousands"), s_pour, [(0.2, "stamp", 0.45), (0.65, "stamp", 0.45), (0.3, "paper_rustle", 0.35)],
  cam=cpush(1.0, 1.1, (540, 900)))
S("L09", ("Thousands", 1), s_thrilled, [(0.14, "hand_clap", 0.4), (0.25, "coins_handful", 0.5), (0.8, "wood_thud", 0.45)],
  cam=shakecam(1.05, (540, 960), 0.78, z1=1.15))
S("L11", (0, 1), s_streets, [(0.5, "rat_squeak", 0.25)], cam=cpush(1.0, 1.12, (480, 1300)), amb="amb_street", music="none")
S("L12", (0, "With"), s_three, [("Rats", "rat_squeak", 0.4), ("Alive", "rat_squeaks", 0.4)], cam=cpush(1.05, 1.2, (760, 1450)))
S("L12", ("With", 1), s_horror2, [(0.1, "cloth_flap", 0.4)], cam=shakecam(1.25, (540, 760), 0.2, amp=12, z1=1.45), amb="amb_office")
S("L13", (0, "and"), s_catch, [(0.1, "crate_wood", 0.4), ("taking", "pop_cork", 0.45)], cam=cpush(1.0, 1.08, (560, 1350)), amb="amb_street",
  music="curious/mischief_maker")
S("L13", ("and", 1), s_release, [(0.2, "rat_squeak", 0.35)], cam=cpush(1.08, 1.0, (560, 1350)))
S("L14", (0, "A"), s_income, [(0.2, "coins_handful", 0.4)], cam=cpush(1.0, 1.1, (540, 1100)))
S("L14", ("A", 1), s_babies, [("babies", "rat_squeaks", 0.5), (0.1, "drip", 0.3)], cam=cpush(1.1, 1.0, (540, 1450)), amb="amb_sewer")
S("L15", (0, 1), s_farm, [(0.2, "crickets", 0.35), ("farms", "rat_squeaks", 0.5)], cam=cpush(1.0, 1.15, (540, 1000), (540, 1030)),
  amb="amb_countryside", music="none")
S("L16", (0, 1), s_horror3, [(0.12, "cloth_flap", 0.5), (0.3, "coins_handful", 0.4)], cam=shakecam(1.4, (540, 700), 0.15, amp=16, z1=1.7),
  amb="amb_office")
S("L17", (0, 1), s_button, [(0.2, "rat_squeak", 0.35)], cam=cpush(1.2, 1.42, (540, 860), (540, 820)), music="curious/mischief_maker", name="loop")
def thumbnail(out):
    """Custom Shorts thumbnail: the official's extreme panic (big) + a smug tailless rat with a coin on the tail heap + 3 words (not the title)."""
    import cairocffi as cairo
    from PIL import Image
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); g = G(surf)
    g.c.set_matrix(g.base)
    with g.at(W / 2, H / 2, 0, 1.3), g.at(-540, -900):
        plate(g, "official_bg")
    with g.screen():
        g.rect(0, 0, W, H, TAMA, None, a=0.3)
        char2(g, "official", 540, 3350, 2900, "panic", "cheeks", "cheeks", t=None, view="front")
        tail_pile(g, 560, 1900, 60, 1.9, seed=3)
        rat_front(g, 760, 1880, 1.9, 0.4, expr="smug", pose="coin", k=1.0, tail=0)
        g.text("THEY FARMED", W / 2, 170, 150, PINK, stroke=TAMA, sw=32, depth=12, rot=-0.04)
        g.text("RATS", W / 2, 350, 190, CREAM, stroke=TAMA, sw=36, depth=12, rot=-0.04)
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
        import json as _json
        (EP / "shots.json").write_text(_json.dumps(V.plan(), indent=1))
        V.load_env(); V.mix()
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / "final/A-041.mp4"))

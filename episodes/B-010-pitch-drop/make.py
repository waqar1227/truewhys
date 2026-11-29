"""B-010 (L10) "This Drop Takes 10 Years to Fall (and Nobody Has Ever Seen It)" — long video, Style F "Slow Light" (look.md) + lib/flat_pitch.py, 1920x1080.
python episodes/B-010-pitch-drop/make.py sheet|qa|times <t,..> <out>|big <t,..>|chapters|animatic|render
One object across 100 years: the pitch-drop funnel in a Brisbane physics corridor. Sets: today's night corridor (hook/loop), 1927 lecture room,
bench close-up (pitch + hammer), pouring + cutting the stem, the corridor through the decades, 1979 night vigil, Expo 88 stall, water-vs-pitch race,
seasons + air-conditioner, drop-interval chart, 2000 storm + camera, prize stage, empty chair, beaker change, Dublin lab (rain), world live map.
Cast (stand-ins, no likeness): Parnell, John (young / mid / old), 1927 students, Expo visitors, Ivy (today's visitor). No living person drawn.
Sound: real ambience per place + few real cues (drip, tap on glass, hammer, page flips, clock, door, thunder, claps); real-instrument music by chapter.
"""
import os, sys, math
os.environ["TW_FLAT_SIZE"] = "1920x1080"
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *
from cast2_flat import char2, pose_at, turn_at
from flat_fx import sparkles, arrow, qmark
from flat_pitch import *
import cast2

cast2.CAST["john_mid"] = dict(cast2.CAST["john"], hair_c="#9A948A")

V = Video(EP, title=None, cap_y=0.885, cap_size=74, badge=0, music="mysterious/aquarium", captions=False, amb="amb_room_quiet", sound="real")
FL = 900          # floor line for standing figures
RX, RB = 1180, 900  # rig position in the corridor (x, base)


# ------------------------------------------------------------------ helpers
def tw(c, word, n=0, frac=0.5):
    try:
        return c.w(word, n)
    except Exception:
        return c.T * frac


def on(c, word, d=0.35, n=0, frac=0.5):
    return ease_out(seg(c.t, tw(c, word, n, frac), d))


def lt(c):
    return c.gt - c.V.voice0[c.sh["line"]]


def tremble(c, amp=0.02):
    return amp * (0.5 + 0.5 * math.sin(c.gt * 1.3)) + 0.004 * math.sin(c.gt * 23)


def night_corridor(g, c, ivy=True, ivy_expr="curious", stretch=0.86, glow=1.0, tap=True, cam_led=True):
    hall(g, c.gt, era="2020", night=1.0, sun=0.0)
    niche(g, RX, RB, 1.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=stretch + tremble(c), beads=9, lit=glow)
    if cam_led:
        webcam(g, RX + 420, RB, 0.9, c.gt)
    if ivy:
        k = clamp(c.t / 0.25)
        lean = 0.05 if tap else 0.0
        char2(g, "ivy", 560, FL + 140, 900, ivy_expr, "down", "point" if tap and c.t < 1.2 else "hold", t=c.gt, view="3q", rot=lean)
        if tap and c.t < 0.5:
            with g.at(905, 520):
                g.circle(0, 0, 18 + 60 * c.t, None, "#FFFFFF", lw=4, a=0.6 * (1 - c.t * 2))
    g.glow(RX, 620, 500, GLASS, a=0.12 * glow)


# ------------------------------------------------------------------ chapter 0: hook + 1927
def s_hook(g, c, loop=False):
    night_corridor(g, c, ivy_expr="shocked" if not loop else "curious", tap=not loop)
    if not loop:
        big_word(g, "WILL IT FALL?", 760, 960, 1.0 if c.t > 0 else 1.0, size=118)


def s_record(g, c):
    night_corridor(g, c, ivy=False, stretch=0.8)
    date_stamp(g, "SINCE 1927", 470, 300, on(c, "longest"))
    n = int(clamp((c.t - tw(c, "Nine")) / 1.6) * 9 + 0.999) if c.t > tw(c, "Nine") else 0
    if n:
        bead_counter(g, 330, 980, n, 1.0)
    spec_tag(g, "NOBODY SAW ONE", 470, 560, on(c, "nobody"), 54, c.t)


def s_keepers(g, c):
    hall(g, c.gt, era="1960", night=0.3, sun=0.7)
    niche(g, 960, RB, 0.3)
    rig(g, 960, RB, 0.9, c.gt, stretch=0.6, beads=6)
    k2 = on(c, "minutes")
    char2(g, "parnell", 420, FL + 130, 860, "deadpan", "down", "hold", t=c.gt, view="3q", a=1.0 - 0.6 * k2)
    char2(g, "john_mid", 1500, FL + 130, 860, "smile" if k2 < 0.5 else "shocked", "down", "hold", t=c.gt, view="3q", flip=True)
    spec_tag(g, "70+ YEARS", 960, 170, on(c, "seventy"), 54, c.t)
    if k2 > 0:
        big_word(g, "MINUTES!", 1500, 960, k2, 96)


def s_title(g, c):
    night_corridor(g, c, ivy=False, stretch=0.88, glow=1.3)
    spec_tag(g, "THE PITCH DROP", 560, 420, on(c, "story", frac=0.1), 66, c.t)


def s_class(g, c):
    lecture_1927(g, c.gt)
    char2(g, "stu1", 1250, FL + 150, 760, "curious", "down", "hold", t=c.gt, view="3q", flip=True)
    char2(g, "stu2", 1560, FL + 150, 740, "deadpan", "down", "hold", t=c.gt, view="3q", flip=True)
    char2(g, "parnell", 520, FL + 150, 880, "smile", "down", "point" if on(c, "strange") > 0.3 else "explain", t=c.gt, view="3q")
    date_stamp(g, "1927", 1620, 170, on(c, "1927", frac=0.02))
    spec_tag(g, "BRISBANE", 1120, 150, on(c, "Brisbane"), 48, c.t)


def s_lump(g, c):
    bench_close(g, c.gt)
    k = on(c, "pitch")
    with g.at(960, 640, 0, 0.6 + 0.4 * back_out(k, 1.4) + 1e-3):
        pitch_lump(g, 0, 0, 1.3)
    ks = on(c, "ships")
    if ks > 0:
        with g.screen():
            with g.at(1530, 330, 0, back_out(ks, 1.4) + 1e-3):
                g.rc(0, 0, 420, 260, "#F4EBD8", INK, lw=7, r=16)
                g.path("M-150 20 L150 20 L110 90 L-110 90 Z", TAR, INK, lw=5)
                g.rc(0, -30, 10, 110, WOOD_D, None)
                g.poly([(5, -80), (100, -20), (5, -10)], "#F4EBD8", INK, lw=4)
                g.path("M-190 100 Q-100 80 0 100 Q100 120 190 100", None, "#5A9AD8", lw=8)
    spec_tag(g, "PITCH", 960, 200, k, 60, c.t)


def s_hammer(g, c):
    bench_close(g, c.gt)
    th = tw(c, "hammer") + 0.2
    hit = c.t > th
    ks = ease_out(seg(c.t, th, 0.7))
    if not hit:
        pitch_lump(g, 960, 640, 1.3)
        spec_tag(g, "SOLID?", 960, 200, on(c, "solid"), 60, c.t)
    else:
        shards(g, 960, 630, ks)
    rot = -1.2 + 1.2 * ease_in(clamp((c.t - (th - 0.5)) / 0.5)) if c.t < th else -0.05
    if c.t > tw(c, "Hit", frac=0.4) - 0.3:
        hammer(g, 1060, 420, rot, 1.2)
    if hit and c.t < th + 0.15:
        g.glow(960, 620, 260, "#FFFFFF", a=0.5)


def s_liquid(g, c):
    lecture_1927(g, c.gt, board=True)
    k = on(c, "liquid")
    char2(g, "parnell", 760, FL + 150, 900, "curious" if k < 0.5 else "smile", "think" if k < 0.5 else "explain", "down", t=c.gt, view="front")
    if k > 0:
        with g.screen():
            with g.at(1380, 520, 0, back_out(k, 1.5)):
                drop_shape(g, 0, 0, 90, TAR, INK, lw=8)
                g.circle(-30, -30, 16, "#FFFFFF", None, a=0.4)
        big_word(g, "A LIQUID?", 1380, 820, k, 92)
    spec_tag(g, "VERY SLOW", 1380, 180, on(c, "slow"), 50, c.t)


def s_pour(g, c):
    bench_close(g, c.gt)
    kp = clamp(c.t / max(0.1, tw(c, "settle") - 0.2))
    rig(g, 960, 760, 0.8, c.gt, stretch=0.0, beads=0, dome=False)
    with g.at(1180 - 60 * kp, 250, -0.6 * ease_io(clamp(kp * 2)) - 0.1):
        g.rc(0, 0, 200, 140, "#55585E", INK, lw=7, r=14)
        g.rc(140, -20, 120, 20, "#3A2A20", INK, lw=5, r=8)
        g.ellipse(0, -70, 100, 16, TAR, INK, lw=5)
    if 0.15 < kp < 0.95:
        g.line([(1020, 300), (980, 360), (962, 420)], TAR, 16)
    for i in range(3):
        ph = (c.gt * 0.6 + i / 3) % 1
        g.path(f"M{1160 + i * 40} {170 - ph * 120} q15 -20 0 -40 q-15 -20 0 -40", None, "#FFFFFF", lw=5, a=0.5 * math.sin(ph * math.pi))
    k3 = on(c, "three")
    if k3 > 0:
        yr = 1927 + int(clamp((c.t - tw(c, "three")) / 1.2) * 3)
        with g.screen():
            calendar(g, 360, 380, "YEAR", str(min(1930, yr)), flip=(c.t * 1.6) % 1 if yr < 1930 else 0.0)


def s_cut(g, c):
    bench_close(g, c.gt)
    kc = on(c, "cut", 0.5)
    flow = on(c, "flow", 1.6)
    with g.at(0, 0):
        rig(g, 960, 1500, 2.2, c.gt, stretch=0.05 + 0.18 * flow, beads=0, dome=False, stem_glint=False)
    if kc < 1:
        with g.at(1040 - 160 * kc, 840, -0.2):
            g.rc(0, 0, 260, 34, "#9AA3AD", INK, lw=6, r=4)
            for i in range(10):
                g.poly([(-120 + i * 26, 17), (-107 + i * 26, 34), (-94 + i * 26, 17)], "#9AA3AD", INK, lw=3)
            g.rc(170, 0, 90, 60, WOOD, INK, lw=6, r=14)
    date_stamp(g, "1930", 1600, 200, on(c, "1930", frac=0.02))
    spec_tag(g, "FLOWING", 420, 200, flow, 54, c.t)


def s_dome(g, c):
    hall(g, c.gt, era="1930", night=0.0, sun=1.0)
    niche(g, RX, RB, 0.0)
    kb = on(c, "beaker", 0.6)
    kd = on(c, "dome", 0.8)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.1, beads=0, dome=kd > 0, lift=1 - kd)
    char2(g, "parnell", 560, FL + 140, 880, "deadpan" if on(c, "waited") < 0.5 else "smile", "down", "hold", t=c.gt, view="3q")
    if on(c, "waited") > 0:
        with g.screen():
            wall_clock(g, 300, 220, 90, (c.gt * 2.0) % 12)


# ------------------------------------------------------------------ chapter 1: drops through the decades + the vigil
def s_first(g, c):
    hall(g, c.gt, era="1938", sun=1.0, sweep=-200 + 400 * c.u, cal=("DEC", "1938"))
    niche(g, RX, RB, 0.0)
    tf = tw(c, "fell")
    fall = clamp((c.t - tf + 0.35) / 0.35)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.95 if fall <= 0 else 0.15, beads=1 if fall >= 1 else 0,
        falling=fall if 0 < fall < 1 else None)
    bead_counter(g, 330, 1000, 1, clamp((c.t - tf) / 0.3)) if c.t > tf else bead_counter(g, 330, 1000, 0)


def s_daynight(g, c):
    kn = on(c, "next", 0.8)
    hall(g, c.gt, era="1940", night=0.8 * math.sin(clamp(kn) * math.pi) if kn < 1 else 0.0, sun=1.0,
         cal=("DAY", "1" if kn < 0.5 else "2"))
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.92 if kn < 0.5 else 0.12, beads=1)
    spec_tag(g, "NOBODY SAW IT", 560, 640, on(c, "Nobody", frac=0.05), 50, c.t)


def s_parnell(g, c):
    kd = on(c, "died", 1.2)
    hall(g, c.gt, era="1947", sun=1.0 - 0.5 * kd, cal=("YEAR", "1947" if on(c, "later") < 0.5 else "1948"))
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.2, beads=2)
    char2(g, "parnell", 560, FL + 140, 880, "smile" if kd < 0.3 else "sad", "down", "hold", t=c.gt, view="3q", a=1 - 0.85 * kd)
    if kd > 0.3:
        spec_tag(g, "NEVER SAW ONE FALL", 560, 280, on(c, "never"), 46, c.t)


def s_decades(g, c):
    yrs = ["1948", "1954", "1958", "1962"]
    i = min(3, int(c.u * 4))
    hall(g, c.gt, era=yrs[i], sun=1.0, sweep=((c.u * 4) % 1) * 600 - 300, cal=("YEAR", yrs[i], (c.u * 4) % 1 if i < 3 else 0))
    niche(g, RX, RB, 0.0)
    beads = 2 + (1 if c.t > tw(c, "1954") else 0) + (1 if c.t > tw(c, "1962") else 0)
    rig(g, RX, RB, 1.0, c.gt, stretch=(c.u * 3) % 1, beads=beads, dust=0.6 * c.u)
    bead_counter(g, 330, 1000, beads, 1.0)


def s_john(g, c):
    hall(g, c.gt, era="1961", sun=1.0, cal=("YEAR", "1961"))
    niche(g, RX, RB, 0.0)
    kw = clamp((c.t - 0.6) / 2.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.5, beads=4, dust=1 - kw)
    char2(g, "john", 760, FL + 140, 860, "smile", "down", "reach_r" if kw < 1 else "hold", t=c.gt, view="3q")
    date_stamp(g, "1961", 1620, 170, on(c, "1961", frac=0.02))
    spec_tag(g, "NEW KEEPER", 560, 230, on(c, "keeper"), 50, c.t)


def s_years52(g, c):
    hall(g, c.gt, era="1980", sun=1.0, sweep=600 * c.u - 300)
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=(c.u * 2) % 1, beads=4 + int(c.u * 3))
    k = ease_io(clamp((c.t - 0.4) / max(0.5, c.T - 1.0)))
    char2(g, "john", 700, FL + 140, 860, "smile", "down", "hold", t=c.gt, view="3q", a=1 - k)
    if k > 0:
        char2(g, "john_old", 700, FL + 140, 850, "smile", "down", "hold", t=c.gt, view="3q", a=k)
    yr = 1961 + int(52 * k)
    date_stamp(g, str(yr), 420, 220, 1.0, 84)
    spec_tag(g, "52 YEARS", 1180, 120, on(c, "fifty"), 52, c.t)


def s_close(g, c):
    hall(g, c.gt, era="1979", sun=0.8, cal=("YEAR", "1979"))
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.93 + tremble(c), beads=5)
    char2(g, "john_mid", 820, FL + 160, 860, "curious" if on(c, "watched") < 0.5 else "worried", "down", "think", t=c.gt, view="3q", rot=0.06)


def s_vigil(g, c):
    # Friday night -> Saturday -> Saturday night -> Sunday morning: the window cycles, the clock races, mugs pile up
    ph = c.u * 3.0
    night = 0.5 + 0.5 * math.cos(ph * math.pi)
    hall(g, c.gt, era="1979", night=night, sun=1.0, clock=(c.gt * 6) % 12)
    niche(g, RX, RB, night)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.95 + tremble(c, 0.01), beads=5, lit=night)
    tired = c.u
    char2(g, "john_mid", 600, FL + 40, 860, "sleepy" if tired > 0.5 else "worried", "down", "hold", t=c.gt, view="3q", rot=0.05 * tired)
    armchair(g, 560, FL + 130, 0.95)
    desk_lamp(g, 260, FL + 80, on=night, s=0.9)
    for i in range(1 + int(c.u * 5)):
        mug(g, 820 + i * 70, FL + 110, 0.9, steam=1.0 if i == int(c.u * 5) else 0.0, t=c.gt)
    days = ["FRI NIGHT", "SATURDAY", "SAT NIGHT", "SUNDAY"]
    with g.screen():
        calendar(g, 1700, 210, days[min(3, int(c.u * 4))], "1979")


def s_home(g, c):
    kd = on(c, "Monday", 0.8)
    hall(g, c.gt, era="1979", night=0.0, sun=1.0, cal=("MONDAY", "1979") if kd > 0.4 else ("SUNDAY", "1979"), door=kd)
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.97, beads=5)
    if kd < 0.3:
        x = 960 + 700 * clamp(c.t / 1.6)
        char2(g, "john_mid", x, FL + 140, 860, "sleepy", "down", "hold", t=c.gt, view="3q")
    else:
        char2(g, "john_mid", 1600, FL + 140, 860, "smile", "down", "hold", t=c.gt, view="3q", flip=True)


def s_fallen(g, c):
    hall(g, c.gt, era="1979", night=0.0, sun=1.0)
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.1, beads=6)
    char2(g, "john_mid", 1700, FL + 140, 860, "shocked", "down", "up", t=c.gt, view="3q", flip=True)
    bead_counter(g, 330, 1000, 6, clamp(c.t / 0.4))


# ------------------------------------------------------------------ chapter 2: Expo 88 + why so slow
def stall(g, c, beads=6, stretch=0.9, falling=None):
    g.rc(960, 820, 760, 70, WOOD, INK, lw=7, r=8)
    rig(g, 960, 780, 0.8, c.gt, stretch=stretch, beads=beads, falling=falling, cab=False)


def s_expo(g, c):
    expo(g, c.gt)
    stall(g, c)
    char2(g, "fair1", 420, FL + 160, 820, "curious", "down", "point", t=c.gt, view="3q")
    char2(g, "fair2", 1500, FL + 160, 800, "smile", "down", "hold", t=c.gt, view="3q", flip=True)
    date_stamp(g, "1988", 1650, 170, on(c, "1988", frac=0.02))
    spec_tag(g, "WORLD EXPO", 960, 160, on(c, "Expo"), 54, c.t)


def s_drink(g, c):
    tf = tw(c, "fell")
    expo(g, c.gt, crowd=0.3)
    kiosk(g, 260, 860, 0.9)
    fall = clamp((c.t - tf + 0.35) / 0.35)
    stall(g, c, beads=6 if fall < 1 else 7, stretch=0.97 if fall <= 0 else 0.12, falling=fall if 0 < fall < 1 else None)
    kx = on(c, "drink", 1.2)
    char2(g, "john_mid", 1450 - 1050 * kx, FL + 160, 820, "smile", "down", "hold", t=c.gt, view="3q", flip=True)
    if c.t > tf:
        bead_counter(g, 330, 1010, 7, clamp((c.t - tf) / 0.3))


def s_missed(g, c):
    expo(g, c.gt, crowd=0.6)
    stall(g, c, beads=7, stretch=0.1)
    char2(g, "john_mid", 1450, FL + 160, 840, "shocked", "down", "hold", t=c.gt, view="3q", flip=True)
    with g.at(1530, FL - 380):
        g.rc(0, 0, 50, 70, "#F2C14E", INK, lw=5, r=8)
    spec_tag(g, "9 YEARS", 600, 300, on(c, "Nine", frac=0.05), 54, c.t)
    big_word(g, "MINUTES!", 600, 600, on(c, "Missed"), 100)


def s_race(g, c):
    bench_close(g, c.gt, col="#B9CCC0")
    kg = on(c, "thicker", 0.4)
    for i, (x, fill) in enumerate(((560, "#5A9AD8"), (1360, TAR))):
        g.poly([(x - 130, 300), (x + 130, 300), (x + 14, 470), (x + 14, 540), (x - 14, 540), (x - 14, 470)], GLASS, INK, lw=6, a=0.6)
        if i == 0:
            lev = 1 - clamp((c.t - 0.5) / 1.0)
            if lev > 0:
                yy = 470 - 150 * lev
                g.poly([(x - 14 - 116 * lev, yy), (x + 14 + 116 * lev, yy), (x + 10, 470), (x + 10, 540), (x - 10, 540), (x - 10, 470)], fill, None)
                g.line([(x, 545), (x, 640)], fill, 14)
            g.rc(x, 590, 150, 100, GLASS, INK, lw=6, r=10, a=0.5)
            g.rc(x, 620, 140, 60 * (1 - lev), fill, None, r=8)
        else:
            g.poly([(x - 112, 326), (x + 112, 326), (x + 10, 470), (x + 10, 540), (x - 10, 540), (x - 10, 470)], fill, None)
            g.circle(x, 556, 18, fill, None)
            g.rc(x, 590, 150, 100, GLASS, INK, lw=6, r=10, a=0.5)
    spec_tag(g, "WATER", 560, 190, 1.0, 44, c.t, string=False)
    spec_tag(g, "PITCH", 1360, 190, 1.0, 44, c.t, string=False)
    big_word(g, "100,000,000,000×", 960, 900, kg, 96)


def s_seasons(g, c):
    kc = on(c, "cool", 0.8)
    hall(g, c.gt, era="1985", sun=1.0 - 0.7 * kc)
    if kc < 1:
        g.glow(300, 200, 300, "#FFD27A", a=0.5 * (1 - kc))
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.4 + 0.25 * ((c.gt * (0.5 if kc < 0.5 else 0.05)) % 1), beads=7)
    thermo(g, 560, 800, 0.85 - 0.6 * kc, 1.1, hot=kc < 0.5)
    spec_tag(g, "HOT = FASTER" if kc < 0.5 else "COOL = SLOWER", 560, 250, on(c, "hot", frac=0.2), 48, c.t)


def s_aircon(g, c):
    hall(g, c.gt, era="1988", sun=0.8)
    niche(g, RX, RB, 0.0)
    ka = on(c, "air", 0.5)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.35, beads=7)
    aircon(g, 640, 300, 1.0, on=ka, t=c.gt)
    with g.screen():
        if ka > 0:
            for i in range(3):
                g.circle(RX - 90 + i * 90, 230, 22, "#DFF4FA", "#9AC9D8", lw=4, a=0.5 * ka)
    date_stamp(g, "1980s", 1620, 170, on(c, "1980s", frac=0.02))
    spec_tag(g, "SLOWER?", 640, 520, on(c, "slowed"), 50, c.t)


def s_gaps(g, c):
    g.fill_all(g.lgrad(0, 0, 0, H, "#22283F", "#141A2E"))
    gaps = [8.2, 8.2, 7.2, 8.1, 8.3, 8.7, 9.2, 12.4, 13.4]
    k = clamp(c.t / max(0.5, c.T * 0.7))
    for i, v in enumerate(gaps):
        kk = clamp(k * 10 - i)
        x = 300 + i * 165
        hh = v / 14 * 600 * ease_out(kk)
        col = SAGE if i < 7 else BOUG
        g.rc(x, 900 - hh / 2, 110, hh + 1, col, INK, lw=5, r=10)
        if kk > 0.8:
            g.text(f"{v:g}", x, 900 - hh - 40, 40, "#EDE3CF", stroke=None)
            drop_shape(g, x, 950, 22, TAR, "#EDE3CF", lw=4)
    g.line([(200, 902), (1760, 902)], "#EDE3CF", 5)
    spec_tag(g, "YEARS BETWEEN DROPS", 960, 140, 1.0, 52, c.t)
    if on(c, "twelve") > 0:
        with g.screen():
            g.text("AIR CON", 1630, 230, 44, BOUG, stroke=TAR, sw=8, sc=on(c, "twelve"))


# ------------------------------------------------------------------ chapter 3: the camera, the prize, the ninth drop
def cam_img(stretch, fall=None):
    def f(g):
        g.rect(-160, -130, 320, 240, "#2A3A44", None)
        with g.at(0, 110, 0, 0.42):
            rig(g, 0, 0, 1.0, 0.0, stretch=stretch, beads=7, dome=False, falling=fall)
    return f


def s_camera(g, c):
    hall(g, c.gt, era="2000", night=1.0, sun=0.0, cal=("YEAR", "2000"))
    niche(g, RX, RB, 1.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.9, beads=7, lit=0.8)
    video_cam(g, 620, FL + 120, 1.0, rec=on(c, "record"), t=c.gt)
    crt(g, 1700, 560, 0.75, on=1.0, t=c.gt, img=cam_img(0.9))
    char2(g, "john_mid", 300, FL + 140, 820, "smile", "down", "point", t=c.gt, view="3q")


def s_storm(g, c):
    tb = tw(c, "blackout")
    flash = max(0.0, 1 - abs(c.t - (tb - 0.8)) * 4) + max(0.0, 1 - abs(c.t - 0.4) * 5) * 0.6
    dark = clamp((c.t - tb) / 0.12)
    storm_room(g, c.gt, flash=flash)
    niche(g, RX, RB, 1.0)
    tf = tw(c, "fell")
    fall = clamp((c.t - tf + 0.3) / 0.35)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.97 if fall <= 0 else 0.12, beads=8 if fall >= 1 else 7, falling=fall if 0 < fall < 1 else None)
    video_cam(g, 620, FL + 120, 1.0, rec=1 - dark, t=c.gt)
    date_stamp(g, "28 NOV 2000", 1500, 200, on(c, "twenty", frac=0.05), 72)
    if dark > 0:
        with g.screen():
            g.rect(-20, -20, W + 40, H + 40, "#000000", None, a=0.93 * dark)


def s_nothing(g, c):
    g.fill_all("#0A0A0C")
    crt(g, 960, 520, 1.6, on=0.0, nosig=1.0)
    with g.at(960, 505, 0, 1.6):
        rr = rnd(int(c.gt * 24))
        for i in range(60):
            g.rect(-150 + rr.random() * 300, -120 + rr.random() * 220, 6, 3, "#FFFFFF", None, a=0.3)
    bead_counter(g, 330, 1000, 8, clamp((c.t - 0.3) / 0.3))


def s_prize(g, c):
    stage(g, c.gt)
    trophy(g, 1240, 800, 1.1, c.gt)
    char2(g, "john_old", 760, 960, 820, "smile", "down", "wave", t=c.gt, view="3q")
    spec_tag(g, "IG NOBEL · 2005", 960, 150, on(c, "Ig"), 56, c.t)
    if on(c, "laugh") > 0:
        for i in range(10):
            ph = (c.gt * 0.5 + i / 10) % 1
            g.rc(200 + i * 160, -40 + ph * 1100, 18, 30, [BOUG, JAC, SAGE, "#F2C14E"][i % 4], None, r=4, rot=ph * 9)


def s_record_cert(g, c):
    stage(g, c.gt, spot=0.6)
    trophy(g, 520, 800, 0.8, c.gt)
    k = on(c, "record")
    with g.at(1260, 520, 0, back_out(k, 1.5) + 1e-3):
        certificate(g, 0, 0, 1.4)
    spec_tag(g, "LONGEST-RUNNING", 1260, 150, on(c, "longest"), 50, c.t)


def s_stretch(g, c):
    hall(g, c.gt, era="2010", sun=1.0, sweep=600 * c.u - 300, cal=("YEAR", str(2001 + int(c.u * 12))))
    niche(g, RX, RB, 0.0)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.2 + 0.75 * c.u, beads=8)
    with g.screen():
        pass


def s_chair(g, c):
    hall(g, c.gt, era="2013", night=0.55, sun=0.3)
    niche(g, RX, RB, 0.55)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.96, beads=8, lit=0.5)
    armchair(g, 600, FL + 120, 0.95, draped=True)
    date_stamp(g, "2013", 1620, 170, on(c, "2013", frac=0.02), 80, col=JAC_L)


def s_never(g, c):
    hall(g, c.gt, era="2013", night=0.6, sun=0.2)
    niche(g, RX, RB, 0.6)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.97, beads=8, lit=0.6)
    g.glow(RX, 560, 380, "#FFE9A8", a=0.12)


def s_wobble(g, c):
    hall(g, c.gt, era="2014", sun=1.0, cal=("APRIL", "2014"))
    niche(g, RX, RB, 0.0)
    kl = on(c, "changing", 1.0)
    kw = clamp((c.t - tw(c, "wobbled")) / 0.6) * (1 - clamp((c.t - tw(c, "wobbled") - 1.2) / 0.5))
    kb = clamp((c.t - tw(c, "free")) / 0.5)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.97, beads=8 if kb < 1 else 9, lift=kl, wobble=kw, broken=kb)
    for sx in (-1, 1):
        with g.at(RX + sx * 300, RB - 380 - 420 * ease_io(kl)):
            g.rc(0, 0, 90, 140, "#E9BC98", INK, lw=6, r=40)
            g.rc(0, 90, 110, 80, "#F4F1EA", INK, lw=6, r=20)
    if kb >= 1:
        bead_counter(g, 330, 1000, 9, 1.0)
    spec_tag(g, "NOT QUITE THE DREAM", 520, 300, on(c, "dreamed"), 44, c.t)


# ------------------------------------------------------------------ chapter 4: Dublin + today + ending
def s_globe(g, c):
    world_map(g, c.gt, 1.0, dots=0.0)
    k = on(c, "lucky", 0.6)
    g.glow(880, 250, 60 + 40 * k, "#F2C14E", a=0.8)
    g.circle(880, 250, 12, "#F2C14E", "#FFFFFF", lw=4)
    arrow(g, 1560, 700, 920, 280, k=on(c, "world", 0.8))


def dublin_rig(g, c, stretch=0.9, fall=None, beads=7):
    g.rc(860, 900, 900, 60, "#5E3A24", INK, lw=7, r=8)
    rig(g, 860, 870, 0.95, c.gt, stretch=stretch, beads=beads, dome=False, falling=fall)


def s_dublin(g, c):
    dublin_lab(g, c.gt)
    dublin_rig(g, c, 0.7)
    date_stamp(g, "1944", 1600, 760, on(c, "1944", frac=0.02))
    spec_tag(g, "DUBLIN", 1500, 180, on(c, "Dublin"), 54, c.t)


def s_dublin_cam(g, c):
    dublin_lab(g, c.gt)
    tf = tw(c, "fell")
    fall = clamp((c.t - tf + 0.35) / 0.35)
    dublin_rig(g, c, 0.97 if fall <= 0 else 0.12, fall if 0 < fall < 1 else None, beads=8 if fall >= 1 else 7)
    webcam(g, 1360, 900, 1.1, c.gt, live=on(c, "webcam"))
    date_stamp(g, "11 JULY 2013", 1500, 200, on(c, "eleventh", frac=0.05), 70)
    if c.t > tf:
        sparkles(g, c.gt, [(700, 760), (1020, 740), (860, 640)], a=1 - clamp((c.t - tf) / 1.5))
        big_word(g, "ON CAMERA!", 960, 960, on(c, "camera", 0.4), 96)


def s_live(g, c):
    world_map(g, c.gt, 1.0, dots=on(c, "world", 1.5))
    for i, (x, y, r_) in enumerate(((420, 740, -0.12), (1500, 420, 0.1))):
        if on(c, "stream", 0.5) > 0:
            phone_live(g, x, y + (1 - on(c, "stream", 0.5)) * 600, 1.0, c.gt, r_, 0.8, ["#C68E6A", "#F1CDB0"][i])
    spec_tag(g, "LIVE", 960, 150, on(c, "live"), 56, c.t)


def s_hope(g, c):
    night_corridor(g, c, ivy=False, stretch=0.82)
    spec_tag(g, "NEXT FEW YEARS?", 560, 360, on(c, "couple"), 50, c.t)
    if on(c, "recording") > 0:
        with g.screen():
            g.circle(1660, 150, 16, "#FF3B30", None, a=0.6 + 0.4 * math.sin(c.gt * 5))
            g.text("REC", 1720, 152, 40, "#FFFFFF", stroke=TAR, sw=6, anchor="l")


def s_hundred(g, c):
    kr = on(c, "right", 0.6)
    if kr < 1:
        night_corridor(g, c, ivy=False, stretch=0.85)
        date_stamp(g, "1927 – 2027", 560, 300, on(c, "2027", frac=0.02), 90)
        bead_counter(g, 330, 1000, 9, 1.0)
    if kr > 0:
        with g.group(kr):
            lecture_1927(g, c.gt)
            with g.at(640, 700):
                pitch_lump(g, 0, 0, 1.0, cracked=1.0)
            with g.at(1280, 620, 0, 1.2):
                drop_shape(g, 0, 0, 80, TAR, INK, lw=8)
            g.text("=", 960, 640, 160, "#FFF4E0", stroke=TAR, sw=20)
            big_word(g, "A LIQUID", 960, 940, on(c, "liquid", 0.5), 100)


def s_chairs(g, c):
    hall(g, c.gt, era="2020", night=0.3, sun=0.6, sweep=-100 + 200 * c.u)
    niche(g, RX, RB, 0.3)
    rig(g, RX, RB, 1.0, c.gt, stretch=0.84, beads=9, lit=0.6)
    armchair(g, 520, FL + 120, 0.85, col="#6E7178")
    with g.at(520, FL - 230):
        g.ellipse(0, 0, 90, 20, "#3A3D44", INK, lw=5)
        g.rc(0, -30, 110, 60, "#3A3D44", INK, lw=5, r=12)
    armchair(g, 1720, FL + 120, 0.85, draped=True)


def s_comments(g, c):
    night_corridor(g, c, ivy=False, stretch=0.84)
    char2(g, "ivy", 640, FL + 140, 880, "smile", "down", "wave", t=c.gt, view="front")
    spec_tag(g, "WOULD YOU WATCH?", 640, 220, on(c, "patience", frac=0.2), 54, c.t)


def s_loop(g, c):
    s_hook(g, c, loop=True)


def s_endscreen(g, c):
    from flat_cast import wy_bust
    g.fill_all(g.lgrad(0, 0, 0, H, "#262A48", "#141A33"))
    rig(g, W / 2, 1500, 0.6, c.gt, stretch=0.85, beads=9, lit=0.5)
    k = back_out(seg(c.t, 0.0, 0.5), 1.5)
    g.text("TrueWhys", W / 2, 150, 150, PAL["cream"], sw=26, depth=10, sc=0.5 + 0.5 * k)
    g.text("The real story behind life's weirdest whys", W / 2, 250, 46, JAC_L, sw=8, sc=k)
    for i, x in enumerate((480, 1440)):
        kk = back_out(seg(c.t, 0.25 + 0.15 * i, 0.45), 1.5)
        g.rc(x, 600, 640 * kk + 1, 360 * kk + 1, None, SAGE_L, lw=8, r=22)
    check_badge(g, W / 2, 980, 52, pop(c.t, 0.8, 0.4, 2.4))


# ------------------------------------------------------------------ shot list
def P(lid, fn, part=(0, 1), **kw):
    if lid in V.T:
        V.shot(lid, fn, part=part, **kw)


Z = lambda z0, z1, f: push(z0, z1, f)


def DW(fn):
    """Chapter opener: the scene with a drip wipe over its first 0.55 s."""
    def f(g, c):
        fn(g, c); drip_wipe(g, c)
    return f

DROPF = (RX, 640)

# ch0: hook + 1927
P("H01", s_hook, cam=Z(1.0, 1.12, (1000, 560)), tr="cut", music="mysterious/aquarium", amb="amb_night", sfx=[(0.0, "tap_glass", 0.55)])
P("H02", s_record, cam=Z(1.04, 1.0, (960, 560)), tr="cut")
P("H03", s_keepers, cam=Z(1.0, 1.06, (960, 540)), tr="cut", amb="amb_room_quiet", sfx=[("minutes", "door_close", 0.3)])
P("H04", s_title, cam=Z(1.0, 1.15, DROPF), tr="cut", amb="amb_night")
P("P01", DW(s_class), cam=Z(1.0, 1.05, (900, 540)), tr="cut", music="curious/thinking_music", amb="amb_classroom", sfx=[("strange", "chalk_board", 0.3)])
P("P02", s_lump, cam=Z(1.06, 1.0, (960, 560)), amb="amb_room_quiet", sfx=[("pitch", "wood_thud", 0.4)])
P("P03", s_hammer, cam=Z(1.0, 1.06, (960, 560)), tr="cut", sfx=[("shatters", "stone_drop", 0.55)])
P("P04", s_liquid, cam=Z(1.0, 1.06, (1000, 540)), amb="amb_classroom")
P("P05", s_pour, (0, "Then"), cam=Z(1.0, 1.05, (960, 520)), amb="amb_room_quiet", sfx=[(0.3, "boil", 0.25)])
P("P05", s_pour, ("Then", 1), cam=Z(1.04, 1.08, (760, 480)), tr="cut", sfx=[("three", "page_flip", 0.4)])
P("P06", s_cut, cam=Z(1.0, 1.1, (960, 700)), tr="cut", sfx=[("cut", "saw_hand", 0.35)])
P("P07", s_dome, cam=Z(1.0, 1.05, (1000, 540)), tr="cut", sfx=[("beaker", "glass_set_down", 0.45), ("dome", "glass_clink", 0.3)])
# ch1: decades + vigil
P("D01", DW(s_first), cam=Z(1.0, 1.08, (1100, 560)), tr="cut", music="warm/morning", sfx=[("fell", "drip", 0.5)])
P("D02", s_daynight, cam=Z(1.45, 1.35, (1180, 560)), tr="cut")
P("D03", s_parnell, cam=Z(1.0, 1.05, (900, 540)), tr="cut", music="warm/evening")
P("D04", s_decades, cam=Z(1.0, 1.04, (1000, 540)), tr="cut", sfx=[("1954", "page_flip", 0.35), ("1962", "page_flip", 0.35)])
P("M01", s_john, cam=Z(1.0, 1.06, (1000, 540)), tr="cut", music="warm/morning", sfx=[(0.8, "cloth_rustle", 0.35)])
P("M02", s_years52, cam=Z(1.0, 1.05, (900, 540)), tr="cut")
P("M03", s_close, cam=Z(1.2, 1.45, (1250, 600)), tr="cut", music="tense/river_of_io")
P("M04", s_vigil, cam=Z(1.0, 1.06, (960, 560)), tr="cut", amb="amb_night", sfx=[(0.2, "clock_tick", 0.35), ("Saturday#1", "chair_creak", 0.3)])
P("M05", s_home, cam=Z(1.0, 1.04, (1100, 540)), tr="cut", amb="amb_room_quiet", sfx=[("came", "door_open", 0.4)])
P("M06", s_fallen, cam=Z(1.35, 1.5, (1300, 640)), tr="cut", sfx=[])
# ch2: Expo + why so slow
P("E01", DW(s_expo), cam=Z(1.0, 1.05, (960, 520)), tr="cut", music="upbeat/galway", amb="amb_crowd")
P("E02", s_drink, cam=Z(1.0, 1.04, (900, 540)), tr="cut", sfx=[("drink", "can_open", 0.4), ("fell", "drip", 0.5)])
P("E03", s_missed, cam=Z(1.02, 1.08, (1000, 540)), tr="cut")
P("E04", s_race, cam=Z(1.0, 1.05, (960, 540)), tr="cut", music="curious/industrious_ferret", amb="amb_room_quiet", sfx=[(0.5, "pour_water", 0.35)])
P("E05", s_seasons, cam=Z(1.0, 1.05, (960, 540)), tr="cut")
P("E06", s_aircon, cam=Z(1.0, 1.06, (900, 520)), tr="cut", sfx=[("air", "fan", 0.3)])
P("E07", s_gaps, cam=Z(1.0, 1.03, (960, 540)), tr="cut")
# ch3: camera, prize, ninth drop
P("W01", DW(s_camera), cam=Z(1.0, 1.05, (960, 540)), tr="cut", music="tense/drums_of_the_deep", amb="amb_rain_window", sfx=[("record", "camera_shutter", 0.35)])
P("W02", s_storm, cam=Z(1.0, 1.06, (1050, 540)), tr="cut", amb="amb_thunder", sfx=[("blackout", "switch_light", 0.55)])
P("W03", s_nothing, cam=Z(1.0, 1.04, (960, 540)), tr="cut", amb="amb_rain_light")
P("W04", s_prize, cam=Z(1.0, 1.05, (960, 540)), tr="cut", music="light/island_meet_and_greet", amb="amb_crowd", sfx=[("Prize", "hand_clap", 0.45)])
P("W05", s_record_cert, cam=Z(1.0, 1.05, (1100, 540)), tr="cut")
P("W06", s_stretch, cam=Z(1.3, 1.7, DROPF), tr="cut", music="warm/crinoline_dreams", amb="amb_room_quiet", sfx=[(0.3, "clock_tick", 0.25)])
P("W07", s_chair, cam=Z(1.0, 1.05, (900, 560)), tr="cut")
P("W08", s_never, cam=Z(1.5, 1.9, DROPF), tr="cut")
P("W09", s_wobble, cam=Z(1.0, 1.05, (1100, 540)), tr="cut", sfx=[("wobbled", "wood_creak", 0.4), ("free", "drip", 0.45)])
# ch4: Dublin + today + ending
P("T01", DW(s_globe), cam=Z(1.0, 1.08, (960, 480)), tr="cut", music="light/cheery_monday", amb="amb_room_quiet", sfx=[("lucky", "whoosh_paper", 0.3)])
P("T02", s_dublin, cam=Z(1.0, 1.05, (960, 540)), tr="cut", amb="amb_rain_window")
P("T03", s_dublin_cam, cam=Z(1.0, 1.06, (900, 600)), tr="cut", sfx=[("fell", "drip", 0.5), ("camera", "hand_clap", 0.35)])
P("T04", s_live, cam=Z(1.0, 1.05, (960, 540)), tr="cut", amb="amb_room_quiet", sfx=[("stream", "phone_vibrate", 0.25)])
P("T05", s_hope, cam=Z(1.0, 1.08, DROPF), tr="cut", amb="amb_night")
P("T06", s_hundred, cam=Z(1.0, 1.04, (960, 540)), tr="cut", music="warm/wholesome")
P("T07", s_chairs, cam=Z(1.0, 1.06, (1000, 540)), tr="cut", amb="amb_room_quiet")
P("T08", s_comments, cam=Z(1.0, 1.04, (900, 540)), tr="cut", amb="amb_night")
P("T09", s_loop, cam=Z(1.0, 1.12, (1000, 560)), tr="cut", music="mysterious/aquarium", sfx=[])
V.build()


def _fix_sfx():
    """A word-anchored sound effect belongs to the split shot that contains its word (drop it if the word isn't in the line)."""
    for sh in V.shots:
        keep = []
        for e in sh["sfx"]:
            off = e[0]
            if isinstance(off, str):
                wd, n = (off.split("#") + ["0"])[:2]
                try:
                    t = V.word_t(sh["line"], wd, int(n))
                except Exception:
                    print("sfx word missing:", sh["line"], off); continue
                if not (sh["start"] - 0.05 <= t < sh["start"] + sh["dur"]):
                    tgt = [x for x in V.shots if x["line"] == sh["line"] and x["start"] - 0.05 <= t < x["start"] + x["dur"]]
                    if tgt:
                        tgt[0]["sfx"] = tgt[0]["sfx"] + [e]
                    continue
            keep.append(e)
        sh["sfx"] = keep


_fix_sfx()
from flat_split import split_long
split_long(V, maxd=4.8, keep_cam=True)

END = 20.0
V.shots.append(dict(id=f"{V.sid}_END", line=V.shots[-1]["line"], fn=s_endscreen, part=(0, 1), cam=lambda c: (W / 2, H / 2, 1.0, 0.0), sfx=[],
                    music="warm/wholesome", amb=None, tr="cut", cap=False, cap_y=None, name="end", start=V.duration, dur=END, kind="end", line_start=V.duration))
V.duration = round((V.duration + END) * FPS) / FPS
V.nframes = int(round(V.duration * FPS))

CHAPTERS = [("H01", "The drop nobody has seen fall"), ("P01", "1927: a solid that is really a liquid"), ("D01", "The first drops"),
            ("M03", "The 1979 vigil"), ("E01", "Expo 88: missed by minutes"), ("E04", "Why pitch is so slow"),
            ("W01", "The 2000 blackout"), ("W06", "The ninth drop"), ("T01", "Dublin: caught on camera"), ("T04", "The tenth drop, live")]


def chapters():
    out = []
    for lid, name in CHAPTERS:
        ts = [sh["start"] for sh in V.shots if sh["line"] == lid]
        if not ts: continue
        t = 0.0 if lid == "H01" else min(ts)
        out.append(f"{int(t // 60)}:{int(t % 60):02d} {name}")
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if cmd == "sheet":
        print(V.sheet(str(EP / "animatic/stills.jpg"), per_shot=1, cols=10, scale=0.12))
    elif cmd == "qa":
        print(dict(duration=V.duration, shots=len(V.shots), max_shot=max(s["dur"] for s in V.shots if s["kind"] != "end")))
        for s in V.shots:
            if s["dur"] > 5.5 and s["kind"] != "end": print("long shot", s["id"], s["line"], round(s["dur"], 2))
    elif cmd == "times":
        print(V.sheet(sys.argv[3], times=[float(x) for x in sys.argv[2].split(",")], cols=4, scale=0.3))
    elif cmd == "chapters":
        print("\n".join(chapters()))
    elif cmd == "big":
        for t in sys.argv[2].split(","):
            V.still(float(t), str(EP / f"animatic/big_{t}.jpg"), 0.5)
    elif cmd == "animatic":
        V.render(str(EP / "animatic/animatic.mp4"), crf=30, preset="veryfast")
    elif cmd == "render":
        V.render(str(EP / "final/B-010.mp4"))

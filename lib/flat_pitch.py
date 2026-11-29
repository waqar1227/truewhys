"""lib/flat_pitch.py (B-010, 29 Nov 2026): Style F "Slow Light" sets, props and cast for the pitch-drop long video. TrueWhys original, code-drawn.
Set TW_FLAT_SIZE=1920x1080 before importing flat2d.  from flat_pitch import *
Palette (look.md): tar #17110D · jacaranda #8467C4 · eucalyptus sage #9DB8A0 · glass cyan #BFE3EA · bougainvillea #C2306B.
Props: rig (glass funnel of pitch on a stand, hanging drop, beaker with fallen drops, bell-jar dome, falling drop, wobble), bead_counter (drops 1..10),
spec_tag (museum specimen label on a string), date_stamp, pitch_lump/hammer/shards, louvres (window + jacaranda + sun stripes), wall_clock, calendar,
desk_lamp, armchair, mug, video_cam (2000), crt, webcam, phone_live, aircon, thermo, trophy, certificate, bunting, drip_wipe.
Sets: lecture_1927, hall (the corridor + cabinet, by era / time of day), vigil_room, expo, bench_close, storm_room, stage, dublin_lab, world_map.
Cast (stand-ins, no likeness): parnell, john (young keeper), john_old, stu1/stu2 (1927 students), ivy (today's visitor), fair1/fair2 (Expo visitors).
"""
import math
from flat2d import *
import cast2
from cast2_flat import char2

TAR = "#17110D"
TAR2 = "#2B211A"
JAC = "#8467C4"
JAC_L = "#B9A6E3"
SAGE = "#9DB8A0"
SAGE_L = "#D3E2D3"
SAGE_D = "#5E7A64"
GLASS = "#BFE3EA"
BOUG = "#C2306B"
WOOD = "#8A5A3A"
WOOD_D = "#5E3A24"
SUN = "#FFE7B0"
NIGHT = "#141A33"

cast2.EXPR.setdefault("sad", dict(lid=0.5, brow=((-14, 6), (-14, 6)), mouth="flat_down"))
cast2.EXPR.setdefault("sleepy", dict(lid=0.82, brow=((2, 6), (2, 6)), mouth="flat"))
cast2.CAST.update({
    "parnell": dict(name="Parnell", skin="#F1CDB0", iris="#4A5A6A", face="long", hair="short", hair_c="#8A8478", top="#6E7178", top2="#F4F1EA",
                    legs="#55585E", shoes=INK, moustache="#8A8478", glasses=True, coat=True, buttons=True, jaw=0.3, prop=None),
    "john":    dict(name="John", skin="#EBC09E", iris="#3E5A7A", face="round", hair="short", hair_c="#5B3A29", top="#C99A2E", top2="#F4F1EA",
                    legs="#4A4A55", shoes="#3A2618", glasses=True, buttons=True, jaw=0.2, prop=None),
    "john_old": dict(name="John", skin="#EBC09E", iris="#3E5A7A", face="round", hair="bald", hair_c="#D8DCE0", top="#C99A2E", top2="#F4F1EA",
                     legs="#4A4A55", shoes="#3A2618", glasses=True, buttons=True, beard="#D8DCE0", jaw=0.2, prop=None),
    "stu1":    dict(name="Student", skin="#E3B48E", iris="#3E5A4A", face="square", hair="short", hair_c="#3A2416", top="#F4EBD8", top2="#5E7A64",
                    legs="#4A4A55", shoes=INK, jaw=0.3, prop=None),
    "stu2":    dict(name="Student", skin="#F3D0B5", iris="#5B3A29", face="round", hair="bun", hair_c="#7A3E1E", top="#5E7A64", top2="#F4EBD8",
                    legs="#5E7A64", shoes=INK, jaw=0.0, prop=None, female=True, gown=True),
    "ivy":     dict(name="Ivy", skin="#C68E6A", iris="#2A1C14", face="long", hair="bun", hair_c="#1E1A24", top=BOUG, top2="#F4F1EA",
                    legs="#2E3B52", shoes="#F4F1EA", jaw=0.0, prop=None, female=True, hoodie=True),
    "fair1":   dict(name="Visitor", skin="#D8A580", iris="#4A2E1E", face="round", hair="fedora", hair_c="#E9DCC0", top="#3E8E9A", top2="#FFF4E0",
                    legs="#E9DCC0", shoes=INK, jaw=0.1, prop=None),
    "fair2":   dict(name="Visitor", skin="#F1C9A8", iris="#3E6A5C", face="long", hair="bun", hair_c="#C9A27A", top="#F2A6B8", top2="#FFF4E0",
                    legs="#6A7AA8", shoes=INK, jaw=0.0, prop=None, female=True),
})


# ------------------------------------------------------------------ labels
def spec_tag(g, txt, x, y, k=1.0, size=48, t=0.0, col=SAGE_L, ink=TAR, string=True):
    """Museum specimen tag hanging on a string from the top of the frame, swinging in (screen space)."""
    if k <= 0: return
    with g.screen():
        kk = ease_out(clamp(k))
        yy = y - (1 - kk) * (y + 120)
        sw = 0.16 * (1 - clamp(k * 1.2)) * math.sin(t * 9) + 0.02 * math.sin(t * 1.7)
        w = g.text_w(txt, size) + 90
        with g.at(x, yy - size * 1.1, sw):
            if string:
                g.line([(0, -yy - 40), (0, 0)], "#EDE3CF", 4, a=0.9)
            g.circle(0, 0, 9, None, "#EDE3CF", lw=4)
            with g.at(0, size * 1.1):
                g.poly([(-w / 2, -size * 0.6), (w / 2 - 30, -size * 0.6), (w / 2, 0), (w / 2 - 30, size * 0.6), (-w / 2, size * 0.6)],
                       col, ink, lw=6, r=10)
                g.circle(w / 2 - 34, 0, 9, "#3B4A3E", None)
                g.text(txt, -15, 2, size, ink, stroke=None)


def date_stamp(g, txt, x, y, k=1.0, size=96, col=BOUG, rot=-0.07):
    """Magenta date stamp that thuds on (screen space)."""
    if k <= 0: return
    with g.screen():
        s = 1.5 - 0.5 * back_out(clamp(k * 1.6), 1.3)
        a = clamp(k * 3)
        with g.at(x, y, rot, s):
            w = g.text_w(txt, size) + 70
            g.rc(0, 0, w, size * 1.45, None, col, lw=10, r=14, a=a)
            g.rc(0, 0, w - 26, size * 1.45 - 26, None, col, lw=4, r=8, a=a * 0.8)
            g.text(txt, 0, 4, size, col, stroke=None, a=a)


def big_word(g, txt, x, y, k=1.0, size=110, col="#FFF4E0", rot=-0.02):
    """Hook / key word: cream Lilita with a tar outline and a magenta drop shadow."""
    if k <= 0: return
    with g.screen():
        sc = back_out(clamp(k), 1.5)
        g.text(txt, x + 6, y + 10, size, BOUG, stroke=BOUG, sw=size * 0.2, rot=rot, sc=sc)
        g.text(txt, x, y, size, col, stroke=TAR, sw=size * 0.2, rot=rot, sc=sc)


def bead_counter(g, x, y, n, k_new=1.0, r=26, total=10, label=True, a=1.0):
    """Row of drop beads (screen space): n filled, the next one pops in with k_new; the 10th stays an empty outline."""
    with g.screen():
        if label:
            g.text("DROPS", x - 40, y, 40, "#EDE3CF", stroke=TAR, sw=8, anchor="r", a=a)
        for i in range(total):
            cx = x + i * (2.6 * r)
            if i < n - 1 or (i == n - 1 and k_new >= 1):
                drop_shape(g, cx, y, r, TAR, "#EDE3CF", lw=5, a=a)
            elif i == n - 1:
                with g.at(cx, y, 0, back_out(clamp(k_new), 1.8) + 1e-3):
                    drop_shape(g, 0, 0, r, TAR, "#EDE3CF", lw=5, a=a)
            else:
                drop_shape(g, cx, y, r, None, "#EDE3CF", lw=4, a=a * 0.55)


def drop_shape(g, x, y, r, fill, stroke=INK, lw=6, a=1.0, stretch=1.0):
    """Teardrop with its point up, centred on the bulb."""
    h = r * 1.7 * stretch
    k = 0.5523 * r
    d = (f"M{x} {y - h} C{x + r * 0.35} {y - h * 0.45} {x + r} {y - r * 0.4} {x + r} {y}"
         f" C{x + r} {y + k} {x + k} {y + r} {x} {y + r} C{x - k} {y + r} {x - r} {y + k} {x - r} {y}"
         f" C{x - r} {y - r * 0.4} {x - r * 0.35} {y - h * 0.45} {x} {y - h} Z")
    g.path(d, fill, stroke, lw=lw, a=a)


def drip_wipe(g, c, d=0.55):
    """Transition: a black drop falls through the frame at the start of a shot and splashes open (screen space)."""
    k = c.t / d
    if k >= 1 or k < 0: return
    with g.screen():
        y = -120 + ease_in(clamp(k / 0.55)) * (H / 2 + 120)
        if k < 0.55:
            g.rect(-20, -20, W + 40, H + 40, TAR, None, a=0.0)
            drop_shape(g, W / 2, y, 60, TAR, None)
        else:
            q = (k - 0.55) / 0.45
            g.circle(W / 2, H / 2, 60 + q * 1300, None, TAR, lw=(1 - q) * 160 + 1, a=1 - q * 0.6)


# ------------------------------------------------------------------ the experiment
def rig(g, x, base_y, s=1.0, t=0.0, stretch=0.4, beads=0, dome=True, dust=0.0, wobble=0.0, falling=None, lit=0.0,
        lift=0.0, cab=False, stem_glint=True, broken=0.0):
    """The pitch-drop funnel on its stand. stretch 0..1 = how far the hanging drop has stretched (1 = about to fall).
    beads = drops already in the beaker. falling = 0..1 a separated drop travelling to the beaker. lit = spotlight glow.
    lift = the dome lifted up (0..1), wobble = shake amount, broken = 0..1 the drop snapping off and dropping (beaker change)."""
    wob = wobble * math.sin(t * 38) * 0.02
    with g.at(x, base_y, wob, s):
        if lit > 0:
            g.glow(0, -330, 520, "#FFF1C8", a=0.35 * lit)
        if cab:
            g.rc(0, -330, 700, 760, "#3A2A20", INK, lw=10, r=14)
            g.rc(0, -330, 640, 700, "#2A231E", None, r=8)
        # wooden base
        g.rc(0, 14, 460, 44, WOOD, INK, lw=7, r=8)
        g.rc(0, 2, 440, 12, "#A8744E", None, r=4)
        # stand + ring clamp
        g.rc(-180, -260, 22, 520, "#6E747A", INK, lw=6, r=8)
        g.rc(-120, -455, 140, 18, "#6E747A", INK, lw=6, r=6)
        # beaker with fallen pitch
        bx, by_top, bh, bw = 0, -190, 170, 170
        g.rc(bx, by_top + bh / 2, bw, bh, GLASS, INK, lw=6, r=12, a=0.55)
        pile = min(1.0, beads / 9.0)
        if beads > 0:
            ph = 30 + 90 * pile
            g.path(f"M{-bw / 2 + 8} {by_top + bh - 6} L{-bw / 2 + 8} {by_top + bh - ph} Q{-30} {by_top + bh - ph - 30} 0 {by_top + bh - ph - 10}"
                   f" Q{30} {by_top + bh - ph - 34} {bw / 2 - 8} {by_top + bh - ph} L{bw / 2 - 8} {by_top + bh - 6} Z", TAR, None)
            for i in range(min(beads, 9)):
                g.circle(-48 + (i % 4) * 32, by_top + bh - 18 - (i // 4) * 26, 14, TAR2, None)
        g.line([(-bw / 2 + 20, by_top + 18), (-bw / 2 + 20, by_top + bh - 22)], "#FFFFFF", 6, a=0.5)
        # funnel (glass cone) full of pitch
        y0, y1 = -520, -350
        g.poly([(-130, y0), (130, y0), (14, y1), (14, y1 + 70), (-14, y1 + 70), (-14, y1)], GLASS, INK, lw=6, a=0.6)
        g.poly([(-112, y0 + 26), (112, y0 + 26), (10, y1 + 2), (10, y1 + 70), (-10, y1 + 70), (-10, y1 + 2)], TAR, None)
        g.ellipse(0, y0 + 26, 112, 14, TAR2, None)
        g.ellipse(0, y0, 130, 16, None, INK, lw=6)
        if stem_glint:
            g.line([(-90, y0 + 30), (-20, y1 - 10)], "#FFFFFF", 6, a=0.45)
        # hanging drop
        tip = y1 + 70
        st = clamp(stretch)
        if broken < 1:
            neck = 20 + 150 * st
            r = 16 + 14 * st
            nk = 9 - 6 * st
            dy = broken * 120
            g.path(f"M-10 {tip} C-10 {tip + neck * 0.35} {-nk} {tip + neck * 0.55} {-nk} {tip + neck * 0.75} L{nk} {tip + neck * 0.75}"
                   f" C{nk} {tip + neck * 0.55} 10 {tip + neck * 0.35} 10 {tip} Z", TAR, None)
            g.circle(0, tip + neck + dy, r, TAR, None)
            g.path(f"M{-nk} {tip + neck * 0.74} Q{-r} {tip + neck - r * 0.4 + dy} {-r} {tip + neck + dy} L{r} {tip + neck + dy} Q{r} {tip + neck - r * 0.4 + dy} {nk} {tip + neck * 0.74} Z",
                   TAR, None)
            g.circle(-r * 0.35, tip + neck + dy - r * 0.35, r * 0.22, "#FFFFFF", None, a=0.35)
        else:
            g.path(f"M-10 {tip} Q0 {tip + 40} 10 {tip} Z", TAR, None)
        if falling is not None and 0 <= falling <= 1:
            fy = tip + 60 + ease_in(falling) * (by_top + bh - 60 - (tip + 60))
            g.circle(0, fy, 22, TAR, None)
            g.circle(-7, fy - 7, 5, "#FFFFFF", None, a=0.35)
        # dome
        if dome:
            lift_y = -ease_io(clamp(lift)) * 420
            with g.at(0, lift_y):
                d = "M-280 0 L-280 -520 C-280 -700 280 -700 280 -520 L280 0"
                g.path(d + " Z", GLASS, None, a=0.16)
                g.path(d, None, INK, lw=7)
                g.ellipse(0, -655, 40, 18, GLASS, INK, lw=6, a=0.9)
                g.line("M-230 -80 L-230 -500 C-230 -610 -150 -640 -90 -650", "#FFFFFF", 10, a=0.45)
                g.line("M215 -120 L215 -300", "#FFFFFF", 6, a=0.3)
                if dust > 0:
                    rr = rnd(7)
                    for i in range(40):
                        g.circle(-260 + rr.random() * 520, -620 + rr.random() * 600, 3 + rr.random() * 4, "#D8CDB8", None, a=dust * 0.6)
                    g.path(d + " Z", "#C9BBA0", None, a=0.25 * dust)


def drop_tip_pt(x, base_y, s, stretch):
    """Screen position of the hanging drop's bulb (for macro cameras and labels)."""
    return x, base_y + s * (-350 + 70 + 20 + 150 * clamp(stretch))


# ------------------------------------------------------------------ room props
def louvres(g, x, y, w, h, t, sun=1.0, night=0.0, tree=True):
    """Tall louvred window, a jacaranda outside, warm sun (or night)."""
    sky = g.lgrad(x, y - h / 2, x, y + h / 2, mix("#CFE8F0", NIGHT, night), mix("#F6E6C8", "#2A2E52", night))
    g.rc(x, y, w, h, sky, INK, lw=8, r=6)
    if tree:
        with g.clip(rect=(x - w / 2, y - h / 2, w, h)):
            rr = rnd(int(x))
            g.rc(x + w * 0.1, y + h * 0.35, 26, h * 0.6, mix("#6A4A3A", "#1A1A2A", night), None)
            for i in range(16):
                g.circle(x - w * 0.4 + rr.random() * w * 0.9, y - h * 0.45 + rr.random() * h * 0.55, 40 + rr.random() * 50, mix(JAC if i % 3 else JAC_L, "#3A2E5A", night), None, a=0.95)
    for i in range(int(h // 46)):
        yy = y - h / 2 + 30 + i * 46
        g.rect(x - w / 2 + 8, yy, w - 16, 14, mix("#F4EBD8", "#5A5A7A", night), None, a=0.85)
    g.rc(x, y, w, h, None, INK, lw=8, r=6)
    g.rc(x, y, 14, h, "#6A5040", None)


def sun_stripes(g, x0, y0, t, k=1.0, n=4, ang=0.5, sweep=0.0, col=SUN):
    """Warm light stripes on wall/floor from the louvres. sweep moves them (time passing)."""
    if k <= 0: return
    for i in range(n):
        xs = x0 + i * 120 + sweep
        g.poly([(xs, y0), (xs + 70, y0), (xs + 70 + 600 * ang, y0 + 600), (xs + 600 * ang, y0 + 600)], col, None, a=0.16 * k)


def wall_clock(g, x, y, r, hours, col="#F4EBD8"):
    g.circle(x, y, r, col, INK, lw=8)
    for i in range(12):
        a = i / 12 * TAU
        g.line([(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78), (x + math.sin(a) * r * 0.9, y - math.cos(a) * r * 0.9)], INK, 5)
    ah = hours / 12 * TAU; am = (hours % 1) * TAU
    g.line([(x, y), (x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5)], INK, 10)
    g.line([(x, y), (x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75)], INK, 6)
    g.circle(x, y, 8, INK, None)


def calendar(g, x, y, top, big, flip=0.0, col="#F4EBD8"):
    """Wall calendar: a small top word (month/day) and a big word (year/day). flip 0..1 = a page flipping over."""
    g.rc(x, y, 230, 280, col, INK, lw=7, r=10)
    g.rc(x, y - 105, 230, 70, BOUG, INK, lw=7, r=10)
    g.text(top, x, y - 105, 40, "#FFF4E0", stroke=None)
    g.text(big, x, y + 30, 92 if len(big) <= 4 else 64, TAR, stroke=None)
    for i in (-60, 60):
        g.circle(x + i, y - 140, 10, "#6E747A", INK, lw=4)
    if 0 < flip < 1:
        hh = 210 * (1 - flip * 2) if flip < 0.5 else -210 * (flip - 0.5) * 2
        g.poly([(x - 115, y - 70), (x + 115, y - 70), (x + 115, y - 70 + hh), (x - 115, y - 70 + hh)], "#E6DCC4", INK, lw=5)


def desk_lamp(g, x, y, on=1.0, s=1.0, col=SAGE_D):
    with g.at(x, y, 0, s):
        if on > 0:
            g.poly([(-30, -250), (60, -250), (260, 30), (-220, 30)], "#FFE9A8", None, a=0.22 * on)
            g.glow(15, -230, 200, "#FFE9A8", a=0.5 * on)
        g.rc(0, 10, 160, 26, col, INK, lw=6, r=8)
        g.line([(0, 0), (-40, -160), (20, -250)], INK, 18)
        g.line([(0, 0), (-40, -160), (20, -250)], col, 10)
        g.poly([(-40, -300), (80, -300), (110, -230), (-70, -230)], col, INK, lw=6, r=6)


def armchair(g, x, y, s=1.0, col="#7A5A8A", draped=False, part="all"):
    """part: all | back (draw before a seated figure) | front (seat + arms, draw after it)."""
    with g.at(x, y, 0, s):
        if part in ("all", "back"):
            g.rc(0, -250, 300, 320, col, INK, lw=8, r=50)
        if part == "back":
            return
        g.rc(0, -90, 360, 140, shade(col, 0.9), INK, lw=8, r=30)
        g.rc(-180, -130, 70, 200, shade(col, 0.8), INK, lw=8, r=30)
        g.rc(180, -130, 70, 200, shade(col, 0.8), INK, lw=8, r=30)
        g.rc(-130, -5, 26, 40, WOOD_D, INK, lw=5); g.rc(130, -5, 26, 40, WOOD_D, INK, lw=5)
        if draped:   # a mustard cardigan over the back of the chair
            g.path("M-120 -390 Q0 -420 120 -390 L140 -230 Q100 -250 80 -200 L60 -330 L-60 -330 L-80 -200 Q-100 -250 -140 -230 Z", "#C99A2E", INK, lw=6)
            for i in range(3):
                g.circle(0, -350 + i * 40, 7, "#F4EBD8", INK, lw=3)


def mug(g, x, y, s=1.0, steam=0.0, t=0.0, col="#F4EBD8"):
    with g.at(x, y, 0, s):
        g.rc(0, -35, 60, 70, col, INK, lw=5, r=10)
        g.path("M30 -55 Q60 -55 60 -35 Q60 -15 30 -15", None, INK, lw=6)
        g.ellipse(0, -68, 26, 7, "#5A3A24", None)
        if steam > 0:
            for i in range(2):
                ph = (t * 0.7 + i * 0.5) % 1
                g.path(f"M{-10 + i * 18} {-80 - ph * 60} q10 -15 0 -30 q-10 -15 0 -30", None, "#FFFFFF", lw=4, a=steam * 0.6 * math.sin(ph * math.pi))


def video_cam(g, x, y, s=1.0, rec=1.0, t=0.0, flip=False):
    """2000-era video camera on a tripod, red REC light."""
    with g.at(x, y, 0, s):
        for dx in (-70, 0, 70):
            g.line([(0, -260), (dx, 0)], INK, 12)
            g.line([(0, -260), (dx, 0)], "#55585E", 6)
        with g.at(0, -300, 0, -1 if flip else 1, 1):
            g.rc(0, 0, 180, 90, "#3A3D44", INK, lw=6, r=14)
            g.rc(110, 0, 60, 60, "#22252A", INK, lw=6, r=8)
            g.circle(140, 0, 24, "#5A8AA8", INK, lw=5)
            g.rc(-40, -60, 80, 30, "#3A3D44", INK, lw=5, r=6)
            if rec > 0 and math.sin(t * 6) > -0.3:
                g.circle(-60, -15, 9, "#FF3B30", None, a=rec)


def crt(g, x, y, s=1.0, on=1.0, t=0.0, img=None, nosig=0.0):
    """Beige CRT monitor. img(g) draws into the screen (centred at 0,0, 300x220)."""
    with g.at(x, y, 0, s):
        g.rc(0, 0, 420, 340, "#D9CFB8", INK, lw=8, r=24)
        g.rc(0, 150, 200, 40, "#C9BFA6", INK, lw=6, r=8)
        g.rc(0, -10, 320, 240, "#1A2420", INK, lw=6, r=20)
        if on > 0:
            with g.clip(rect=(-160, -130, 320, 240)):
                if img: img(g)
                for i in range(12):
                    g.rect(-160, -130 + i * 20, 320, 3, "#FFFFFF", None, a=0.04)
        if nosig > 0:
            g.rc(0, -10, 320, 240, "#000000", None, r=20, a=nosig)
        g.circle(170, 140, 8, "#7ED957" if on > 0 else "#555555", None)


def webcam(g, x, y, s=1.0, t=0.0, live=1.0):
    with g.at(x, y, 0, s):
        g.line([(0, 0), (0, -160)], INK, 14)
        g.line([(0, 0), (0, -160)], "#55585E", 8)
        g.rc(0, 0, 120, 20, "#3A3D44", INK, lw=5, r=6)
        g.rc(0, -200, 110, 80, "#2A2D33", INK, lw=6, r=26)
        g.circle(0, -200, 26, "#5A8AA8", INK, lw=5)
        g.circle(-6, -206, 7, "#FFFFFF", None, a=0.6)
        if live > 0 and math.sin(t * 4) > -0.5:
            g.circle(42, -228, 8, "#FF3B30", None, a=live)


def phone_live(g, x, y, s=1.0, t=0.0, rot=0.0, stretch=0.8, skin="#E9BC98"):
    """A hand holding a phone showing the live stream of the drop."""
    with g.at(x, y, rot, s):
        g.rc(0, 40, 150, 190, skin, INK, lw=6, r=60)
        g.rc(0, -40, 170, 320, "#22252A", INK, lw=7, r=26)
        g.rc(0, -40, 148, 280, "#3B4A3E", None, r=14)
        with g.at(0, -10, 0, 0.32):
            rig(g, 0, 0, 1.0, t, stretch=stretch, beads=9, dome=False, stem_glint=False)
        g.rc(-40, -160, 64, 26, "#FF3B30", None, r=6)
        g.text("LIVE", -40, -160, 20, "#FFFFFF", stroke=None)
        g.rc(-60, 40, 30, 110, skin, INK, lw=5, r=14)


def aircon(g, x, y, s=1.0, on=1.0, t=0.0):
    with g.at(x, y, 0, s):
        g.rc(0, 0, 360, 150, "#E9E4DA", INK, lw=7, r=20)
        for i in range(5):
            g.rect(-150, 20 + i * 10, 300, 4, "#9AA3AD", None)
        g.circle(140, -40, 8, "#7ED957" if on else "#999999", None)
        if on > 0:
            for i in range(4):
                ph = (t * 0.8 + i / 4) % 1
                g.path(f"M{-120 + i * 80} {90 + ph * 140} q20 25 0 50", None, "#BFE3EA", lw=7, a=on * 0.8 * (1 - ph))


def thermo(g, x, y, level, s=1.0, hot=True):
    with g.at(x, y, 0, s):
        col = "#E2543B" if hot else "#5A9AD8"
        g.rc(0, -170, 60, 340, "#F4EBD8", INK, lw=7, r=30)
        g.circle(0, 10, 50, col, INK, lw=7)
        hh = 40 + 250 * clamp(level)
        g.rc(0, -hh / 2 - 5, 24, hh, col, None, r=12)
        for i in range(6):
            g.line([(16, -60 - i * 45), (30, -60 - i * 45)], INK, 4)


def trophy(g, x, y, s=1.0, t=0.0, shine=1.0):
    """Generic, slightly absurd award (no real design copied): a cup with a drop on top."""
    with g.at(x, y, 0, s):
        g.rc(0, 0, 220, 60, WOOD, INK, lw=7, r=8)
        g.rc(0, -60, 70, 70, "#C9A23A", INK, lw=7, r=6)
        g.path("M-130 -260 L130 -260 Q120 -110 0 -95 Q-120 -110 -130 -260 Z", "#E8C04A", INK, lw=7)
        g.path("M-130 -240 Q-200 -240 -190 -180 Q-180 -130 -110 -140", None, INK, lw=10)
        g.path("M130 -240 Q200 -240 190 -180 Q180 -130 110 -140", None, INK, lw=10)
        drop_shape(g, 0, -300, 34, TAR, INK, lw=6)
        g.line([(-90, -240), (-60, -140)], "#FFFFFF", 8, a=0.5)
        if shine > 0:
            sp = (t * 0.6) % 1
            g.circle(70, -200, 10 + 12 * math.sin(sp * math.pi), "#FFFFFF", None, a=0.7 * shine * math.sin(sp * math.pi))


def certificate(g, x, y, s=1.0, rot=0.03):
    with g.at(x, y, rot, s):
        g.rc(0, 0, 420, 300, "#F6EED8", INK, lw=7, r=6)
        g.rc(0, 0, 380, 260, None, "#C9A23A", lw=5, r=4)
        g.text("WORLD RECORD", 0, -80, 44, TAR, stroke=None)
        for i in range(3):
            g.line([(-140, -10 + i * 36), (140, -10 + i * 36)], "#B8AE98", 6)
        g.circle(120, 100, 40, BOUG, INK, lw=5)
        g.poly([(100, 130), (90, 190), (115, 175), (120, 195), (130, 135)], BOUG, INK, lw=4)


def bunting(g, x0, x1, y, t, sag=60, n=14, cols=(BOUG, JAC, SAGE, "#F2C14E", GLASS)):
    pts = []
    for i in range(n + 1):
        u = i / n
        pts.append((lerp(x0, x1, u), y + sag * math.sin(u * math.pi)))
    g.line(pts, INK, 4)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        mx_, my = (ax + bx) / 2, (ay + by) / 2
        sw = 6 * math.sin(t * 2 + i)
        g.poly([(ax + 6, ay), (bx - 6, by), (mx_ + sw, my + 60)], cols[i % len(cols)], INK, lw=4)


def pitch_lump(g, x, y, s=1.0, cracked=0.0):
    with g.at(x, y, 0, s):
        g.path("M-160 0 Q-170 -80 -100 -120 Q-20 -170 60 -140 Q150 -110 170 -40 Q180 0 160 0 Z", TAR, INK, lw=6)
        g.path("M-90 -100 Q-40 -130 10 -125", None, "#5A4A40", lw=8)
        if cracked > 0:
            g.line([(-20, -140), (0, -90), (-30, -50), (10, 0)], "#7A6A5A", 6, a=cracked)
            g.line([(0, -90), (60, -70)], "#7A6A5A", 5, a=cracked)


def shards(g, x, y, k, seed=3):
    rr = rnd(seed)
    for i in range(9):
        a = -math.pi * (0.1 + 0.8 * rr.random())
        d = 60 + 260 * k * (0.5 + rr.random())
        xx = x + math.cos(a) * d; yy = y + math.sin(a) * d * 0.6 + 200 * k * k
        sz = 26 + 30 * rr.random()
        with g.at(xx, min(yy, y + 10), rr.random() * 6 * k):
            g.poly([(-sz, 0), (0, -sz * 0.8), (sz * 0.9, -sz * 0.1), (sz * 0.3, sz * 0.6)], TAR, INK, lw=4)
            g.line([(-sz * 0.4, -sz * 0.2), (0, -sz * 0.6)], "#6A5A50", 4)


def hammer(g, x, y, rot=0.0, s=1.0):
    with g.at(x, y, rot, s):
        g.rc(0, 150, 40, 300, "#B07A4A", INK, lw=6, r=12)
        g.rc(0, 0, 200, 70, "#7A8088", INK, lw=7, r=10)
        g.rc(-110, 0, 30, 54, "#5E646C", INK, lw=5, r=6)


def floor(g, y, col="#B98C62", col2="#A27650", plank=180):
    g.rect(-400, y, W + 800, H + 400 - y, col, None)
    for i in range(-3, 15):
        g.line([(i * plank, y), (i * plank - 40, H + 200)], col2, 5)
    g.line([(-400, y), (W + 400, y)], INK, 7)


def wall(g, col_top, col_bot, y_floor):
    g.fill_all(g.lgrad(0, 0, 0, y_floor, col_top, col_bot))


# ------------------------------------------------------------------ sets
def lecture_1927(g, t, sun=1.0, board=True):
    """1927 lecture room: sage walls, louvred windows with jacaranda, chalkboard, a long bench."""
    wall(g, "#C9DCCB", SAGE, 860)
    with g.layer(0.7):
        for x in (230, 1690):
            louvres(g, x, 400, 300, 560, t, sun)
        if board:
            g.rc(960, 360, 900, 440, "#2F3E34", INK, lw=12, r=10)
            g.rc(960, 590, 920, 24, WOOD, INK, lw=6, r=4)
            g.line([(700, 300), (860, 300), (800, 420), (760, 420), (700, 300)], "#EDEDE0", 6, a=0.8)
            g.line([(780, 420), (780, 470)], "#EDEDE0", 6, a=0.8)
            g.circle(780, 495, 14, None, "#EDEDE0", lw=5, a=0.8)
            g.text("?", 1100, 380, 160, "#EDEDE0", stroke=None, a=0.8)
    sun_stripes(g, 420, 540, t, sun, ang=0.45)
    floor(g, 860, "#B98C62", "#A27650")


def hall(g, t, era="1930", night=0.0, sun=1.0, sweep=0.0, cal=None, clock=None, door=0.0):
    """The physics corridor with the cabinet niche, through the decades (era sets small details), day/night."""
    top = mix("#D3E2D3", "#262A48", night); bot = mix(SAGE, "#1C2040", night)
    wall(g, top, bot, 880)
    with g.layer(0.75):
        g.rc(960, 120, W + 200, 60, mix("#BFD2C0", "#20243F", night), None)
        louvres(g, 260, 420, 280, 520, t, sun * (1 - night), night)
        # doorway to the lecture theatre
        g.rc(1660, 560, 300, 640, mix("#6A4A3A", "#2A1E22", night), INK, lw=10, r=6)
        g.rc(1660, 590, 250, 580, mix("#3A2A22", "#100C10", night) if door <= 0 else mix("#FFF1C8", "#3A3448", night), None, r=4)
        g.circle(1560, 600, 10, "#C9A23A", INK, lw=4)
        if era >= "1960":
            g.rc(1660, 210, 220, 50, "#F4EBD8", INK, lw=5, r=8)
            g.text("LECTURE", 1660, 212, 30, TAR, stroke=None)
        if cal is not None:
            calendar(g, 640, 300, *cal)
        if clock is not None:
            wall_clock(g, 1280, 230, 80, clock)
        if era >= "2000":
            g.rc(1290, 460, 200, 140, "#E9E4DA", INK, lw=5, r=6)
            for i in range(4):
                g.rect(1210, 410 + i * 26, 120 + (i % 2) * 30, 10, "#B8AE98", None)
    if night < 1:
        sun_stripes(g, 300 + sweep, 520, t, sun * (1 - night), ang=0.55)
    floor(g, 880, mix("#9A7A5A", "#2A2433", night), mix("#86684A", "#221E2A", night))


def niche(g, x=960, y=880, night=0.0, w=760):
    """Recessed cabinet niche behind the rig."""
    g.rc(x, y - 380, w, 760, mix("#7E9A84", "#1A1E36", night), INK, lw=10, r=16)
    g.rc(x, y - 380, w - 40, 720, mix("#6E8A74", "#151A2E", night), None, r=10)


def vigil_room(g, t, hours=20.0, night=1.0, cups=3):
    """1979 night vigil: dark corridor niche, desk lamp, armchair, cups, a clock racing."""
    hall(g, t, era="1979", night=night, sun=1 - night, clock=hours)
    niche(g, 1060, 880, night)


def expo(g, t, crowd=1.0):
    """Expo 88 fair stall at noon: hot blue sky, bunting, a sail-shade stall, crowds."""
    g.fill_all(g.lgrad(0, 0, 0, 700, "#7FC4E8", "#E6F4F7"))
    with g.layer(0.4):
        for i in range(5):
            g.circle(200 + i * 400, 640, 220 + 40 * (i % 2), "#6FA07A", None)
        g.rc(1600, 430, 120, 420, "#E9E4DA", INK, lw=6, r=8)
        g.circle(1600, 220, 60, BOUG, INK, lw=6)
    with g.layer(0.7):
        g.poly([(420, 230), (1500, 180), (1400, 330), (520, 360)], "#F4EBD8", INK, lw=8)
        for x in (520, 1400):
            g.rc(x, 560, 22, 440, "#6E747A", INK, lw=5)
        bunting(g, 380, 1540, 250, t)
    g.rect(-400, 780, W + 800, 600, "#D9C7A0", None)
    g.line([(-400, 780), (W + 400, 780)], INK, 7)
    for i in range(10):
        g.rc(i * 220 - 100, 900, 120, 26, "#C9B488", None, r=10)
    if crowd > 0:
        with g.layer(0.85):
            rr = rnd(5)
            for i in range(14):
                x = 60 + i * 140 + rr.random() * 40
                col = [BOUG, JAC, "#3E8E9A", "#F2C14E", "#E9E4DA"][i % 5]
                bob = abs(math.sin(t * 3 + i)) * 6
                g.circle(x, 700 - bob, 34, mix("#C99470", "#F1CDB0", rr.random()), INK, lw=5, a=crowd)
                g.rc(x, 800 - bob, 90, 130, col, INK, lw=5, r=36, a=crowd)


def kiosk(g, x, y, s=1.0):
    with g.at(x, y, 0, s):
        g.rc(0, -150, 300, 300, "#F2C14E", INK, lw=7, r=10)
        g.poly([(-180, -300), (180, -300), (150, -380), (-150, -380)], BOUG, INK, lw=7)
        for i in range(4):
            g.rect(-150 + i * 80, -380, 40, 80, "#FFF4E0", None, a=0.6)
        g.rc(0, -230, 220, 60, "#FFF4E0", INK, lw=5, r=8)
        for i in range(3):
            g.rc(-70 + i * 70, -230, 30, 44, "#7FC4E8", INK, lw=4, r=4)


def bench_close(g, t, col=SAGE):
    wall(g, SAGE_L, col, 640)
    with g.layer(0.6):
        louvres(g, 1650, 300, 300, 500, t, 1.0)
    sun_stripes(g, 200, 300, t, 1.0, ang=0.4)
    g.rect(-400, 640, W + 800, 700, WOOD, None)
    g.rect(-400, 640, W + 800, 26, "#A8744E", None)
    g.line([(-400, 640), (W + 400, 640)], INK, 7)
    for i in range(6):
        g.line([(-400, 720 + i * 70), (W + 400, 720 + i * 70)], WOOD_D, 3, a=0.5)


def storm_room(g, t, flash=0.0, dark=0.0):
    hall(g, t, era="2000", night=1.0, sun=0.0)
    if flash > 0:
        with g.layer(0.75):
            g.rc(260, 420, 280, 520, "#E6ECFF", None, a=flash * 0.9)
            g.line([(220, 180), (270, 330), (230, 360), (300, 560)], "#FFFFFF", 8, a=flash)


def stage(g, t, spot=1.0):
    g.fill_all(g.lgrad(0, 0, 0, H, "#3A2458", "#1C1230"))
    with g.layer(0.6):
        for i in range(12):
            x = -40 + i * 180
            g.path(f"M{x} -20 Q{x + 45} 400 {x} 820 L{x + 180} 820 Q{x + 135} 400 {x + 180} -20 Z", JAC if i % 2 else shade(JAC, 0.8), None, a=0.85)
        g.rect(-40, -20, W + 80, 90, BOUG, INK, lw=8)
    g.rect(-400, 820, W + 800, 500, "#5A3A24", None)
    g.line([(-400, 820), (W + 400, 820)], INK, 7)
    if spot > 0:
        g.poly([(860, -20), (1060, -20), (1260, 900), (660, 900)], "#FFF1C8", None, a=0.14 * spot)
        g.ellipse(960, 880, 320, 50, "#FFF1C8", None, a=0.22 * spot)


def dublin_lab(g, t, rain=1.0):
    """1944-2013 Dublin physics lab at night: cool grey-blue, rain on a tall window, an old wooden bench."""
    g.fill_all(g.lgrad(0, 0, 0, 860, "#5E6E80", "#3A4656"))
    with g.layer(0.7):
        g.rc(1500, 380, 420, 600, "#24303E", INK, lw=10, r=6)
        g.rc(1500, 380, 12, 600, "#6A5040", None)
        g.rc(1500, 380, 420, 12, "#6A5040", None)
        if rain > 0:
            rr = rnd(int(t * 12))
            for i in range(30):
                x = 1300 + rr.random() * 400; y = 90 + rr.random() * 580
                g.line([(x, y), (x - 6, y + 30)], "#AFC4DA", 3, a=0.6 * rain)
        for i in range(4):
            g.rc(300 + i * 130, 250, 90, 260, ["#7A3A3A", "#3A5A7A", "#6A6A3A", "#4A3A6A"][i], INK, lw=5, r=6)
    floor(g, 860, "#4A4E58", "#3E424C")


def world_map(g, t, k=1.0, dots=1.0):
    """Night globe-map with viewer dots lighting up (live stream)."""
    g.fill_all(g.lgrad(0, 0, 0, H, "#1A2240", "#0E1428"))
    blobs = [(330, 330, 260, 150), (420, 640, 130, 190), (900, 300, 180, 110), (980, 560, 160, 220), (1350, 340, 340, 170),
             (1560, 700, 160, 110), (1250, 560, 90, 70)]
    for (x, y, rx, ry) in blobs:
        g.ellipse(x, y, rx, ry, "#2E3A5E", "#3E4A72", lw=4, a=k)
    rr = rnd(11)
    n = int(60 * clamp(dots))
    for i in range(n):
        x, y, rx, ry = blobs[i % len(blobs)]
        a = rr.random() * TAU; d = rr.random() ** 0.5
        px, py = x + math.cos(a) * rx * 0.8 * d, y + math.sin(a) * ry * 0.8 * d
        tw_ = 0.6 + 0.4 * math.sin(t * 3 + i)
        g.glow(px, py, 22, GLASS, a=0.6 * tw_)
        g.circle(px, py, 5, "#FFFFFF", None, a=tw_)
    g.glow(1610, 735, 70, BOUG, a=0.8)
    g.circle(1610, 735, 12, BOUG, "#FFFFFF", lw=4)

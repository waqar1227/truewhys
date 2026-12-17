"""New long-video thumbnails (owner 17 Dec 2026): one DIFFERENT outlier format per long (research/2026-12-17_thumbnail_formats_brief.md),
logged in research/thumbnail_tests.md. Code-drawn from each episode's own flat assets + cast; Lilita One; max 3 words; text != title.
python tools/thumbs_formats_1217.py  -> episodes/<ep>/final/thumb_v2.jpg + research/thumb_tests_1217_sheet.jpg"""
import os, sys, math
os.environ["TW_FLAT_SIZE"] = "1280x720"
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "lib"))
import cairocffi as cairo
from flat2d import *
from flat_fx import burst, arrow, qmark
from cast2_flat import char2
import flat_brain as FB
import flat_pets as FP
import flat_invent as FI
import flat_flight as FF
import flat_pitch as FPI

EPS = ROOT / "episodes"


def rays(g, cx, cy, col="#FFFFFF", a=0.06):
    for i in range(16):
        a0 = i * TAU / 16
        g.poly([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)),
                (cx + 2000 * math.cos(a0 + 0.12), cy + 2000 * math.sin(a0 + 0.12))], col, None, a=a)


def words(g, txt, x, y, size, col, rot=-0.05, stroke=INK):
    g.text(txt, x, y, size, col, stroke=stroke, sw=size * 0.22, depth=size * 0.09, rot=rot)


def red_ring(g, x, y, rx, ry, w=16, col="#FF2E2E"):
    g.ellipse(x, y, rx, ry, None, "#FFFFFF", lw=w + 12, rot=-0.08)
    g.ellipse(x, y, rx, ry, None, col, lw=w, rot=-0.08)


# L6 — format 6: red circle + arrow on the strange detail (the doorway itself). Words: BLAME THE DOOR
def l6(g):
    g.fill_all(g.rgrad(W * 0.66, H * 0.5, W * 0.85, "#2E8C7A", "#14463E", "#04120F"))
    rays(g, W * 0.66, H * 0.5)
    FB.doorway(g, 850, 700, 1.22, 0.85, wall="#3A4A44", door="#9A6A3E", inside="#FFE7B0", light=1.0)
    char2(g, "student", 860, 1330, 1150, "shocked", "down", "down", t=None, view="front", breathe=False, blink=False)
    qmark(g, 1080, 150, 150, "#FFC93C", 0.15, 1.0)
    red_ring(g, 850, 390, 250, 345)
    arrow(g, 470, 470, 640, 420, col="#FF2E2E", w=30, k=1.0)
    words(g, "BLAME", 255, 250, 136, "#FFFFFF")
    words(g, "THE DOOR", 270, 400, 116, PAL["yellow"])


# L7 — format 9: "vs" face-off, split colours. Words: VS + WHO WINS?
def l7(g):
    g.fill_all("#0B1A2B")
    g.poly([(0, 0), (700, 0), (580, H), (0, H)], "#2F7FC1", None)
    g.poly([(700, 0), (W, 0), (W, H), (580, H)], "#E0702A", None)
    with g.clip(rect=(0, 0, 640, H)):
        rays(g, 300, 360, a=0.08)
    FP.dog_face(g, 300, 330, 1.5, 0.0, "happy", brow=0.6, tongue=0.8, blink=0.0, look=(0.4, 0))
    FP.cat_face(g, 985, 330, 1.45, 0.0, "smug", ear_l=0.2, ear_r=0.6, look=(-0.4, 0), blink=0.0)
    g.line([(700, 0), (580, H)], "#FFFFFF", 18)
    burst(g, 640, 330, 110, 190, 12, PAL["yellow"], 12, k=1.0)
    words(g, "VS", 640, 345, 170, "#FFFFFF", rot=-0.08)
    words(g, "WHO WINS?", 640, 640, 112, PAL["yellow"], rot=-0.02)


# L8 — format 1: Then / Now split (the accident -> the thing in your kitchen). Words: OOPS / GENIUS
def l8(g):
    g.fill_all("#000000")
    with g.clip(rect=(0, 0, 640, H)):
        g.fill_all(g.rgrad(320, 330, 620, "#C9A46A", "#8A6A3E", "#2A1E10"))
        FI.magnetron(g, 420, 560, 1.0, 0.3, 1.0)
        burst(g, 260, 300, 90, 170, 10, "#FFE9B0", 9, k=1.0)
        FI.candy_bar(g, 260, 230, 1.35, 0.9, 1.0, rot=0.15)
    with g.clip(rect=(640, 0, 640, H)):
        g.fill_all(g.rgrad(960, 330, 620, "#7FE0F0", "#2F9FB8", "#0B3A4A"))
        rays(g, 960, 330, a=0.07)
        FI.microwave_modern(g, 960, 390, 1.1, 0.0, 1.0, 0.0, food=True)
        for i, (px, py) in enumerate(((780, 150), (1150, 170), (1180, 560), (760, 560), (1110, 90))):
            FI.popcorn(g, px, py, 34, 1.0, i * 0.7)
    g.line([(640, 0), (640, H)], "#FFFFFF", 14)
    g.rc(640, 360, 120, 120, "#FFFFFF", INK, lw=8, r=60)
    arrow(g, 600, 360, 690, 360, col="#FF5B4B", w=26, k=1.0)
    words(g, "OOPS", 300, 625, 128, "#FFFFFF", rot=-0.04)
    words(g, "GENIUS", 960, 625, 128, PAL["yellow"], rot=-0.04)


# L9 — format 10: cut-away / inside view of the plane at night. Words: LIGHTS OFF?!
def l9(g):
    g.fill_all(g.lgrad(0, 0, 0, H, "#060A1E", "#1A2350", "#3A2A5C"))
    R = rnd(17)
    for i in range(40):
        g.circle(R.uniform(0, W), R.uniform(0, 300), 2 + (i % 3), "#FFF4E0", None, a=0.6)
    for i in range(9):
        g.glow(80 + i * 140, 700, 40, "#FFB347", 0.8)
    FF.plane_side(g, 640, 270, 1.0, 0.0, lights=0.15, dir=1, wins=16)
    # magnifier "cut-away": a big circle showing the dark cabin inside, with the glowing floor path and EXIT sign
    cx, cy, r = 800, 250, 200
    g.circle(cx, cy, r + 14, "#FFFFFF", INK, lw=10)
    with g.clip(circle=(cx, cy, r)):
        g.fill_all("#070B18")
        for i in range(5):
            x = cx - 180 + i * 90
            g.rc(x, cy + 40, 70, 150, "#1E2A48", "#2E3E66", lw=4, r=18)
        for i in range(7):
            g.glow(cx - 200 + i * 66, cy + 150, 26, "#FFB347", 0.9)
            g.circle(cx - 200 + i * 66, cy + 150, 6, "#FFD68A", None)
        g.rc(cx, cy - 120, 150, 56, "#1B3A2A", INK, lw=5, r=8)
        g.glow(cx, cy - 120, 110, "#7DFF9A", 0.5)
        g.text("EXIT", cx, cy - 116, 42, "#7DFF9A", stroke=None)
        FF.eye_big(g, cx - 10, cy - 20, 70, pupil=0.85, k=1.0)
    g.line([(cx - r * 0.7, cy + r * 0.7), (cx - r * 1.05, cy + r * 1.05)], INK, 34)
    words(g, "LIGHTS", 330, 600, 124, "#FFFFFF", rot=-0.03)
    words(g, "OFF?!", 760, 600, 132, PAL["yellow"], rot=-0.03)


# L10 — format 8: timeline / clock (1930 -> today, nine drops, none seen). Words: NOBODY SAW
def l10(g):
    g.fill_all(g.rgrad(W * 0.3, H * 0.45, W * 0.8, "#3A3470", "#1C1A3A", "#08070F"))
    rays(g, W * 0.24, H * 0.45, FPI.JAC, a=0.07)
    g.glow(300, 330, 300, FPI.GLASS, a=0.3)
    FPI.rig(g, 300, 560, 0.62, 0.4, stretch=0.72, beads=6, lit=1.2)
    # timeline: 1930 -> 2014, nine drop markers
    x0, x1, y = 560, 1220, 250
    g.line([(x0, y), (x1, y)], "#FFF4E0", 14)
    drops = [1938, 1947, 1954, 1962, 1970, 1979, 1988, 2000, 2014]
    for i, yr in enumerate(drops):
        x = x0 + (yr - 1930) / (2014 - 1930) * (x1 - x0)
        FPI.drop_shape(g, x, y - 46, 22 + (i == 8) * 8, FPI.TAR if i < 8 else FPI.BOUG, stroke="#FFF4E0", lw=4)
        g.line([(x, y - 14), (x, y + 14)], "#FFF4E0", 6)
    g.text("1930", x0, y + 62, 54, "#FFF4E0", stroke=INK, sw=10)
    g.text("2014", x1 - 20, y + 62, 54, "#FFF4E0", stroke=INK, sw=10)
    FPI.wall_clock(g, 1120, 120, 70, 10.0)
    words(g, "NOBODY", 900, 470, 140, "#FFF4E0", stroke=FPI.TAR)
    words(g, "SAW", 900, 615, 140, PAL["yellow"], stroke=FPI.TAR)


JOBS = [("B-006-brain-glitches", l6), ("B-007-cats-vs-dogs", l7), ("B-008-accidental-inventions", l8),
        ("B-009-flight-secrets", l9), ("B-010-pitch-drop", l10)]


def render(fn, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    g = G(surf)
    fn(g)
    from PIL import Image
    Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    from PIL import Image
    ims = []
    for ep, fn in JOBS:
        out = EPS / ep / "final/thumb_v2.jpg"
        render(fn, out)
        ims.append(Image.open(out))
    sheet = Image.new("RGB", (5 * 330, 300), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((320, 180)), (i * 330, 0))
        sheet.paste(im.resize((168, 94)), (i * 330, 195))
    sheet.save(ROOT / "research/thumb_tests_1217_sheet.jpg", quality=85)
    print("ok")

"""B-010 long-video thumbnail A (1280x720; owner 26 Nov: ONE thumbnail): one big face with an extreme emotion + ONE strange object
(the glowing drop under the bell jar) + max 3 giant words (not the title), bright subject on a dark background. python episodes/B-010-pitch-drop/thumbs.py
"""
import os, sys, math
os.environ["TW_FLAT_SIZE"] = "1280x720"
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
import cairocffi as cairo
from flat2d import *
from flat_fx import arrow
from flat_pitch import *
from cast2_flat import char2
cast2.CAST["john_mid"] = dict(cast2.CAST["john"], hair_c="#9A948A")


def thumb_a(g):
    """Night: the drop glowing under the dome, about to fall; the keeper's shocked face. Words: MISSED IT!"""
    g.fill_all(g.rgrad(W * 0.68, H * 0.45, W * 0.75, "#3A3470", "#1C1A3A", "#08070F"))
    for i in range(16):
        a0 = i * TAU / 16
        g.poly([(W * 0.68, H * 0.45), (W * 0.68 + 2000 * math.cos(a0), H * 0.45 + 2000 * math.sin(a0)),
                (W * 0.68 + 2000 * math.cos(a0 + 0.12), H * 0.45 + 2000 * math.sin(a0 + 0.12))], JAC, None, a=0.07)
    g.glow(880, 400, 360, GLASS, a=0.35)
    rig(g, 880, 650, 0.88, 0.4, stretch=0.72, beads=6, lit=1.2)
    # a fat glossy drop, the focal point
    g.glow(880, 545, 110, "#FFFFFF", a=0.3)
    arrow(g, 1200, 280, 950, 500, col=BOUG, w=24, k=1.0)
    char2(g, "john_mid", 280, 20 + 1650, 1650, "shocked", "down", "down", t=None, view="3q", blink=False)
    g.text("MISSED IT!", 820, 650, 124, "#FFF4E0", stroke=TAR, sw=124 * 0.22, depth=124 * 0.09, rot=-0.05)


def render(fn, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    g = G(surf)
    fn(g)
    from PIL import Image
    Image.frombuffer("RGBA", (W, H), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    (EP / "final").mkdir(exist_ok=True); (EP / "animatic").mkdir(exist_ok=True)
    from PIL import Image
    out = EP / "final/thumb_A.jpg"
    render(thumb_a, out)
    im = Image.open(out)
    sheet = Image.new("RGB", (660, 470), (20, 20, 20))
    sheet.paste(im.resize((640, 360)), (0, 0)); sheet.paste(im.resize((168, 94)), (0, 362))
    sheet.save(EP / "animatic/thumbs_check.jpg", quality=88)
    print("ok")

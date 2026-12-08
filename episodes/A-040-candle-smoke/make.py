"""A-040 "candle relights through its own smoke" — NEW-3 Wow Short (~14 s loop), Style R objects only, 7 Dec 2026.
python episodes/A-040-candle-smoke/make.py plan              -> shots.json (fixed shot lengths; scene.py renders from it)
python episodes/A-040-candle-smoke/make.py sheet|anim|render [renders_dir]
The 3D frames come from scene.py (previews here, finals on Kaggle GPU). Unlike voice-timed episodes, the timeline is FIXED
(the picture leads: the first 2 s have no voice), and each voice line is placed at a set time inside its shot.
This file adds the 3-word hook text, one label, the corner badge, voice, real SFX and the room-tone bed (no music).
"""
import sys, json
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *

RDIR = Path(sys.argv[2]) if len(sys.argv) > 2 else EP / "renders"
import srplate
plate = lambda name: srplate.plate(RDIR, name)

SMOKE, SAFFRON = "#F2EEE6", "#FFB347"

# name, seconds, voice line starting in this shot, voice start (s into the shot), sfx [(s, name, gain)], transition
SHOTS = [
    ("hook_jump", 2.0, None, 0.0, [(0.0, "match_flare", 0.55), (0.38, "flame_whoosh", 0.75), (0.84, "flame_whoosh", 0.35), (0.95, "candle_flame", 0.30)], "cut"),
    ("slowmo_macro", 4.0, "L1", 0.10, [(0.0, "candle_flame", 0.12)], "cut"),
    ("wick_macro", 3.5, "L2", 0.05, [(0.0, "candle_flame", 0.10)], "cut"),
    ("side_repeat", 3.0, "L3", 1.75, [(0.22, "candle_blow", 0.50), (1.05, "match_strike", 0.45), (1.95, "flame_whoosh", 0.55)], "cut"),
    ("loop_top", 1.6, None, 0.0, [(0.22, "candle_blow", 0.50)], "cut"),
]


def label(name, txt, x, y, x2, y2, t0=0.6):
    """Plate + one saffron label with a thin pointer line (pops in at t0)."""
    base = plate(name)
    def fn(g, c):
        base(g, c)
        k = pop(c.t, t0, 0.3)
        if k > 0:
            with g.screen():
                with g.group(min(1.0, (c.t - t0) / 0.2)):
                    g.line(f"M {x} {y + 40} L {x2} {y2}", SMOKE, 6)
                    g.circle(x2, y2, 10, SAFFRON, INK, lw=4)
                g.text(txt, x, y, 104, SAFFRON, sw=104 * 0.2, depth=104 * 0.08, sc=k, rot=-0.03)
    return fn


class FixedVideo(Video):
    def build(s, end=False):
        t, out = 0.0, []
        for k, (name, dur, line, v0, sfx, tr) in enumerate(SHOTS):
            fn = label(name, "WAX GAS", 235, 900, 520, 1275) if name == "wick_macro" else plate(name)
            sh = dict(line=line, fn=fn, part=(0, 1), cam=still(), sfx=list(sfx), music=None, tr=tr, cap=False, cap_y=None, name=name, amb=None,
                      id=f"A-040_{k:02d}", start=round(t, 4), dur=dur, kind="3d", line_start=round(t + v0 - 0.05, 4))
            if line:
                s.voice0[line] = t + v0
            out.append(sh); t += dur
        s.shots, s.duration = out, round(t * FPS) / FPS
        s.nframes = int(round(s.duration * FPS)); s._words = None
        return s


V = FixedVideo(EP, title=("WATCH THE", "SMOKE"), keys=set(), music="none", amb="amb_room_quiet", title_out=1.45, sound="real")
V.title_y = 0.78                     # low, over the dark candle body: the smoke and the jump stay clear at the top
V.build()


def bloom(src, dst, thr=0.72, radius=0.018, gain=0.55):
    """Soft camera glow around the flames (a real lens blooms on a candle in a dark room): bright pixels above `thr`
    are blurred and added back. src/dst: renders dirs with <shot>/f_####.(png|jpg)."""
    import numpy as np
    from PIL import Image, ImageFilter
    src, dst = Path(src), Path(dst)
    for f in sorted(list(src.glob("*/f_*.png")) + list(src.glob("*/f_*.jpg"))):
        out = dst / f.parent.name / (f.stem + ".jpg")
        if out.exists():
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(f).convert("RGB"); a = np.asarray(im).astype(np.float32) / 255.0
        lum = a.max(2, keepdims=True)
        hi = np.clip((lum - thr) / (1 - thr), 0, 1) * a
        bl = Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius * im.width))
        b2 = Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius * im.width * 3.5))
        o = a + gain * (np.asarray(bl).astype(np.float32) / 255.0) + gain * 0.5 * (np.asarray(b2).astype(np.float32) / 255.0)
        o = np.clip(o, 0, 1)
        Image.fromarray((o * 255).astype(np.uint8)).save(out, quality=95)
    print("bloom done ->", dst)


def write_plan():
    out = [dict(id=sh["id"], name=sh["name"], line=sh["line"], start=sh["start"], dur=sh["dur"], frames=int(round(sh["dur"] * FPS)), words={})
           for sh in V.shots]
    (EP / "shots.json").write_text(json.dumps(dict(fps=FPS, w=W, h=H, duration=V.duration, shots=out), indent=1))
    print(f"{len(out)} shots, {V.duration:.2f} s, {sum(s['frames'] for s in out)} frames")
    for lid, t0 in V.voice0.items():
        L = V.T[lid]; print(f"  {lid} {t0:.2f}-{t0 + L['dur']:.2f} s  {L['text']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "plan":
        write_plan()
    elif cmd == "bloom":                      # make.py bloom <renders_dir> -> <renders_dir>_bloom
        bloom(RDIR, str(RDIR).rstrip("/") + "_bloom")
    elif cmd == "sheet":
        V.sheet(str(EP / "animatic/sheet.jpg"), per_shot=2, cols=5, scale=0.18)
    elif cmd == "anim":
        V.load_env(); V.mix()
        (EP / "animatic").mkdir(exist_ok=True)
        V.render(str(EP / "animatic/animatic.mp4"), crf=26, preset="veryfast")
    elif cmd == "render":
        V.load_env(); V.mix()
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / "final/A-040.mp4"))

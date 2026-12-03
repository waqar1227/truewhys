"""A-037 "magnet in a copper pipe" — standalone Short (≤ 10 s), Style R objects only, 3 Dec 2026.
python episodes/A-037-magnet-pipe/make.py plan            -> shots.json (timing for scene.py)
python episodes/A-037-magnet-pipe/make.py sheet|anim|render|qa [renders_dir]
3D frames from scene.py (previews here, finals on Kaggle GPU). This file adds the hook question (frame 1), one short label,
the corner badge, voice, music and real SFX via lib/flat2d.Video. No captions (owner 22 Nov).
"""
import sys, json
from pathlib import Path
EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "lib"))
from flat2d import *

RDIR = Path(sys.argv[2]) if len(sys.argv) > 2 else EP / "renders"
import srplate
plate = lambda name: srplate.plate(RDIR, name)

MIST, BLUE = "#E9EEF2", "#1E90FF"


def tag(name, items):
    base = plate(name)
    def fn(g, c):
        base(g, c)
        with g.screen():
            for wd, txt, x, y, size, col in items:
                try:
                    t0 = c.w(wd) - 0.1
                except KeyError:
                    t0 = 0.1
                k = pop(c.t, t0, 0.3)
                if k > 0:
                    g.text(txt, x, y, size, col, sw=size * 0.2, depth=size * 0.08, sc=k, rot=-0.03)
    return fn


V = Video(EP, title=("WHY IS IT", "FLOATING?"), keys=set(), music="mysterious/aquarium", amb="amb_workshop", title_out=2.35, sound="real")
V.title_y = 0.115                     # hook question at the very top, clear of the pipe tops (magnet visible in frame 1)
V.pause.update({"H1": -0.28, "L01": -0.65, "L02": 0.45})


def S(line, part, name, sfx=(), fn=None, tr="punch", amb=None):
    V.shot(line, fn or plate(name), part, sfx=list(sfx), name=name, tr=tr, amb=amb)


# hook: both released at frame 0; the coin hits the base at ~0.33 s (real coin clatter), the magnet glides
S("H1", (0, 1), "hook_drop", [(0.0, "whoosh_fast", 0.25), (0.33, "coin_drop", 0.6)], tr="cut")
S("L01", (0, "makes"), "inside_fall", [(0.05, "whoosh_cloth", 0.15)], tr="cut")
S("L01", ("makes", 1), "eddy_macro", [("swirl", "metal_scrape", 0.10)],
  fn=tag("eddy_macro", [("copper", "COPPER", W / 2, 1600, 120, MIST)]))
S("L02", (0, "Like"), "push_back", [("push", "whoosh_cloth", 0.25)])
S("L02", ("Like", 0.93), "exit_drop", [("brake", "metal_small", 0.55)], tr="cut")
S("L02", (0.93, 1), "loop_top", [], tr="cut")
V.build()


def write_plan():
    out = []
    for sh in V.shots:
        L = V.T[sh["line"]]
        words = {}
        for i, w in enumerate(L["words"]):
            k = "".join(ch for ch in w["w"].lower() if ch.isalnum())
            words.setdefault(k, round(V.voice0[L["id"]] + w["s"] - sh["start"], 3))
        out.append(dict(id=sh["id"], name=sh["name"], line=sh["line"], start=sh["start"], dur=sh["dur"], frames=int(round(sh["dur"] * FPS)), words=words))
    (EP / "shots.json").write_text(json.dumps(dict(fps=FPS, w=W, h=H, duration=V.duration, shots=out), indent=1))
    print(f"{len(out)} shots, {V.duration:.2f} s, {sum(s['frames'] for s in out)} frames")
    for s in out: print(" ", s["name"], s["start"], s["dur"], s["frames"])


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "plan":
        write_plan()
    elif cmd == "sheet":
        V.sheet(str(EP / "animatic/sheet.jpg"), per_shot=2, cols=5, scale=0.18)
    elif cmd == "qa":
        V.qa_numbers()
    elif cmd == "anim":
        V.load_env(); V.mix()
        (EP / "animatic").mkdir(exist_ok=True)
        V.render(str(EP / "animatic/animatic.mp4"), crf=26, preset="veryfast")
    elif cmd == "render":
        V.load_env(); V.mix()
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / "final/A-037.mp4"))

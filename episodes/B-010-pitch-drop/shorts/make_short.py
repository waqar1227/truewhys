"""B-010 cut Short C1 "the near misses", re-composed vertically (1080x1920) with its own hook and script (not a crop of L10):
frame 1 = night, the drop trembling under the dome, John nodding off beside it (clock tick at 0.0 s) + "3 NIGHTS. 1 DROP?";
answer/twist at the end ("right now, the next drop is hanging"), the last shot returns to the frame-1 composition so it loops.
python episodes/B-010-pitch-drop/shorts/make_short.py C1 sheet|qa|times <t,..> <out>|render
"""
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "lib"))
from flat2d import *
from cast2_flat import char2
from flat_pitch import *
import cast2

cast2.CAST["john_mid"] = dict(cast2.CAST["john"], hair_c="#9A948A")
SID = sys.argv[1] if len(sys.argv) > 1 else "C1"
DIRS = {"C1": "C1-pitch-drop"}
EP = HERE / DIRS[SID]
RX, RB = 600, 1430           # rig in the vertical frame


def tw(c, word, n=0, frac=0.5):
    try:
        return c.w(word, n)
    except Exception:
        return c.T * frac


def on(c, word, d=0.35, n=0, frac=0.5):
    return ease_out(seg(c.t, tw(c, word, n, frac), d))


def v_room(g, t, night=1.0, sun=0.0):
    top = mix("#D3E2D3", "#262A48", night); bot = mix(SAGE, "#1C2040", night)
    g.fill_all(g.lgrad(0, 0, 0, 1450, top, bot))
    with g.layer(0.75):
        louvres(g, 170, 520, 240, 560, t, sun * (1 - night), night)
        g.rc(RX, 1040, 820, 820, mix("#7E9A84", "#1A1E36", night), INK, lw=10, r=16)
    floor(g, 1450, mix("#9A7A5A", "#2A2433", night), mix("#86684A", "#221E2A", night))


def c_hook(g, c, end=False):
    v_room(g, c.gt, 1.0)
    st = 0.88 + 0.02 * math.sin(c.gt * 1.3) + 0.004 * math.sin(c.gt * 23)
    rig(g, RX, RB, 1.15, c.gt, stretch=st, beads=5, lit=1.0)
    with g.screen():
        wall_clock(g, 930, 640, 80, (c.gt * 3) % 12)
    if not end:
        nod = 0.06 * max(0.0, math.sin(c.gt * 2.2))
        char2(g, "john_mid", 210, 2030, 1080, "sleepy", "down", "hold", t=c.gt, view="3q", rot=nod)
        mug(g, 860, 1500, 1.2, steam=1.0, t=c.gt)
        big_word(g, "3 NIGHTS.", 540, 230, 1.0, 120)
        big_word(g, "1 DROP?", 540, 390, 1.0, 120)
    else:
        mug(g, 860, 1500, 1.2, steam=0.0, t=c.gt)


def c_shower(g, c):
    v_room(g, c.gt, 0.0, 1.0)
    rig(g, RX + 160, RB, 1.0, c.gt, stretch=0.96, beads=5)
    x = 380 - 300 * clamp(c.t / 2.0)
    char2(g, "john_mid", x, 1700, 1000, "sleepy", "down", "hold", t=c.gt, view="3q", flip=True)
    with g.at(x, 1700 - 0.62 * 1000):
        g.path("M-110 -20 Q0 40 110 -20 L100 60 Q0 100 -100 60 Z", "#F4F1EA", INK, lw=6)
    with g.screen():
        calendar(g, 830, 300, "SUNDAY", "1979")


def c_funnel(g, c):
    v_room(g, c.gt, 0.0, 1.0)
    rig(g, RX, RB, 1.15, c.gt, stretch=(c.gt * 0.25) % 1 * 0.9, beads=5)
    spec_tag(g, "TAR... A LIQUID", 540, 300, on(c, "tar"), 56, c.t)
    spec_tag(g, "1 DROP / DECADE", 540, 480, on(c, "decade"), 56, c.t)


def c_keeper(g, c):
    k79 = on(c, "1979", 0.5)
    v_room(g, c.gt, 0.0, 1.0)
    rig(g, RX + 120, RB, 1.0, c.gt, stretch=0.95 if k79 < 0.8 else 0.12, beads=5 if k79 < 0.8 else 6)
    k = ease_io(clamp((c.t - 0.5) / max(0.5, tw(c, "1979") - 0.6)))
    if k79 < 0.8:
        char2(g, "john", 300, 1750, 1000, "smile", "down", "hold", t=c.gt, view="3q", a=1 - k)
        char2(g, "john_old", 300, 1750, 990, "smile", "down", "hold", t=c.gt, view="3q", a=k)
        spec_tag(g, "52 YEARS", 540, 300, on(c, "fifty"), 64, c.t)
    else:
        with g.screen():
            calendar(g, 830, 300, "MONDAY", "1979")
        bead_counter(g, 230, 1820, 6, clamp((c.t - tw(c, "1979")) / 0.4), r=22, label=False)


def c_expo(g, c):
    tf = tw(c, "fell")
    g.fill_all(g.lgrad(0, 0, 0, 1300, "#7FC4E8", "#E6F4F7"))
    with g.layer(0.7):
        bunting(g, -40, 1120, 330, c.gt, sag=80, n=9)
    g.rect(-400, 1380, W + 800, 800, "#D9C7A0", None)
    g.line([(-400, 1380), (W + 400, 1380)], INK, 7)
    g.rc(700, 1400, 620, 60, WOOD, INK, lw=7, r=8)
    fall = clamp((c.t - tf + 0.35) / 0.35)
    rig(g, 700, 1370, 0.9, c.gt, stretch=0.97 if fall <= 0 else 0.12, beads=6 if fall < 1 else 7,
        falling=fall if 0 < fall < 1 else None)
    kx = on(c, "drink", 1.4)
    char2(g, "john_mid", 380 - 600 * kx, 1800, 1000, "smile", "down", "hold", t=c.gt, view="3q", flip=True)
    date_stamp(g, "1988", 830, 180, on(c, "1988", frac=0.02), 90)


def c_storm(g, c):
    tp = tw(c, "power")
    v_room(g, c.gt, 1.0)
    fl = max(0.0, 1 - abs(c.t - (tp - 0.6)) * 4)
    if fl > 0:
        with g.layer(0.75):
            g.rc(170, 520, 240, 560, "#E6ECFF", None, a=fl)
    rig(g, RX + 120, RB, 1.0, c.gt, stretch=0.97, beads=7, lit=0.7)
    dark = clamp((c.t - tp) / 0.12)
    video_cam(g, 230, 1700, 1.3, rec=1 - dark, t=c.gt)
    date_stamp(g, "2000", 830, 180, on(c, "2000", frac=0.02), 90)
    if dark > 0:
        with g.screen():
            g.rect(-20, -20, W + 40, H + 40, "#000000", None, a=0.92 * dark)


def c_end(g, c):
    c_hook(g, c, end=True)
    if on(c, "right") > 0:
        bead_counter(g, 200, 1830, 9, 1.0, r=24, label=False, a=on(c, "right"))


def build():
    V = Video(EP, title=None, cap_y=0.72, music="mysterious/hard_boiled", sid="B010C1", captions=False, amb="amb_night", sound="real", badge=0.7)
    V.shot("H1", c_hook, (0, "Then"), tr="cut", sfx=[(0.0, "clock_tick", 0.5)])
    V.shot("H1", c_shower, ("Then", 1), cam=push(1.0, 1.05, (540, 1000)), amb="amb_room_quiet", sfx=[("shower", "sink_tap", 0.35)])
    V.shot("L01", c_funnel, cam=push(1.0, 1.06, (560, 1000)), sfx=[])
    V.shot("L02", c_keeper, cam=push(1.0, 1.05, (540, 1000)), sfx=[("1979", "drip", 0.45)])
    V.shot("L03", c_expo, cam=push(1.0, 1.04, (560, 1000)), amb="amb_crowd", sfx=[("drink", "can_open", 0.4), ("fell", "drip", 0.5)])
    V.shot("L04", c_storm, cam=push(1.0, 1.05, (560, 1000)), amb="amb_thunder", sfx=[("power", "switch_light", 0.5)])
    V.shot("L05", c_end, cam=push(1.0, 1.06, (600, 1000)), amb="amb_night", sfx=[])
    V.build()
    from flat_split import split_long
    split_long(V, maxd=2.6, keep_cam=True)
    return V


if __name__ == "__main__":
    V = build()
    cmd = sys.argv[2] if len(sys.argv) > 2 else "sheet"
    if cmd == "sheet":
        print(V.sheet(str(EP / "animatic/stills.jpg"), per_shot=1, cols=8, scale=0.18))
    elif cmd == "qa":
        V.qa_numbers()
    elif cmd == "times":
        print(V.sheet(sys.argv[4], times=[float(x) for x in sys.argv[3].split(",")], cols=6, scale=0.2))
    elif cmd == "render":
        (EP / "final").mkdir(exist_ok=True)
        V.render(str(EP / f"final/B-010-{SID}.mp4"))

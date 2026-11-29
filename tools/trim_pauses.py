"""Shorten over-long pauses INSIDE narration lines without re-spending TTS quota (A-036, 29 Nov 2026).
python tools/trim_pauses.py episodes/<ep> [max_pause=0.34] [dots_pause=0.48]
Works on audio/lines/<id>.wav (cut by lib/voice_gemini.py) + timing.json: every inner silence longer than max_pause is cut down to
max_pause (dots_pause for lines whose text has "..." at that point, so dramatic beats stay), joined with 12 ms crossfades;
word times after each cut are shifted. Writes "pauses_trimmed" into timing.json so it is never applied twice.
Run BEFORE tools/tempo_lines.py. Natural breathing pauses (<= max_pause) are untouched."""
import sys, json
from pathlib import Path
import numpy as np
import soundfile as sf

ep = Path(sys.argv[1])
MAXP = float(sys.argv[2]) if len(sys.argv) > 2 else 0.34
DOTP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.48
tp = ep / "timing.json"
T = json.loads(tp.read_text())
if any(t.get("pauses_trimmed") for t in T):
    sys.exit("pauses already trimmed: re-run lib/voice_gemini.py <ep> 0 first to start from the original take")
total = 0.0
for t in T:
    wav = ep / "audio/lines" / f"{t['id']}.wav"
    a, sr = sf.read(wav)
    mono = a.mean(1) if a.ndim > 1 else a
    hop = int(sr * 0.01)
    e = np.array([np.sqrt(np.mean(mono[i:i + hop] ** 2)) for i in range(0, len(mono) - hop, hop)])
    thr = max(e.max() * 0.06, 1e-4)
    sil = e < thr
    runs, s = [], None
    for i, v in enumerate(sil):
        if v and s is None: s = i
        if not v and s is not None: runs.append((s, i)); s = None
    words = t["words"]
    cuts = []                                   # (start_s, remove_s)
    for s0, s1 in runs:
        if s0 <= 5 or s1 >= len(e) - 5: continue
        dur = (s1 - s0) / 100
        # "..." pause: the word before the gap ends with dots in the text
        prev = [w for w in words if w["e"] <= s0 / 100 + 0.15]
        dots = bool(prev) and "..." in t["text"] and t["text"].split("...")[0].strip().split()[-1].strip(".,?!").lower() == prev[-1]["w"].strip(".,?!").lower()
        keep = DOTP if dots else MAXP
        if dur > keep + 0.03:
            cuts.append((s0 / 100 + keep / 2, dur - keep))
    if not cuts: continue
    fade = int(sr * 0.012)
    out, pos = [], 0
    for c0, rem in cuts:
        i0, i1 = int(c0 * sr), int((c0 + rem) * sr)
        out.append(a[pos:i0])
        pos = i1
    out.append(a[pos:])
    y = out[0]
    for seg_ in out[1:]:
        n = min(fade, len(y), len(seg_))
        ramp = np.linspace(0, 1, n)
        if a.ndim > 1: ramp = ramp[:, None]
        y = np.concatenate([y[:-n], y[-n:] * (1 - ramp) + seg_[:n] * ramp, seg_[n:]])
    sf.write(wav, y, sr)
    for w in words:
        for key in ("s", "e"):
            sh = sum(rem for c0, rem in cuts if w[key] > c0)
            w[key] = round(max(0.0, w[key] - sh), 3)
    removed = sum(r for _, r in cuts)
    t["dur"] = round(len(y) / sr, 3)
    total += removed
    print(f"{t['id']}: -{removed:.2f} s ({len(cuts)} pauses)")
for t in T:
    t["pauses_trimmed"] = [MAXP, DOTP]
tp.write_text(json.dumps(T, indent=1))
print(f"total removed {total:.2f} s")

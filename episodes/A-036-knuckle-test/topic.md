# A-036 — This Doctor Cracked One Hand 36,500 Times to Test a Myth 🖐️

- **Type:** A (standalone Short), **Style T** (3D toon sets rendered on Kaggle GPU + cast v2.2 composited), 1080×1920, target ~30 s.
  Slot: **Sun 6 Dec 2026 18:00 UTC** if QA-passed and uploaded by 6 Dec 15:00 (owner 29 Nov: upload A-036 first, then move A-016 pwVCqe756X8 from Sun 6 Dec 16:00 to Sun 10 Jan 18:00);
  otherwise the planned **Sun 10 Jan 2027 18:00 UTC**.
- **Studio pattern 3** (research/studio_patterns_2026-11-25.md): person spotlight + one vivid number ("36,500 cracks", "50 years"), told as a
  **myth-vs-fact self-test** (the warning → the one-hand experiment → the verdict → the science). Not a "Why …?" explainer.
- **Category:** 6 Body (skill §8) → YouTube **28 Science & Technology**. Neighbours: A-035 paper (science/maths, Style R), L4-C2 stop signs, L5 everyday
  science (Style F) → body/myth is a different theme; ≤ 2 of one theme in a row kept.
- **Why this topic (data):** our best converters are relatable "you" body topics (brain freeze 1,160 / 93 % viewed, quicksand 1,118 + 6 subs, foot asleep);
  almost everyone has heard "you'll get arthritis" from a parent. A myth with a clear yes/no verdict gives an open loop from frame 1; the 36,500 number
  climbs on screen (Studio pattern 3: one vivid number). Not done by our model channels (checked research/*.json titles: no knuckle/joint videos).
- **Evidence-based change vs recent uploads:** A-035 (test) and A-034 (number) opened on an object; this opens on a face + an action SOUND (a real knuckle
  crack at 0.0 s, the mum's shocked face, the question). Line 2 raises stakes with a person ("So he tested it. On himself."), no background line.
  New: a real body sound as the hook (sound-first frame 1), and the verdict mid-video with a second mini-mystery (what IS the pop?) to hold the back half.
- **Titles considered:** This Doctor Cracked One Hand 36,500 Times to Test a Myth 🖐️ ✔ · The Doctor Who Cracked Only One Hand for 50 Years ·
  Does Cracking Your Knuckles Really Cause Arthritis? · One Hand Cracked, One Hand Not: a 50-Year Test · What Your Knuckle Crack Really Is.
- **Hook:** frame 1 = kitchen, young Hal mid-crack (hands pushed out, pop marks, knuckle crack at 0.0 s), his mum behind him gasping, on screen
  "ARTHRITIS?" (1 word). Voice states the claim in ~2 s.
- **Loop:** last shot = the same kitchen framing, Hal cracking again → first frame.
- **Real person:** Donald Unger (1998 letter, 2009 Ig Nobel) is NOT drawn as a likeness or named on screen; the video says "one doctor", our original
  character Hal stands in. Named only in the description's sources.
- **religion check: clear** (body science, a medical myth; no religious practice, belief, building, clothing or symbol).
- **Ethics:** no medical advice beyond the published finding; no injury shown; X-rays/MRI drawn in our own toon style.

## Production design (owner 27 Nov rule)
- **Style:** T — real 3D toon sets (lib/sets36.py, Blender Cycles on Kaggle GPU) with the 2D cast v2.2 composited (format of animated explainers; our own sets/cast).
- **Characters:** NEW lead **Hal** (cast2 `hal_young` dark hair, butter knit vest over a white shirt, taupe trousers → `hal_old` same outfit + white coat,
  grey hair, glasses, grey moustache) + NEW **Mum** (`mum`, dusty-rose dress, cream apron, greying bun). Not in the last 3 uploads (Gus R; L5/L4 flat casts).
- **Voice:** Gemini **Charon** (warm storyteller, fits a doctor's life story; not used by the neighbours A-035 Puck / L9-C1 Achird), per-line moods,
  `"split": "scenes"` (4 scene takes). Kokoro am_michael fallback.
- **Music:** one real-instrument track, light-curious (library/music/real), ducked ~20 dB under the voice.
- **Ambience + real SFX per scene:** kitchen (amb_kitchen/room tone, real knuckle crack, cup on table) · office (clock/room tone, page flips for the
  calendar, pen) · X-ray room (quiet hum, film clipped on a lightbox) · MRI (low machine hum) · joint (soft liquid pop).
- **Look:** look.md (cobalt / dusty rose / butter cream / taupe / X-ray ice).

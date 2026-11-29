# A-036 QA

## v1 final — 29 Nov 2026 — PASS
Style T: 11 static 3D toon plates rendered on Kaggle GPU (kernel truewhys-render-a036 v1, 2×T4, Cycles 128 spp, wall 2.2 min, render_log.md),
cast v2.2 + labels composited here (make.py render), 1080×1920, 30 fps, H.264/AAC, 35.3 s, −14.5 LUFS, true peak −2.6 dBFS.
Gemini voice Charon, 5 scene takes (voice/*.flac, 4 requests today + 1 on 28/29 Nov), over-long inner pauses trimmed to 0.34 s (0.48 s at "..." beats,
tools/trim_pauses.py, −6.6 s) + tempo 1.07, so the Short fits 35 s without cutting facts.
Contact sheets checked: plates (2 rounds), animatic with guide voice and with the real voice, and 16 frames of the final MP4.
- [x] Script researched, 2+ sources per claim (sources.md: Unger 1998 letter + Medical Daily + Live Science + Sci Am + Improbable; deWeber 2011 + Harvard Health;
      Kawchuk 2015 PLOS ONE + U Alberta + Science News; refractory 20 min: Wikipedia + Sci Am). Careful wording: crack "comes with" a bubble forming (2015 MRI), no medical advice.
- [x] Animatic checked and fixed: empty top band on push shots (camera clamp), 215-dot grid moved onto the hall screen, wrists/sleeves on the hand inserts,
      Hal smaller in the kitchen, floating-hand idea in the MRI shot dropped (pulsing scanner glow instead)
- [x] Frame 1: Hal mid-crack (real knuckle crack at 0.0 s + pop marks), Mum's shocked face + raised finger, "ARTHRITIS?" (1 word); frame-1 character height 0.50 (≥ 0.45)
- [x] Line 2 raises stakes ("So he tested it. On himself."); second mini-mystery ("So what's the pop?") holds the back half; last shot = frame-1 kitchen framing, Hal cracking again (loop)
- [x] New visual every ≤ 2.9 s (16 shots, first cut 2.8 s)
- [x] No burned-in captions (SRT to upload); in-picture English only short labels (ARTHRITIS?, LEFT, 2× A DAY, RIGHT, n YEARS, 36,500, NO ARTHRITIS, 215 PEOPLE, NO LINK, 2015 · MRI, POP!, 20 MIN)
- [x] Cast/arms check: Hal raises his LEFT hand (screen-right arm, fixed after the final-frame check); LEFT/RIGHT hand inserts are drawn as the back of a left/right
      hand (thumb on the correct side); Mum's warning finger; old Hal points at the films with one arm; no mirror flips, no turns needed
- [x] Voice: tools/voice_human_check.py **PASS** after trim + tempo (pitch sd 2.4–5.9 st per line, ranges 8–18 st, pace 3.1–5.1 syl/s, no monotone run;
      2 join WARNs at 2.9 s / 19.1 s = scene boundaries, covered by the ambience bed). Listen check (transcript of the final MP4): every line heard; the small model
      misheard "the pop?" as "the problem" under the bed; the line alone and the medium model hear "pop" clearly; a light-switch cue on that word was removed
- [x] Real sound: real Freesound CC0 knuckle cracks (2 new recordings), table tap, page flips, clock tick, cloth, glass tap, clap, rope stretch, cork pop, water bubbles
      + ambience beds (kitchen, office, hospital, classroom, quiet room) + real-instrument music "Onion Capers" (Kevin MacLeod, CC BY 4.0, credit in the description); 0 WARNING lines
- [x] Variety check (last 3 uploads in calendar order before Sun 6 Dec: A-035 paper Thu 3 Dec Style R · L4-C2 stop signs Fri 4 Dec Style F · L5 annoying science Sat 5 Dec Style F):
      vs L5 differs in style (T vs F), lead (new Hal + Mum), sets (1950s kitchen/office/X-ray/MRI/joint/hall), camera (eye-level push-ins, locked time-lapse, dive into the joint),
      music mood (bouncy piano/tuba), structure (myth-vs-fact person spotlight vs why-list), title shape ("This Doctor …" number claim, not "Why"), thumbnail layout → 8 of 8.
      Not 3 of one style in a row (F, F, T); not the same lead twice; "Why" titles in a row before it: 2 → this one is not a Why. (Fallback slot Sun 10 Jan: after A-010 F, L10 F → also passes.)
- [x] Look: own look.md (cobalt / dusty rose / butter cream / taupe / X-ray ice), checked vs the last 5 uploads, logged in docs/looks_register.md
- [x] Originality: own research, script, sets (lib/sets36.py), cast (Hal, Mum), staging; no reused clips; no creator names in metadata
- [x] Ethics + religion check: clear (real doctor not drawn or named on screen)
- [x] Thumbnail: final/thumb_v2.jpg (hook frame + "50 YEARS OF CRACKING", not the title word for word; readable at 94×168)
- [x] AI disclosure: NO — clearly animated toon sets + 2D cartoon cast, no photoreal people/places, no real person shown, no voice clone, no AI music (docs/ai_disclosure.md test); upload_meta.json + register
- [x] credits.md, sources.md, upload_meta.json (cat 28, publishAt 2026-12-06T18:00:00Z)
- [x] Schedule: Sun 6 Dec 2026 18:00 UTC (owner 29 Nov swap: ≥ 25 h after L5 Sat 5 Dec 17:00, 48 h before L5-C1 Tue 8 Dec 18:00); then A-016 → Sun 10 Jan 18:00

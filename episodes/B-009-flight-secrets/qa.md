# B-009 L9 QA

## v1 final (long) — 30 Nov 2026 — PASS
Style T: 3D toon plates from lib/sets9.py rendered on Kaggle GPU (kernel truewhys-render-b009 v1 24 plates + v2 4 night/dim row plates with the
reading-light blob removed, 2×T4, Cycles 128 spp, render_log.md); cast v2.2, diagrams (lib/flat_flight.py) and labels composited here (make.py render).
1920×1080, 30 fps, H.264/AAC, 6:38 (398.1 s), 123 shots, longest 5.1 s, −14.5 LUFS integrated, LRA 4.4 LU.
Voice: Gemini Charon, 21 scene takes with a mood on every line (direction.json, split scenes, both Gemini accounts, 28–30 Nov), FLAC masters in voice/.
Contact sheets checked: plates (v1 + v2 night row), animatic stills with the real voice and final plates (123 shots), 12 frames of the final MP4 + thumbnail.
- [x] Script researched, 2+ sources per claim (sources.md; sources listed in the description). Careful wording: "Not safety training: always follow your crew's briefing."
- [x] Animatic checked: shot order hook → 7 things (badge row) → recap → end screen; night row plate fixed (bulb in front of the camera, Kaggle v2)
- [x] Frame 1: dark cabin, Kai's raised arm + Nia's worried face, "LIGHTS OFF?" (2 words); line 2 raises the stakes ("It's in case you have to get out, fast.")
- [x] No burned-in captions (SRT to upload); in-picture English = short labels only (LIGHTS OFF?, ON PURPOSE, NEVER PROVEN, 1991 · USA, 2006, 873 PEOPLE, SALT/SUGAR %, SELFISH?, NOT RANDOM …)
- [x] Cast/arms check on the sheets: Kai at the window seat facing camera (3q flip fixed earlier, window now screen-right), masks on faces not in front of them,
      pilot hands on headset; no mirrored faces or wrong-side arms seen
- [x] Voice: tools/voice_human_check.py **PASS** (all 55 new lines; weakest L05; 12 join WARNs = scene boundaries with a change of silence floor or mood pitch,
      covered by the cabin ambience bed). Listen check: faster-whisper transcript of the final MP4 = 97.6 % word match (differences are digits for numbers);
      one phrase missed in the whole-file pass ("inside a real airplane cabin", F03) is heard clearly by small.en and medium.en on that 30 s stretch
- [x] Real sound: real cabin ambience bed (amb_plane_cabin), seatbelt chime/click, real jet, wind, clock + real-instrument music (7 Kevin MacLeod tracks, CC BY 4.0,
      credits in the description via audio/music_credits.txt); synth siren dropped (no clean CC0 recording) → **0 WARNING lines**
- [x] Variety check (last 3 uploads in calendar order before Fri 29 Jan: A-033 plane ashtray Tue 19 Jan Style R · A-022 padlock Sat 23 Jan Style R · A-019 ambulance
      Tue 26 Jan Style R): vs A-019 differs in style (T vs R), lead (Kai + Nia + pilot vs MPFB people), sets (airliner cabin/cockpit/sky/hangar), camera (2D push-ins on
      3D plates, top-down diagrams), music mood (light/travel → tense → warm), structure (countdown of 7 vs single why-explainer), title shape (listicle "(and 6 More …)"),
      thumbnail layout → 8 of 8. Not 3 of one style in a row (R R R before it, this breaks it with T). "Why" titles in a row: A-019 + L9 = 2 → **C1 renamed to
      "The 30-Second Reason You Put Your Own Mask On First"**. Aviation theme: A-033 is 3 posts earlier (≤ 2 of one theme in a row is kept).
- [x] Look: own look.md (navy #1B2550 / amber #F2A33A / cream #ECE3CF / teal #2C6E73 / red #D64A3B), logged in docs/looks_register.md
- [x] Originality: own research, script, sets (lib/sets9.py), plates, staging; no reused clips; no creator names in metadata
- [x] Ethics + religion check: clear
- [x] Thumbnail: final/thumb_A.jpg (Kai's shocked face ≥ 35 % height + OFF switch + "ON PURPOSE?!", 2 words, not the title)
- [x] AI disclosure: NO — stylised toon 3D sets + 2D cartoon cast, generic prebuilt TTS voice, real-instrument library music, no realistic people/places/events,
      no real footage (docs/ai_disclosure.md test); upload_meta.json + register
- [x] credits.md, sources.md, upload_meta.json (cat 28, publishAt 2027-01-29T14:00:00Z, new plan owner 30 Nov), chapters from make.py

## C1 mask first (Short) — 1 Dec 2026 — PASS
Re-composed vertical 1080×1920 with its own hook and script (not a crop of L9): vertical 3D toon cabin plates (Kaggle v1: v_row_day_bg/fg, v_sky_clouds) + cast v2.2.
33.8 s, 19 shots, first cut 1.57 s, longest shot 2.6 s, −14.7 LUFS, H.264/AAC.
- [x] Frame 1: masks already dropping, Kai + Nia shocked, "30 SECONDS?" (2 words), frame-1 character height 0.60; line 2 raises the stakes ("your own mask first. Even before your child's.")
- [x] Answer by the end ("Thirty seconds was all you needed"); last shot = frame-1 framing (loop); small Wy ✓ badge in the corner in the last 0.7 s; no end card
- [x] Stills checked: masks on faces (not in front), Nia's mask goes on at "help them", numbered 1/2 tags, fumble shot with the clock, dive chart; no wrong-side arms or flips
- [x] Voice: Gemini Achird, 3 scene takes, re-voiced 30 Nov–1 Dec with stronger per-line moods (fast/urgent → slow/firm → whisper → sharp/worried → warm → quiet);
      first pass FAILED mood contrast (0.92: take loudness matching flattened the whisper/sharp lines), fixed with per-line levels in direction.json "gain_db"
      (new lib option) → tools/voice_human_check.py **PASS** (contrast 1.2, pitch range 13.8 st, energy sd 2.4 dB; 2 join WARNs at scene boundaries under the cabin bed)
- [x] Real sound: cabin ambience bed, real mask hiss (spray), seatbelt chime/click, clock tick, wind, real jet, soft impact + "Drums of the Deep" (Kevin MacLeod, CC BY 4.0, credit in the description); 0 WARNING lines
- [x] No burned-in captions; labels only (30 SECONDS?, 35,000 ft, 30 s, 1/2, THIN AIR, CALM?!, THICKER AIR, 30 SECONDS)
- [x] Variety: previous upload is L9 itself (Sat 30 Jan follows Fri 29 Jan, a cut Short of it by design); title is not a "Why" ("The 30-Second Reason …"), vertical own staging
- [x] Thumbnail: final/thumb_v2.jpg (hook frame with the masks dropping + "YOU HAVE 30 SECONDS", not the title word for word)
- [x] AI disclosure: NO (same reasons as L9); register
- [x] upload_meta.json: cat 28, playlist Shorts, publishAt 2027-01-30T13:00:00Z (23 h after L9), "Full video" link to L9 filled at upload

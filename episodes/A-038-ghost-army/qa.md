# A-038 QA — The Fake Army That Lifted Tanks With Their Hands 🎈 (audit NEW-1, Story lane)

## v1 final — 16 Dec 2026 — PASS
Style T: 20 static 3D toon plates (9 sets + 11 decoy cut-outs) rendered on Kaggle GPU (kernel truewhys-render-a038 v3, 2×T4, Cycles 128 spp,
wall 2.4 min, render_log.md; v1/v2 were stuck in the queue 7–9 Dec and then blocked by the Kaggle token outage until 16 Dec), cast v2.2 + new
acting pack composited here (make.py render), 1080×1920, 30 fps, H.264/AAC, 54.5 s, −14.5 LUFS, true peak −2.5 dBFS.
Gemini voice Puck, 6 scene takes (voice/*.flac, 7 requests on 8 Dec), inner pauses trimmed to 0.32 s (0.45 s at "..." beats), L12 +6 dB / L10 +2.5 dB.
Contact sheets checked: preview plates (3 rounds), animatic (guide voice + real voice), final Kaggle plates, 19 frames of the final MP4 + loop/meadow fix check.

### Quality standard v3 (audit Part 7)
- [x] G1 topic: 4-S test in topic.md (stakes: witnesses could blow the deception; surprise: rubber tanks, 1,100 faking 30,000, lives saved;
      story: the guard + two Frenchmen; share line "they fooled a whole army with balloons and speakers"). religion check: clear. Freshness: our angle
      (the bicycle-witness moment as the frame) is a story, not a list; facts 2+ sources each (sources.md). Weight: "30 tons" (sources: 30–33 t), never the anecdote's 40.
- [x] G2 script: line 1 "Four soldiers just lifted a thirty-ton tank." (7 words, a statement of the impossible, not the title); line 2 raises stakes
      ("...and that was a big problem"); a new beat every 3–5 s (13 lines, 20 shots); humour beats: hat pop/jaw drops (0–6 s), Sarge's gulp (8 s),
      poke + Pierre falls off his bike (12–15 s), "Their weapons? Balloons" ×3 (23–28 s), radio "with nobody" (32–35 s), deflate + fold (36–40 s),
      button (51–53 s); twist in the last quarter (lives saved, secret 50 years, 41–48 s); last line = the button "The Americans... are very strong." over the frame-0 composition → loop.
- [x] G3 animatic: frame 0 already moving (GIs lifting/turning the tank, Frenchmen braking, brake squeal at 0.0 s); jaw-drop faces + tank fill > 40 % of frame;
      hook text "30 TONS?" (2 words). No shot static > 2.5 s (camera push on every shot + motion in each). Shot sizes: wide (road, meadow, archive), medium (GIs, radio),
      close-up (Sarge, Frenchmen), extreme close-up (the poke) = 4. No two same framings in a row. Big full-body reactions: Frenchmen braking + jaw drop (0 s),
      Pierre falls off the bike with anticipation + bounce (13–15 s), 4 GIs jump in triumph (43–45 s), Lanky's balloon-jump (39 s).
      Arms/turns checked: lift poses with both hands under the tank, cover-mouth hand fixed, headset/mic on the correct sides, 3/4 views face the middle; no mirror errors.
- [x] G4 sound: tools/voice_human_check.py PASS (pitch sd 4.15 st, range 14 st, no monotone stretch, pace cv 0.19, pause cv 0.57, mood contrast 1.57);
      join WARNs at scene boundaries (take edges: silence floor vs room tone) are covered by the ambience bed; the 50 s join is the intended quieter deadpan button.
      Listen check (faster-whisper small on the mix with music + SFX): every line heard word for word, first 3 s clear. Real SFX only (Freesound CC0: brake squeal,
      balloon rub, air hiss, compressor, engine, radio static, Morse, crickets, stamp, cheer…) + ambience under every scene; ONE music track "Hard Boiled"
      (Kevin MacLeod, CC BY 4.0, not used before on the channel), ducked under the voice; 0 synth fallbacks.
- [x] G5 variety: channel-grid test animatic/grid_g5.jpg (frame 1 vs the last 9 Shorts): the only outdoor deep-perspective road, crowd + a lifted tank, two huge
      foreground faces → cannot be mistaken for any. Variety check for the NEW slot Thu 14 Jan (last 3 uploads in calendar order: A-019 ambulance Tue 12 Jan R · A-032 bubble wrap Sat 9 Jan F ·
      L5-C2 spaghetti Thu 7 Jan F): vs A-019 differs in style (T vs R), lead (new Sarge + GIs + French cyclists), set (Normandy road/meadow/tent/archive), camera
      (low road wides, binocular POV, macro poke, crane over the meadow), music (noir "Hard Boiled"), structure (true story with stakes + twist + button vs why-explainer),
      title shape ("The Fake Army That…" vs a Why), thumbnail layout → 8 of 8. Not 3 of one style in a row (L5-C2 F, A-032 F, A-019 R, A-038 T); not the same lead twice; title not "Why".
- [x] G6 compliance: AI disclosure test (docs/ai_disclosure.md) → NO: clearly stylised 3D toon sets and 2D cartoon characters, no photoreal people/places/events,
      the real soldier (Arthur Shilstone) not drawn or named on screen, no real footage, no voice clone (prebuilt Gemini "Puck"), real-instrument CC BY music →
      upload_meta.json ai_disclosure + register. No copyrighted characters/footage, no insignia, flags or enemy symbols, no weapons fired, no violence/gore. sources.md, credits.md.
- [ ] G7 measure: 48 h / 7 d after 17 Dec (when the owner asks).

### Skill QA (§9)
- [x] Look: look.md (straw / hedgerow olive / cornflower / rubber slate / heather) checked vs the last 5 uploads (re-checked for 14 Jan: A-041 terracotta/banana green/aqua/tamarind/pink,
      A-019, A-032, L5-C2, L7-C1 — no shared main colour); logged in docs/looks_register.md
- [x] Final frames are full-resolution Kaggle GPU plates (no CPU render shipped); composited at 1080×1920
- [x] No burned-in captions (SRT uploaded); in-picture English only short labels (30 TONS?, RUBBER, 1944, 1,100, = 30,000, 15 MILES, ?, THOUSANDS SAVED, year counter, SECRET)
- [x] Shorts end: no end card; last shot = frame-0 composition held 1.4 s (loop); small Wy ✓ badge in the corner during the final line (≤ 0.7 s)
- [x] Thumbnail final/thumb_v1.jpg: hook frame + "…OF AIR!" under "30 TONS?" (not the title, true, readable at 94×168)
- [x] SEO: seo.md (tools/seo_research.py), title 50 chars (audit brief, not "Why"), description line 1 hook + "Ghost Army", line 2 twist, 24 tags, 5 hashtags incl. #shorts (owner 15 Dec)
- [x] Category 24. Uploaded 16 Dec 07:07 UTC as WiDF-lHSmKc (private, thumbnail true, SRT up) for Thu 17 Dec; the owner had meanwhile given Thu 17 Dec to A-022 and moved
      Ghost Army to **Thu 14 Jan 2027 13:00 UTC** (owner OK 16 Dec, STATUS) → rescheduled at once with tools/yt_reschedule.py, verified with videos.list (private, publishAt 2027-01-14T13:00:00Z).
      ≥ 6 h from Tue 12 Jan A-019 and Fri 15 Jan 14:00 L8.
- [x] Library: acting pack + GI/French cast (lib/cast2.py), lib/sets38.py, 12 new real SFX → library/index.md

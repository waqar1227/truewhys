# A-038 — The Fake Army That Lifted Tanks With Their Hands 🎈

- **Type:** A (standalone Short) = audit NEW-1, **Story lane** (audit Part 6.2), **Style T** (3D toon sets rendered on Kaggle GPU + cast v2.2 acting pack composited), 1080×1920, 45–60 s.
- **Slot:** Thu 17 Dec 2026 13:00 UTC (publishAt 2026-12-17T13:00:00Z). Kaggle submit ≥ 2 days before (target 10–11 Dec).
- **Category:** skill §8 cat 1 Hidden history → YouTube **24 Entertainment** (history story). Neighbours: A-026 tongue pole (body/winter, F) before, L6 brain glitches (psychology, F) after → different theme.
- **Title:** The Fake Army That Lifted Tanks With Their Hands 🎈 (48 chars, audit brief; "The … That …" pattern, does NOT start with "Why").
- **religion check: clear** (WWII deception unit, artists and balloons; no religious practice, belief, building, clothing or symbol).
- **Ethics:** no violence, no weapons fired, no enemy soldiers, flags or symbols ("the enemy" is never shown); no gore. Real people (Arthur Shilstone, Bill Blass) are NOT drawn or named on screen; our GIs and Frenchmen are original characters. Shilstone is named in the description's sources.

## 4-S test (audit Part 6.1) — PASS
1. **Stakes:** two civilians saw a secret; if the enemy learned the tanks were fake, the whole deception (and the soldiers' lives behind it) was dead. Plus an extreme number (a 30-ton tank lifted by four men).
2. **Surprise:** the tank is rubber, the "army" is 1,100 artists and sound men faking 30,000+, and their tricks are credited with saving thousands of lives.
3. **Story:** a guard (our GI "Sarge") with a problem: two witnesses on bicycles. Goal: keep the secret. Payoff: his deadpan answer.
4. **Share line:** "bro, they fooled a whole army with balloons and speakers 💀".

## Facts and the weight decision
- Every source tells the anecdote as "a 40-ton Sherman" (what the Frenchmen thought they saw). A real M4 Sherman weighed ~30–33 tonnes (Britannica "about 33 tons"; HistoryNet 76 mm combat weight 33 tons; historyofwar.org 30.1 t). We say **"a thirty-ton tank"** in the hook, **"30 TONS?"** on screen and in the description (supported by 3 sources; under-claims rather than over-claims).
- The source wording is "two Frenchmen on bicycles" (not "farmers"). Narration says **"two Frenchmen on bicycles"**; they are drawn as country cyclists (cap, beret), not labelled as farmers.
- The brief's chewing-gum patch is NOT in any source → dropped. The sourced gag is used instead: every night the dummies were deflated, packed and moved (Ghost Army Legacy Project, Brest) → a tank deflating with a sad squeak.

## Hook / loop
- **Frame 0:** a French country road, morning. Two Frenchmen on bicycles brake hard (real brake squeal at 0.0 s), jaws dropping, while four GIs lift a Sherman-shaped tank to shoulder height and turn it like a sofa. On screen: **"30 TONS?"** (2 words). Voice in ~2 s: "Four soldiers just lifted a thirty-ton tank."
- **Line 2 raises stakes:** "Two Frenchmen saw it... and that was a big problem."
- **Button:** the guard's answer "The Americans... are very strong." over the frame-0 composition (same road, same lift) → loops into frame 0.

## Evidence-based change (audit Parts 2/6, research/why_not_viral.md)
Old Shorts opened on a standing character + title question (stayed % median 50.5 %). This one opens mid-action with a physical absurdity, two big full-body reactions and a sound-first hook, tells a true STORY with stakes + twist + humour every ~8 s (the 4-S formula the audit tests with NEW-1…4). Target: stayed % ≥ 60 %, rel. retention 10 % ≥ 0.50.

## Production design (owner 27 Nov rule)
- **Style:** T — real 3D toon sets (lib/sets38.py, Blender Cycles on Kaggle GPU): Normandy country road with hedgerows (morning + night variants), a meadow full of dummy tanks (dusk), a sound half-track with huge speakers, a radio tent at night, an archive room (secret files), and a 3D toon dummy tank rendered as transparent cut-outs in 4 states (inflated side, inflated 3/4, sagging, flat) so the 2D cast can lift it.
- **Characters (NEW, original):** four GIs — **Sarge** (lead, deadpan, stubble, olive field jacket, M1-style helmet), **Lanky** (tall, glasses), **Red** (freckles, ginger), **Doc** (short, moustache); two French cyclists — **Pierre** (flat cap, mustard waistcoat, rolled sleeves) and **Marcel** (beret, blue work jacket, big moustache). No insignia, no flags. None used in the last 3 uploads.
- **Acting pack (new, reusable, lib/cast2.py + lib/cast2_flat.py):** expressions jawdrop + panic (extreme), grin, laugh, squint, wince; poses lift, brace, carry, headset, cover_mouth, facepalm, flail, thumbs, salute, point_up, hands_up; legs stand/wide/step/jump/sit (bike); full-body hop, lean and squash/stretch with anticipation + follow-through.
- **Voice:** Gemini **Puck** (lively, playful; not used by the neighbours A-026 / A-036 Charon), narrator persona "witty, dry storyteller talking to one friend; smiles on punchlines", per-line moods, `"split": "scenes"`, 0.3–0.5 s pauses before punchlines. Kokoro am_michael fallback.
- **Music:** one real-instrument track, sly / sneaky-light, ducked ~20 dB under the voice, out for the button; not the most-used tracks (Onion Capers was A-036) → "Mischief Maker" (Kevin MacLeod, CC BY 4.0) or a Freesound CC0 alternative.
- **Ambience + real SFX per scene:** road (countryside birds/wind, bicycle brake squeal, bike bell, rubber creak, grunts-free cloth rustle) · reveal (finger poke rubber squeak, air hiss) · meadow (wind, air compressor, rubber squeak) · sound truck (distant engine rumble from speakers, field wind) · radio tent (night crickets, radio static, Morse key) · night road (night ambience, long air hiss + squeak, canvas fold) · archive (room tone, filing drawer, paper, rubber stamp) · medal (soft applause far off) · button (birds again, bike bell).
- **Look:** look.md (straw / hedgerow olive / cornflower / rubber slate / terracotta).

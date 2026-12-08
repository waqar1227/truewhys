# A-041 — The Rats That Lost Their Tails On Purpose 🐀  (NEW-4, audit 7 Dec Part 8; topic changed 8 Dec by the production manager)

- **Type:** A (standalone Short), **Story lane**, **Style T** (3D toon sets rendered on Kaggle GPU + acting 2D cast composited), 1080×1920, 45–60 s (script 140 words ≈ 52–56 s).
- **Slot:** Tue 5 Jan 2027 13:00 UTC (`publishAt 2027-01-05T13:00:00Z`). Gemini voice 13–14 Dec or later; Kaggle after the A-040 render, ≥ 2 days before the slot.
- **Category:** skill §8 cat 1 "Hidden history" (also 2 "loopholes") → YouTube **24 Entertainment** (history story). Neighbours: Sat 2 Jan L7-C1 puppy eyes (animals, F) ·
  Thu 7 Jan spaghetti (F) → different category and style on both sides.
- **Title:** The Rats That Lost Their Tails On Purpose 🐀 (43 chars; "The … That …"; not "Why"; one emoji; "rats" at the front).
- **Freshness (G1, 8 Dec):** `tools/seo_research.py "rat bounty"` + yt-dlp searches. The story is very common: a **15.3 M-view Short "How A Rat Bounty Made The Plague Worse 😨"**
  (top result, plague angle; a 640 k re-upload credits @zackdfilms) and ~45 small explainers (mostly 2–14 min, 0–1.2 k views), several titled exactly like our
  working title ("The Rat Bounty That Created More Rats" ×2, "Hanoi Paid for Rat Tails. It Got More Rats." etc.). → We drop the working title and the
  "bounty backfired / plague worse" angle. **Our angle:** a comic mystery told from the tailless rat — hook = a live rat with no tail ("lost its tail… on purpose"),
  the official's rule-of-three horror (tails → tailless rats → rat farms), the clever locals as winners, and a loop where the same rat strolls back "to work".
  No plague-worse claim at all. Never copy any of them.
- **Evidence-based change (audit Parts 2/6):** the hook is a mystery statement spoken over a moving close-up (stamp slam on a mountain of tails + a tailless rat
  dashing across the desk, ≥ 40 % of frame), not a title read as a question; line 2 raises stakes (money); the story's "villain" is a bureaucracy, not a person or group.

## 4-S test (audit Part 6.1)
- **Stakes:** money + a loophole + a city full of rats (plague feared).
- **Surprise:** the reward made people keep rats alive — and farm them.
- **Story:** a proud official with a plan (goal: fewer rats) vs clever locals who read the rules better than he wrote them.
- **Share line:** "bro, they paid for rat tails so people just cut the tail off, let the rat go, and started FARMING rats".

## Facts (sources.md, 2+ per claim): Vann 2003 + Vann & Clarke book, Saigoneer/Vann interview, IFLScience, Wikipedia.
**religion check: clear** (a city health campaign and a bounty; no religion, belief, ritual, building, clothing or symbol shown or mentioned).
**Ethics:** cartoon rats (cute, never gross); no cutting shown, no blood (tails are already in the tray; the "taking the tail" beat is a cartoon *pop* behind a crate);
no mockery of Vietnamese people or any group: the locals are the clever winners, the joke is the official's rule; no flags, colonial insignia, uniforms or
pith helmets; neutral period clothing; no real person's likeness (the official, the rat catcher and the two locals are original characters, not named).

## Hook + loop
- Frame 0 (moving): low close-up on the bounty desk: a brass rubber stamp SLAMS down beside a heap of pink rat tails (stamp + tails ≥ 40 % of frame, dust puff,
  camera shake); in the same 0.5 s a grey rat with NO tail skids across the desk past the lens; on-screen "NO TAIL?" (2 words). The official's huge shocked face in the
  background (jaw drop) at 1.0 s.
- Line 1 (6 words, statement with tension): "This rat lost its tail... on purpose." Line 2 raises stakes and makes "on purpose" honest from second 3: "Because somebody got paid for that tail." (PM 8 Dec: title approved; make clear early that people took the tails; hook + thumbnail must differ from the 15 M Short — grid check vs its frame 1)
- Button: "And this little guy? Back to work." — the same tailless rat salutes, strolls off along the desk edge past the stamp → cut to frame 0 (the stamp slam) = loop.

## Production design (owner 27 Nov rule)
- **Style:** T — real 3D toon sets (lib/sets41.py, Blender Cycles on Kaggle GPU), 2D acting cast v2.2 (lib/cast2.py, new characters) + new reusable cartoon rats (lib/flat_rat.py).
- **Characters (all NEW, original):** **The official** (not named) (lead; proud, fussy; cream linen shirt, waistcoat and trousers, terracotta bow tie, straw boater,
  round glasses, waxed moustache; his horror grows in three steps) · **Bao the rat catcher** (rolled trousers, banana-leaf green shirt, lantern, rubber boots) ·
  **Lan and Minh, the clever locals** (Lan: terracotta blouse, hair in a bun, tally book; Minh: tamarind vest, flat cap; smug, winking — they win) ·
  **Ratty** the tailless rat (grey-mauve, pink ears and feet, a stump bandage, cheeky) + a crowd of toon rats. New leads, not like A-038 GIs or A-039 mapmakers.
- **Voice:** Gemini **Charon** (owner-approved sample; previous upload A-040 uses Achird, A-038 Puck). Narrator persona: "a witty, dry storyteller talking to one friend; smiles on
  punchlines". `"split": "scenes"`, a mood per line, 0.3–0.5 s pauses before punchlines. Voice day: 13–14 Dec or later (shared quota). Kokoro am_michael only as a fallback / timing guide.
- **Music:** sparing — "Mischief Maker" (Kevin MacLeod, CC BY 4.0; dulcimer/xylophone, bouncy; used once before in A-035, not in the last 9 uploads) under the setup; drops out on
  the hook, on "rats. Alive. With no tails." and on the farm reveal; back for the button.
- **Ambience + real SFX per scene:** bounty office: room tone + ceiling-fan hum + street murmur through the window, stamp thud, paper, coin clinks, tail pile "flop" (soft cloth) ·
  sewer: dripping water, echoing tunnel, lantern creak, rat squeaks + scurry · 1902 street: city ambience, cart/footsteps, rat squeaks · rat-farm edge: countryside birds/crickets
  at dusk, wooden crates, many squeaks. All real recordings (Freesound CC0 / library/sfx/real); rat squeaks fetched from Freesound (CC0).
- **Look:** look.md ("Tail Office, 1902": terracotta / banana-leaf green / duck-egg aqua / tamarind brown / tail pink).

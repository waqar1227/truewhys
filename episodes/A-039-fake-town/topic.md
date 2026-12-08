# A-039 — The Fake Town That Trapped Its Own Mapmaker 🗺️  (NEW-2, audit 7 Dec Part 8)

- **Type:** A (standalone Short), **Story lane**, **Style T** (3D toon sets rendered on Kaggle GPU + acting 2D cast composited), 1080×1920, 45–60 s (script 139 words ≈ 52 s).
- **Slot:** Tue 22 Dec 2026 13:00 UTC (`publishAt 2026-12-22T13:00:00Z`). Kaggle plates submitted ≥ 2 days before (target: by Sat 12 Dec).
- **Category:** skill §8 cat 1 "Hidden history" (a map-company story, also 10 "company story") → YouTube **24 Entertainment** (history story, audit brief).
  Neighbours: Sat 19 L6-C1 phantom buzz (psychology, F) · Thu 24 A-027 reindeer (animals, F) → different category on both sides.
- **Title:** The Fake Town That Trapped Its Own Mapmaker 🗺️ (46 chars; "The … That …"; not "Why"; one emoji). Changed 8 Dec from the audit's "The Fake Town That
  Accidentally Became Real 🗺️" (production manager approved): 3 existing Shorts use almost that exact title (seo.md).
- **Freshness (G1, 7 Dec):** YouTube search "Agloe fake town": ~15 mid-length explainers (2–10 min) with near-identical titles, all small (0–542 views) except
  vlogbrothers "Agloe, New York" (297 K, a 3-min vlog, 2014) and BRIGHT SIDE "Why Cartographers Put Fake Towns on a Map" (28 K). No Short on it in the
  top 20 (#shorts search returns only songs). Our angle is different and stronger: a 50-s story with a three-beat twist (trap → "Gotcha!" → it's real
  → **the government lists it as "not official"**) and the honest detail that the "store" was probably a lodge (description, comment bait). We never copy any of them.
- **Evidence-based change (audit Parts 2/6):** first NEW-formula Story Short with a **non-question tension hook** spoken in 7 words, a key object (giant pen nib
  + map dot) filling > 40 % of frame 0 and already moving, and comic reaction beats every ~8 s. Tests suspect 1 + 4 of the audit (story/stakes + humour).

## 4-S test (audit Part 6.1)
- **Stakes:** a cheat and a trap — copycats stealing a company's maps; a legal fight over a town that doesn't exist.
- **Surprise:** the copier was "innocent" because the fake town had become real — created by the trap itself; and decades later the US government listed it, "not official".
- **Story:** a smug mapmaker (goal: catch the thieves) → his trap works → the trap backfires on him.
- **Share line:** "bro, these mapmakers invented a fake town to catch copycats and people literally opened a business there because of the map".

## Facts (sources.md, 2+ per claim)
Agloe, NY: invented by General Drafting Co. (Otto G. Lindberg + assistant Ernest Alpers), 1920s–30s, initials anagram, dirt road near Roscoe;
on maps distributed by Esso; later on a Rand McNally map; Rand McNally said Agloe was real (a business named Agloe — famous telling "Agloe General Store",
local records/NYT 2014/Times Herald-Record 2016: a fishing lodge renamed Agloe Lodge); USGS GNIS "Agloe (Not Official)" 25 Feb 2014.
Not shown: courtroom/judge (not 2-sourced), "General Store" sign, logos, likenesses of real people.

**religion check: clear** (map-making and copyright history; no religion, belief, ritual, building, clothing or symbol involved).
**Ethics:** no violence; no real person drawn (original stand-in characters, not named on screen); no company logos; the rival company is not mocked
(its lawyers simply "smile"; the joke is on our own mapmaker and the trap).

## Hook + loop
- Frame 0 (moving): extreme close-up of a giant brass-and-ink pen nib slamming down on a road map; an ink dot bursts and "AGLOE" stamps beside it; on-screen
  "FAKE TOWN?" (2 words). 1.2 s later the camera dives into the dot and lands on a small roadside building with an "AGLOE" sign in empty hills, the owner waving.
- Line 1 (7 words, statement with tension): "This town was invented to catch thieves." Line 2 raises stakes: "The trap worked. That was the problem."
- Button (last line): "The trap caught… itself." while the pen lifts and slams the dot again = frame 0 (loop).

## Production design (owner 27 Nov rule)
- **Style:** T — real 3D toon sets (lib/sets39.py, Blender Cycles on Kaggle GPU), 2D acting cast v2.2 composited (lib/cast2.py, new characters).
- **Characters (all NEW, original):** **Otis** the mapmaker (lead; smug; slicked dark hair, thin moustache, oxblood waistcoat over a cream shirt, ochre bow tie,
  sleeve garters) · **Pip** his assistant (young, plum shirt, slate trousers, pencil) · **the rival's lawyer** (slate-grey suit, oxblood tie, briefcase) ·
  **Dot** the owner of the Agloe business (ochre plaid shirt, slate overalls, waving). Not used before; different from NEW-1's soldiers/farmers.
- **Voice:** Gemini **Achird** (friendly, warm; not used by the neighbours: A-036 Charon, older Shorts Charon/default, A-037/A-035 Puck).
  Narrator persona: "a witty, dry storyteller talking to one friend; smiles on punchlines". `"split": "scenes"`, a mood per line, 0.3–0.5 s pauses before punchlines.
  Voice day: 10–11 Dec (shared quota). Kokoro am_michael only as a fallback.
- **Music:** sparing — a light, sneaky pizzicato/plucked real-instrument track (caper mood): "Industrious Ferret" (Kevin MacLeod, CC BY 4.0, unused on the channel; A-038 uses "Hard Boiled") under the story; silence + ambience on
  "Gotcha!" and on the button. Avoid the most overused library tracks (not "Onion Capers", used in A-036).
- **Ambience + real SFX per scene:** map office: room tone + distant typewriters, pen nib scratch, ink stamp thud, paper rustle/slap, chair creak ·
  copycat window: tracing pencil · dirt road: outdoor countryside birds/wind, crow caw, screen-door/hammer at the business · rival office: clock tick, briefcase latch ·
  records office: page turn, rubber-stamp slam ("NOT OFFICIAL"). All real recordings (Freesound CC0 / library/sfx/bsb / library/sfx/real).
- **Look:** look.md (oxblood / ochre / slate-sage / deep plum / map-paper sage).

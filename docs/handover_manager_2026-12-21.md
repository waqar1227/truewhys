# Handover: TrueWhys production manager (21 Dec 2026)

Outgoing PM: session_01BQj2Det4V2YirRAq2pxwwF (stops now). Branch: **claude/laughing-newton-g4f09n** (git pull --rebase before every commit).
Read: CLAUDE.md (incl. the 21 Dec usage rules + character-upgrade tools), STATUS.md NEXT. Production only inside 06:00–11:00 UTC.

## Scheduled on YouTube (private + publishAt, verified from uploaded.json)
| publishAt (UTC) | episode | video id | title |
|---|---|---|---|
| 2026-12-22 13:00 | A-038-ghost-army | WiDF-lHSmKc | The Fake Army That Lifted Tanks With Their Hands 🎈 |
| 2026-12-24 13:00 | A-027-reindeer-eyes | _6wnNSSo4fU | Why Reindeer Eyes Turn Blue in Winter 🦌 |
| 2026-12-26 13:00 | A-017-cloudy-ice | S8zIxiPXHpE | Why Is Ice Cloudy in the Middle? 🧊 |
| 2026-12-29 13:00 | A-031-ball-drop | MC19B4dK33U | The Real Reason for the New Year's Eve Ball Drop 🎆 |
| 2027-01-01 14:00 | B-007-cats-vs-dogs | NnTHvcf23Vc | Cats vs Dogs: Who's Smarter, and Who Loves You More? |
| 2027-01-02 13:00 | B-007-cats-vs-dogs/shorts/C1-puppy-eyes | KnGjNdHW0l4 | Why Dogs Make Puppy Eyes at You |
| 2027-01-05 13:00 | A-041-rat-tails | UrzNErZIbb4 | The Rats That Lost Their Tails On Purpose 🐀 |
| 2027-01-07 13:00 | B-005-annoying-science/shorts/C2-spaghetti | Ydk7QtOzx7M | Why You Can't Break Spaghetti in Two 🍝 |
| 2027-01-09 13:00 | A-032-bubble-wrap | 3Kl_Unm5Uoc | How a Failed 1957 Wallpaper Became Bubble Wrap 🫧 |
| 2027-01-12 13:00 | A-019-ambulance | 1I_m4OaiQzE | Why Is AMBULANCE Written Backwards? 🚑 |
| 2027-01-14 13:00 | A-039-fake-town | L4bu3ZANZz0 | The Fake Town That Trapped Its Own Mapmaker 🗺️ |
| 2027-01-15 14:00 | B-008-accidental-inventions | NcqUJHj9Sd8 | Accidental Inventions: 7 Everyday Things Made by Mistake |
| 2027-01-16 13:00 | B-008-accidental-inventions/shorts/C1-microwave | boL0jEN4dNU | How a Melted Candy Bar Invented the Microwave 🍫 |
| 2027-01-19 13:00 | A-033-plane-ashtray | rXEOJ5qUawA | Why Do Planes Have Ashtrays If You Can't Smoke? ✈️ |
| 2027-01-23 13:00 | B-004-shape-secrets/shorts/C2-yellow-stop-signs | cXgM0GJELw0 | Why Stop Signs Used to Be Yellow 🛑 |
| 2027-01-26 13:00 | A-024-microwave-mesh | sJ8lsYNlHTk | Why Is There a Metal Mesh in Your Microwave Door? |
| 2027-01-29 14:00 | B-009-flight-secrets | XD-bFzgixPw | Airplane Secrets: Why the Lights Dim When You Land ✈️ |
| 2027-01-30 13:00 | B-009-flight-secrets/shorts/C1-mask-first | 4p2E94GpiLE | The 30-Second Reason You Put Your Oxygen Mask On First ✈️ |
| 2027-02-02 13:00 | A-023-foot-asleep | 3ZAI7vLZZkE | Why Does Your Foot Fall Asleep? 🦶 |
| 2027-02-06 13:00 | A-034-oxford-bell | nIITazsKXPk | This Bell Has Rung 10 Billion Times on the Same Batteries  |
| 2027-02-09 13:00 | A-010-wrinkly-fingers | AshEYTYzMyI | Why Your Fingers Wrinkle in Water but Your Face Doesn't |
| 2027-02-12 14:00 | B-010-pitch-drop | bWbn2fX5fPs | The Pitch Drop Experiment: One Drop Every Decade |
| 2027-02-13 13:00 | B-010-pitch-drop/shorts/C1-pitch-drop | WrvjIFGQsoU | He Waited 52 Years to See the Pitch Drop Fall 💧 |
| 2027-02-23 13:00 | A-016-onion-tears | pwVCqe756X8 | Why Onions Make You Cry |

Free/open slots: Thu 31 Dec (A-040 Candle, not uploaded yet), Tue 16 Feb, Thu Jan/Feb NEW-5…10 (STATUS.md), Sat 20 Feb, Fri 26 Feb (L11, decide 20 Jan).

## Open jobs
- **A-040 Candle (Thu 31 Dec 13:00 UTC)**, session session_01BQj2DdVoG2sUfJHH6MZosh (idle, last stopped on usage limit 18 Dec).
  Voice PASS, animatic + G5 passed, metadata ready, smoke shader fixed (48 spp). Kaggle kernel anam318/truewhys-render-a040 v3 pushed
  18 Dec 08:57 UTC: **status "KernelWorkerStatus.QUEUED"** at handover (~2 days queued). CPU timing: ~280–370 s/frame × ~423 frames ≈ 33–43 h on 4 cores.
  **Owner 20 Dec:** "wait till tomorrow; if Kaggle has not started, make it on your own system". → NEXT STEP 1.
- No other TrueWhys sessions active. Archived (done): A-038 Ghost Army, A-039 Fake Town, A-041 Rat Tails, thumbnails refresh, old PM.

## Kaggle facts learned
- Auth works (token re-saved 16 Dec). "Maximum batch GPU session count of 2" counts QUEUED kernels too: stuck queued jobs block slots.
  No cancel command: delete an unused own kernel (`kaggle kernels delete <id> -y`) to free a slot (done for a039 18 Dec).
- Stills render fine on session CPU (CLAUDE.md "Kaggle bypass"): A-039 12 plates 78 min, A-041 9 plates 58 min. Animations need GPU.

## Scheduled tasks
- TrueWhys: none (the one-shot Candle check was deleted at handover; do the check yourself as step 1).

## Decisions in force (details in CLAUDE.md / research/)
- 16 Dec diagnosis: first-second swipe is the bottleneck; magnet-style Wow lane retains 2×; NEW-5 (Thu 21 Jan) + NEW-6 (Thu 28 Jan) = Wow lane R.
- Long thumbnails: a different format per long (research/thumbnail_tests.md; owner pastes CTR).
- youtube-agent yt-* skills + /preupload checklist (YT-Channel-Saver) installed; /preupload PASS required before upload.
- Character upgrade (21 Dec): Quaternius UAL on MPFB 2 rig; CMU mocap after terms check; cinetic camera.md §1,2,4 + EconFable cast README ideas; test on one future shot only.
- MoneyPrinterTurbo / stock montage tools rejected; paid generators never used.

## Next steps (in order)
1. In the 06–11 UTC block: `/opt/c3d/bin/python tools/kaggle_px.py kernels status anam318/truewhys-render-a040`. If still QUEUED, wake the
   Candle session: render the same Cycles job on its CPU in resumable chunks (skip existing frames, one background job at a time), keep the Kaggle
   job queued, use whichever finishes first; upload by Wed 30 Dec, else move the slot (variety rules). Archive it once scheduled.
2. After Fri 18 Dec L6 went public: post the pinned comment for B-006 (`python lib/youtube.py comment episodes/B-006-brain-glitches/upload_meta.json`) if not done; then L7 after 1 Jan.
3. Character-upgrade test on one shot of a future episode (NEW-5 brief), per CLAUDE.md.
4. Then stop until the owner says resume (owner rule 17 Dec).

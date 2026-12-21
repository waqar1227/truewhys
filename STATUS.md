# STATUS (read the NEXT list first)

## NEXT (keep this list short; heartbeat does only these)
PM 21 Dec 06:06 UTC (manager session_01BQj2DckwZ4MvmS8fQ7c8Tu, on Default env: no Kaggle/YouTube access here): A-040 Candle moved to a FRESH session session_01BQj2DcLUeUGd6Zskasbnm9 (Truewhys env; old one archived at ~497k tokens). It checks Kaggle a040, CPU-renders if still QUEUED, uploads for Thu 31 Dec (or reports by Wed 30 Dec 12:00 UTC to move the slot), and checks/posts the B-006 pinned comment. Character-upgrade test waits (2-session cap: Candle + EconFable EF006 running).
KAGGLE FIXED 16 Dec (PM session_01BQj2Det4V2YirRAq2pxwwF): owner re-saved the token via the secure form; api.kaggle.com auth OK. Old kernels a038/a039/a040 ended ERROR; all 4 episode sessions told to re-push in slot order (a038, a039 first; max 2 GPU). NEW-1 Ghost Army lost Thu 17 (owner chose a backlog Short): finish render+QA, upload for Thu 14 Jan 13:00 UTC (owner OK 16 Dec; NEW-5…10 shift one Thursday later). Sat 26 Dec = A-017. 15 Dec research audit: research/2026-12-15_research_audit.md.
Read only: this list, CLAUDE.md, and the files a task names. Plan source: docs/audit/2026-12-07_growth_audit.md (Parts 6–11) + docs/audit/2026-12-07_schedule.json.
Old NEXT list (stale, history only): docs/status_archive_2026-12-07.md.

PLAN (owner 7 Dec 2026): Shorts Tue + Thu + Sat 13:00 UTC (18:00 PKT). Thursday = NEW-formula Shorts (Quality standard v3, audit Part 7), outside the
30-day-buffer pause; Tue/Sat = finished backlog. Long every 2nd Fri 14:00 UTC. A cut Short NEVER goes public before its long (first cut = next day Sat 13:00).
Max 1 post/day, ≥ 2 empty days/week, publishAt ≥ 1 h after upload, standalone ≥ 6 h from any other video. NO new long video until a Short theme breaks
out (one Short ≥ 10,000 views or 3 in one theme ≥ 5,000); decide L11 (Fri 26 Feb) on Wed 20 Jan.

CALENDAR (UTC, verified with videos.list 7 Dec after the 8 audit moves):
Tue 8 Dec A-035 paper moon (R, AI Yes) · Thu 10 A-030 Christmas lights (F) · Sat 12 A-036 knuckle (T) ·
Tue 15 A-026 tongue pole (F) · Thu 17 A-022 padlock (R; owner-authorised move from Sat 26 Dec, 16 Dec) · FRI 18 Dec 14:00 L6 brain glitches · Sat 19 L6-C1 phantom buzz ·
Tue 22 A-038 Ghost Army (T; moved from 14 Jan, 18 Dec: a039 Kaggle stuck) · Thu 24 A-027 reindeer (F) · Sat 26 A-017 cloudy ice (R; moved from 16 Feb, owner OK 16 Dec) ·
Tue 29 A-031 ball drop (F) · THU 31 NEW-3 candle smoke (R objects, Kaggle by Sat 26 Dec) · FRI 1 Jan 14:00 L7 cats vs dogs · Sat 2 L7-C1 puppy eyes ·
TUE 5 Jan NEW-4 A-041 "The Rats That Lost Their Tails On Purpose" (T) ✅ UrzNErZIbb4 scheduled 2027-01-05T13:00Z · Thu 7 L5-C2 spaghetti (F) · Sat 9 A-032 bubble wrap (F) ·
Tue 12 A-019 ambulance (R) · Thu 14 NEW-2 A-039 Fake Town (T) ✅ L4bu3ZANZz0 scheduled 2027-01-14T13:00Z · FRI 15 Jan 14:00 L8 inventions · Sat 16 L8-C1 microwave candy ·
Tue 19 A-033 plane ashtray (R, AI Yes) · Thu 21 NEW-6 · Sat 23 L4-C2 stop signs (F) ·
Tue 26 A-024 microwave mesh (R) · Thu 28 NEW-7 (R or F, not T) · FRI 29 Jan 14:00 L9 flight secrets (T) · Sat 30 L9-C1 mask first (T) ·
Tue 2 Feb A-023 foot asleep (F) · Thu 4 NEW-8 (T or R) · Sat 6 A-034 bell (F) ·
Tue 9 A-010 wrinkly fingers (F) · Thu 11 NEW-9 (T or R) · FRI 12 Feb 14:00 L10 pitch drop · Sat 13 L10-C1 pitch drop ·
Tue 16 Feb FREE · Thu 18 NEW-10 · free: Sat 20 Feb 13:00, Fri 26 Feb 14:00 (L11, decide 20 Jan).
NEW titles never start with "Why". NEW-5…10 topics: audit Part 8 backup list or the 9 Jan winner. Spare (made, not scheduled): L4-C3 caps, L4-C4 manholes.

TASKS in order:
000. Owner 17 Dec: archive finished sessions; run pending episodes one at a time: A-039 Fake Town ✅ done 18 Dec → A-040 Candle (Thu 31 Dec) → A-041 Rat Tails ✅ done 18 Dec (UrzNErZIbb4). Then STOP until the owner says resume.
00. 16 Dec diagnosis (research/2026-12-16_performance_diagnosis.md): first-second swipe is the bottleneck; magnet-style Wow lane retains 2x. NEW-5 (Thu 21 Jan) + NEW-6 (Thu 28 Jan) = Wow lane, Style R Blender physics, 10-20 s, phenomenon from frame 0.
0. Studio upgrade P1 (docs/studio_research/IMPLEMENTATION_PLAN.md): WanGP I2V test kernel on Kaggle T4 ONLY when no episode render needs the GPU; record real results in BENCHMARK_RESULTS.md.
1. NEW-1…NEW-4 started 7 Dec, each in its own session (briefs = audit Part 8): NEW-1 A-038 Ghost Army session_01BQj2DeDQJmjyVHga77mAQV (voice 8–9 Dec) ·
   NEW-2 A-039 Fake Town session_01BQj2DccUa7jCnUJFdpPUv8 (voice 10–11 Dec) · NEW-3 A-040 candle session_01BQj2DcLUeUGd6Zskasbnm9 (was …DdVoG2…; voice 12 Dec) ·
   NEW-4 A-041 Rat Bounty session_01BQj2DcePAah8SWme4ixtNG (voice 13–14 Dec+; the Pigeon session was blocked by the safety filter and archived 8 Dec). Each reports to this production session when uploaded.
2. Measurement: 48-h checks (stayed %, rel. retention 10 %, avg % viewed, likes/view, shares → topic_results.md, one lesson line):
   A-037 magnet 8–9 Dec (judge by stayed %, not views; 7 Dec: 2,851 views, 8 likes = 0.28 %, analytics not in yet) · A-036 14 Dec · A-035 10 Dec · then every new upload 2 days after it goes public.
   Owner 7 Dec (via session_01BQj2Dg2o8kJNQ8L8C68qLv): NO twice-weekly check, no scheduled check of any kind. Do 48-h/7-day measurements only when he asks.
3. Decision Sat 9 Jan (audit Part 10; do it when the owner asks): if ≥ 2 of NEW-1…4 beat the old median by ≥ 50 % on stayed % or 7-day views → 2 new-formula Shorts/week (Tue + Thu)
   and push the backlog later; only the Wow lane wins → shift there; nothing wins → test the next suspect.
4. After each long goes public: pinned comment (`python lib/youtube.py comment episodes/<B-ep>/upload_meta.json`), owner pins it + sets Related video
   on its cut Shorts: L6 18 Dec (B-006, cut zvHTp6BC06E) · L7 1 Jan (B-007, cut KnGjNdHW0l4) · L8 15 Jan (B-008, cut boL0jEN4dNU) ·
   L9 29 Jan (B-009, cut 4p2E94GpiLE) · L10 12 Feb (B-010, cut WrvjIFGQsoU). L5 (public 4 Dec): pinned comment if not yet posted; Related video on 7LX7R8f7GB4 + Ydk7QtOzx7M.
5. OWNER (audit Part 12): check "Altered content" = Yes in Studio on A-035 (8 Dec), A-033, A-037; paste "Viewed vs swiped away" for 3 Shorts once.
6. Trend swap allowed (CLAUDE.md); optional Sun 20 Dec trend Short (audit Part 8) only if the topic explodes.
Never: change A-020 (owner edited) · creator names in metadata.

## History

## Now: B-001 "Why Medieval Courts Put Animals on Trial" (7:38)
- [x] Research, script (85 lines), sources, topic
- [x] Shot plan (103 shots), sets, cast, compositor, music, SFX
- [x] Thumbnails A/B (final/thumb_A.jpg, thumb_B.jpg)
- [x] Kaggle final plates: 82/82 (6 Nov 23:31 UTC), in renders/ (not committed)
- [ ] Gemini voice ch0–7 after quota reset (08:00 UTC 7 Nov): `python lib/voice_gemini.py episodes/B-001-animal-trials` → `python episodes/B-001-animal-trials/plan.py`
- [ ] Final compose: `python lib/compose.py episodes/B-001-animal-trials --plates episodes/B-001-animal-trials/renders --out episodes/B-001-animal-trials/final/B-001.mp4`
- [ ] QA (qa.md), upload package: `python lib/upload_pkg.py episodes/B-001-animal-trials 2026-11-08T15:00:00Z`
- [ ] Upload private + publishAt 2026-11-08T15:00:00Z (lib/youtube.py), containsSyntheticMedia=false
- [ ] Cut Shorts C0–C7: vertical 1080×1920 plates on Kaggle, compose, QA — must be finished BEFORE scheduling B-001

## Release plan
- **Owner rule (7 Nov): schedule every QA-passed episode + its Shorts on YouTube immediately; never hold finished videos; no owner preview needed.**
- B-001 long video → all its cut Shorts (C0–C7) within the next 24 h, ~1 every 3 h (rendered + QA'd before the long video goes live) → standalone Shorts (new categories) in the following days → then B-002.
- No fixed dates: B-001 publishes only after every shot passes QA. Target Sun 8 Nov 15:00 UTC if QA passes.

## Quality upgrades before the B-001 final (owner: first impression matters)
- [x] Puppet shading: soft cel shadow + rim light matched to each set's key light
- [x] More set dressing (props, banners, plants, crowd depth) in square/court/vineyard
- [ ] Motion: camera moves checked in animatic; no static moments > 5 s
- [ ] Sound pass: listen-test by measurement (loudness, ducking, SFX levels)
- [ ] Full watch-through QA of the final at 1080p, contact sheet of every shot

## Notes
- Freesound and kenney.nl block this server (403). Use BigSoundBank (CC0) and OpenGameArt CC0 packs.
- Kaggle: dataset must be flat (no sub-folders); use OIDN denoiser (OptiX weights missing).
- Gemini TTS free tier: 10 requests/day/model; Pro TTS has no free quota.
- YouTube token scopes: upload, force-ssl (comments/playlists), analytics read-only.

## Update 6 Nov 2026, 16:50 UTC
- Final long-video plates rendering on Kaggle (2 runs in parallel, chapters 0–3 and 4–7), expected done ~23:30 UTC.
- Vertical Shorts generator done (lib/shorts.py): 7 Shorts planned, 28–63 s, re-aimed 9:16 cameras, hooks open on the strongest shot,
  documents zoomed for phones, Wy end card. Short plates render on Kaggle after the hook voice exists (7 Nov).
- 7 Nov after ~08:00 UTC: Gemini voice for chapters 0–7 (8 requests) + all hooks/outro (1 request), then plan.py, final compose, QA.
- B-002 draft written (episodes/B-002-worst-jobs): "Would You Survive These 8 Jobs From Old England?" — ranked list, category 3,
  987-word script v1, sources table (2+ per claim). Owner approved (6 Nov); title chosen: "Would You Survive These 8 Jobs From Old England?".
  Gemini quota: B-001 uses 9 requests on 7 Nov, so B-002 voice (9 requests) is 8 Nov at the earliest.

## Update 6 Nov 2026, 20:50 UTC
- Kaggle final plates still running (both kernels), expected ~23:30 UTC; waiter armed.
- Shorts upload packages ready: `python lib/upload_shorts.py episodes/B-001-animal-trials <long publishAt>` →
  shorts/<CID>/upload_meta.json + upload_shorts.md (C0 +1 h, then every 3 h, all within 24 h).
- lib/youtube.py: `--long <id>` fills the full-story link, adds to playlist, posts the pinned comment, writes uploaded.json (no double uploads).
  Related video on each Short is set in YouTube Studio (not in the API) — tell the owner after upload.

## Update 7 Nov 2026, 02:50 UTC
- B-001: all 82 long-video plates rendered + QA'd (night wall rebuilt, two edge-cropped characters fixed). Test edit of ch 4 sent to owner.
- B-001 next: Gemini voice after ~08:00 UTC (9 requests) → plan.py → shorts.py → Shorts plates on Kaggle → final compose, mix, QA.
- B-002: Kokoro guide voice, shot plan (98 shots, 6:41), preview stills, **animatic v1 sent to owner for approval**
  (episodes/B-002-worst-jobs/animatic/animatic_v1_kokoro.mp4, not committed: 60 MB). Coroners' Roll fact verified.
- Shorts upload packages ready (lib/upload_shorts.py); uploader handles playlist, comment, long-video link.

## How to resume in a new Claude Code account (if access is ever lost)
1. Connect GitHub and open the private repo **TrueWhys**, branch `claude/laughing-newton-g4f09n` (all work is here).
2. Create a cloud environment "TrueWhys" (network Full) and re-enter the keys: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN,
   KAGGLE_USERNAME, KAGGLE_API_TOKEN, FREESOUND_API_KEY, PIXABAY_API_KEY, SKETCHFAB_API_TOKEN, and the Gemini key as a network secret.
3. Ask Claude to read CLAUDE.md and STATUS.md, run setup.sh, regenerate music (`python lib/music.py library/music/procedural`),
   and re-create the scheduled heartbeat (every 4 h).
4. Rendered plates: re-download from Kaggle (`kaggle kernels output waqarahmed51/truewhys-render-<id>`) into episodes/<id>/renders/.
   Voices: regenerate with lib/voice_gemini.py (or Kokoro lib/voice.py). Uploaded videos live on YouTube.

## Update 7 Nov 2026, 18:10 UTC
- **B-001 uploaded and scheduled on YouTube:** https://youtu.be/9C-9O0c6VqM — private, publishAt 2026-11-08T15:00:00Z, thumb_A, playlist Full Stories.
  TODO after 15:00 UTC 8 Nov: post + pin the comment (API refused before publish); owner sets nothing else.
- B-001 Shorts: composed, QA'd; 5 re-composed with pop-word fit fix → then upload with `--long 9C-9O0c6VqM` (slots +1 h, every 3 h).
- Facebook: Page ID/name in env, token as network secret for graph.facebook.com — **token expired 7 Nov 17:00 UTC (short-lived)**; owner must save a long-lived Page token.
- TikTok: connected in Metricool (brand id 7942824, account "truewhys", timezone Asia/Karachi). Metricool needs a public video URL.
- Social packages: `python lib/crosspost.py episodes/<ep>` → social/plan.json + README.md (captions, times, files). B-001: 15 posts ready
  (7 TikTok + 7 Facebook Reels from 16:30 UTC 8 Nov, long video on Facebook 15:00 UTC 9 Nov). Waiting for: Facebook long-lived token,
  owner's choice of hosting for Metricool (A: file host, B: manual upload).
- B-002 part 2 plates (chapters 4–8, job_D, ~5 h): start Mon 9 Nov ≥ 00:30 UTC (new Kaggle week; this week ≈ 26.6 h used).
- B-002 Gemini chapter voice: 8 Nov after 08:00 UTC (9 requests), then plan.py, compose, QA, schedule.

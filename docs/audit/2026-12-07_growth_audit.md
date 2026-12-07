# TrueWhys — independent growth, quality and compliance audit (7 Dec 2026)

Written by the audit session (session_01BQj2DcccWT9GTBD83mkQUJ, branch `claude/gallant-clarke-edt1qt`). Research and checking only:
**no video, file, setting or schedule was changed.** The production session implements (Part 11).
Data: our YouTube Data + Analytics API (read-only, pulled 7 Dec ~07:00 UTC, all 79 uploads), the same API + yt-dlp lists for the
three model channels, YouTube's official Help pages (read 7 Dec), the repository, the cloud environment and the scheduled tasks.
Full per-video numbers: `docs/audit/2026-12-07_data.md`. Schedule changes in machine form: `docs/audit/2026-12-07_schedule.json`.
Every point is marked **[CONFIRMED]** (measured) or **[HYPOTHESIS]** (my judgement, to be tested).

---

## 0. The short version (for the owner)

1. **Every Short stops at about 1,000–1,300 views.** That has been true for a month, in every style (2D, 3D, realistic) and for every
   topic type we tried. Best ever: 2,752 (the 10-second magnet, 6 Dec), 2,163 and 2,116 (the two GTA 6 trend Shorts).
2. **The reason is the first 2 seconds and the "so what?" feeling.** About half of the people YouTube shows a Short to swipe away
   at once. YouTube's own comparison says our openings keep viewers *worse than similar Shorts* (0.40, where 0.50 is normal).
   In a whole month, 52 videos got **3 shares** in total.
3. **The many fixes since 15 Nov (new cast, real sound, emotional voice, title patterns, SEO) did not move these numbers.** The
   fix that worked was spacing the uploads (no more dead Shorts). So small tweaks are not enough: the *kind* of video must change.
4. **Long videos are 1.1 % of all views** (12–193 views each). Publish the ones already made; make no new long video until a
   Short theme breaks out.
5. **The plan:** keep the finished videos, but put a NEW kind of Short in a new Thursday slot. A true story with stakes, a twist
   and a laugh, about 45–60 s, with acting characters (not standing figures). Also test a short "wow" physics clip without a
   narrator. 3 Shorts a week: Tue, Thu, Sat at 13:00 UTC (18:00 Pakistan). Long video every 2nd Friday as now.
   **Cut Shorts always go public after their long video** (your rule, 7 Dec; the current calendar already does this).
6. **Compliance:** our videos follow YouTube's rules. One real risk: YouTube's "generic or repetitive content" rule. Our Shorts
   look alike (same face, same layout, the title spoken as a question), and the calendar has **13 Style F videos in a row**
   (15 Dec – 16 Jan). The new calendar breaks this up.
7. **Two automations have been off since 30 Nov** (the twice-weekly check and the daily growth review). So nobody is doing the
   48-hour checks. Turn one lean check back on.
8. Honest expectation: nobody can promise a viral video. What I can promise is a clear test. By 9 Jan we will know if the new
   kind of Short beats the old one, and we then move most production to the winner.

---

## 1. Verdict

The channel is not failing because of SEO, upload times, the style or the tools. YouTube gives every new Short a fair test of
roughly 1,000 viewers. Our Shorts do slightly *worse* than similar Shorts in that test, so YouTube does not show them to the next,
bigger group. The cause is shared by all our Shorts. They are mild "did you know?" trivia with low stakes, told in one recognisable
house look by a TTS narrator, with no character emotion and nothing that makes a viewer think "I have to send this to someone".
The fix is a change of *content type*. More polish on the same type will not do it. We test it on a small scale first.

---

## 2. Channel audit (our data, 1 Nov – 7 Dec 2026)

### 2.1 Where we are [CONFIRMED]
| Metric | Value |
|---|---|
| Subscribers | 25 (28 gained in the period, 0.87 per 1,000 views) |
| Public videos | 52 (47 Shorts, 5 long) + 27 private/scheduled up to 20 Feb 2027 |
| Views (public videos) | 32,133. Shorts 31,781 (98.9 %), long videos 352 (1.1 %) |
| Traffic | Shorts feed 91.2 %, YouTube search 6.0 %, other pages 1.1 %, subscribers 0.9 %, channel page 0.7 %, suggested 0.1 %, browse ≈ 0 |
| Likes | 383 = 1.19 % of views (Rick's Clips 2.12 %, Zack D. Films 3.54 %, medians of their latest 50) |
| Comments | 17 in total. Viewer comments include "AI slop" (25 Nov) and "already know this lol … these ai sounds are ass" (26 Nov), both on the Controller Short |
| Shares | **3 in the whole period** (2 copy-link, 1 WhatsApp) |
| Days with no new Short | 54 and 24 views (29 and 30 Nov). There is no long tail: each Short lives about 24–48 h |

### 2.2 The ceiling [CONFIRMED]
- 19 of 47 public Shorts passed 1,000 views; **none passed 2,800**. Since the spacing fix (16 Nov) no Short is "dead"
  (all ≥ 131 views), but the top did not rise.
- The 10-second magnet Short (2,752 views in ~1 day) is the best start. But since 31 Mar 2025 YouTube counts every replay as a
  view, so a 10 s loop inflates views. Judge it by **engaged views / stayed %** when its analytics arrive (8–9 Dec).

### 2.3 Why [CONFIRMED numbers, cause HYPOTHESIS]
| Signal (Shorts with ≥ 100 views) | Ours (median) | What it means |
|---|---|---|
| Stayed % (engaged views ÷ views) | **50.5 %** (only 2 of 32 ≥ 60 %) | half the feed swipes away in the first seconds. Community benchmark for Shorts that expand: ~70 %+ (unofficial, not a YouTube number) |
| Relative retention at 10 % (YouTube vs similar Shorts, 0.5 = typical) | **0.40** (only 6 of 37 ≥ 0.5) | our openings are *below* average. This is YouTube's own comparison, the strongest evidence we have |
| Average % viewed | 65 % (only 1 of 32 ≥ 100 %) | few loops |
| Like rate | 1.19 % | viewers who stay like it about half as often as Rick's Clips viewers |
| Shares | ~0 | nothing makes people send it on |

What did **not** make a difference (so it is not the main cause) [CONFIRMED, small samples]:
- **Style:** Shorts with full data since 16 Nov: Style F median 1,153 views / 51 % stayed (n = 8) vs Style R 1,248 / 53 % (n = 4).
  The same ceiling, and R costs Kaggle GPU time with queues of up to 20 h. (The only Style T Shorts in that period were 4 pirate
  cut Shorts posted on 4 days in a row, so they can't be compared.)
- **Opening line type:** Shorts (≥ 100 views) that open with a question ("Why does…?", n = 10) vs a statement (n = 21): 53.6 % vs
  48.3 % stayed, rel. retention 0.39 vs 0.42, median views 1,134 vs 783. Mixed, and tangled with other causes (both GTA trend
  Shorts open with a question; many weak flood-week Shorts open with a statement). No clear effect.
- **Length:** no link between length and views (correlation 0.00 for the 45 Shorts with full data).
- **Upload hour:** too few uploads per hour, and each hour has different topics, so no conclusion.

What all our Shorts share. These are the real suspects [HYPOTHESIS, to be tested in Part 8]:
1. **Topic type:** low-stakes trivia ("why pen caps have a hole") that many viewers half-know ("already know this lol", a real viewer comment).
2. **Genre signal in frame 1:** a figure standing in the centre, the title as on-screen text, an explainer feel. After
   thousands of AI explainer Shorts, viewers swipe this pattern on sight. A vendor (revid.ai) now sells a generator for "true story
   cartoon Shorts", so this look is being mass-produced right now.
3. **TTS voice in the first second** (viewers who dislike "AI content" decide at once).
4. **No emotion or story:** no person in trouble, no cheat, no danger, no laugh. So there is nothing worth sharing.

### 2.4 Three weeks of fixes vs the 15 Nov audit targets [CONFIRMED]
| Target set on 15 Nov | Then | Now (7 Dec) | Result |
|---|---|---|---|
| Stayed ≥ 65 % | 50 % | 50.5 % | not reached |
| Rel. retention at 10 % ≥ 0.6 | 0.11–0.58 | median 0.40 | not reached |
| Average viewed ≥ 75 % | 66 % | 65 % | not reached |
| No Short < 100 views after 48 h | 9 of 23 | 0 since 16 Nov | **reached** (spacing fix) |
| Long video ≥ 35 % viewed + ≥ 50 views from search/suggested | — | L5 44 %, but 11 views from search+suggested | half |
In between came cast v2/v2.2, the Style R tests, the real sound rule, emotional per-line voice, Studio title patterns and full SEO.
They are good for quality, **but none of them moved the opening numbers.** The lesson: change the content type, not the polish.

### 2.5 Long videos [CONFIRMED]
- 5 public long videos: 56, 33, 58, 12 and 193 views (the 193 is L5, only 3 days old). Average viewed 11–44 % (L5 best: 44 %,
  2:49 average watch).
- Where their views come from: mostly **subscribers** (e.g. B-001: 41 of 56). 0 from browse, a handful from suggested and search.
- With 25 subscribers, a long video has no audience to start with. Each one costs many times the work of a Short (my estimate:
  about 10×, in Gemini quota, Kaggle time and sessions). The 5 finished long videos should still go out: they cost nothing more, and they build watch hours and a library.

### 2.6 Audience [CONFIRMED]
- Countries: US 4,400 · UK 3,026 · Canada 1,691 · Philippines 1,287 · Netherlands 1,144 · Australia 923 · India 787 · South Africa 609.
- About 72 % male. Age 25–34: 32 %, 35–44: 25 %, 13–17: 16 %, 18–24: 14 %, 45–54: 11 %.
- Devices: mobile 72 %, tablet 15 %, TV 8 %, desktop 5 %.
- **Target viewer:** a man aged 18–44 in the US/UK/Canada/Australia who likes gaming, machines, history with action, clever
  tricks, survival and "no way that's real" stories.

### 2.7 Search and SEO [CONFIRMED]
- Search = 6 % of views (1,669). The two GTA 6 Shorts got 605 of them; other Shorts get about 20 search views each (1–84).
- The most successful channel in our exact format (Rick's Clips) uses **0 tags, a one-line description and no hashtags**. Zack D.
  Films uses 0 tags and an empty description. Metadata is not what drives Shorts feed growth. Keep the SEO step cheap (the tool
  does it in minutes); spend the effort on the first 2 seconds.

---

## 3. Production audit

### 3.1 What is strong (keep it)
- Research discipline: 2+ sources per claim, sources.md, ethics and religion checks, honest titles.
- Real SFX and ambience (since 27 Nov), per-line voice direction + `voice_human_check.py`, SRT upload, custom thumbnails, AI register.
- The 3D toon sets (Kaggle plates take 2–5 min when the queue is free) look clean. The shot pace is good (A-036: a new shot every ~2.3 s).
- Spacing of uploads (the single fix that clearly worked).

### 3.2 What holds the videos back
1. **One template look [CONFIRMED from frames and thumbnails].** Most hook frames and 4 of the last 6 long thumbnails show the same
   face (big round head, round eyes, small "o" mouth, three hair strands). The layout is the same too: big two-line text at the top,
   the character standing in the centre, the object beside it. "Unique look per episode" changes the colours, but in the feed
   the videos read as one template. That hurts the swipe rate, and it is what YouTube's "looks like it's made with a template"
   wording describes.
2. **Characters do not act.** They stand frontally. A tiny gesture carries the action (in the A-036 hook the knuckle crack is barely
   visible). Most shots use one "mild surprise" face. The deadpan cast v2 (audit D3) is fine for dry comedy, but the hook and
   the twist need big readable reactions.
3. **Style R humans look like stiff CG mannequins** (onion, wavy wall): plain backdrop, no environment, unnatural hands. This
   reads as "cheap 3D / AI" in the feed. Objects-only Style R (magnet in the pipe) looks good, and it is our best start.
4. **Writing:** informative and tight, but rarely funny and rarely about a person with something to lose. 6 of the 11 finished
   Shorts in the next 30 days open by *speaking the title as a question*. That is the most common opening in the faceless-Shorts
   genre.
5. **Music:** 27 tracks, mostly Kevin MacLeod (legal, credited). These are some of the most-heard tracks on YouTube, and they
   make a video feel generic [HYPOTHESIS].
6. **Voice:** Gemini TTS with per-line moods passes our checks. Some takes show big noise-floor and pitch jumps at scene joins
   (A-036: +75 dB floor, +10 semitones at 2.7 s). Listen to the joins.

### 3.3 Process problems [CONFIRMED]
- **Automations off:** "TrueWhys check (Sun + Wed)" and "TrueWhys daily growth review" were both disabled on 30 Nov. The last
  growth report entry is from 14 Nov. `topic_results.md` was last rebuilt from 14 Nov data. The 48-h checks listed in STATUS
  (A-036, A-037 on 8 Dec …) will not happen by themselves.
- **STATUS.md NEXT is stale and contradicts itself:** "5 posts/week", "long Sun 17:00", "L5 Mon 7 Dec", "BUFFER END Sat 2 Jan" and
  "NEW WEEK SHAPE" all sit next to the real NEW PLAN. A new session can act on the wrong line. The `publishAt` in many
  `upload_meta.json` files is also old (YouTube and `uploaded.json` hold the truth).
- **Rules conflict:** Shorts length is "22–35 s" (CLAUDE.md growth line), "25–40 s" (why_not_viral) and "35–55 s" (skill §3).
  The YouTube-quota bullet still says "AI field = No on all videos", although the 18 Nov rule replaced it. CLAUDE.md is 27.5 KB.
  Every session pays to read it, and the owner's Claude usage is shared with other projects on the same account (they show
  up in the scheduled tasks list).
- **The calendar breaks the owner's own variety rule:** 13 Style F uploads in a row (A-026 15 Dec → L8-C1 16 Jan). The rule says
  "never the same style 3 uploads in a row". There are also 3 "Why" titles in a row on 18–22 Dec.

---

## 4. Competitor research (official API + yt-dlp, 7 Dec) [CONFIRMED]

| | Rick's Clips | Zack D. Films | Ink Explainer |
|---|---|---|---|
| Subscribers | 232 K | 30 M | 187 K |
| Output | 34 Shorts since 7 Oct (about 6 a week in Oct, about 3 a week on 1–22 Nov, then a 2-week gap) | 5.6 Shorts/day (team) | 1 long video every ~9 days |
| Length | **57–67 s** for every hit (≥ 5 M views) since 19 Oct | median 35 s (22–79) | median 10.6 min |
| Views | latest 80 median 1.0 M. Story hits 5–36 M. Newest 4 slower (0.15–1.8 M) | latest 80 median 5.2 M | one 19 M outlier, median 0.32 M |
| Metadata | 0 tags, description = title, cat 24 | 0 tags, empty description, cat 19 | 3 tags, long description with a sponsor |

**Pattern 1: stakes beat trivia, even for the leader.** Rick's top titles are about scams, loopholes, crime, war tricks and
engineering paradoxes: "How Mine Salting Worked" 7.7 M, "Why Cashiers Keep Winning the Lottery" 12.7 M, "The Burglar Who Only
Moved Furniture" 11.3 M, "How One Cart Stopped an Entire Army" 11 M, "Why Perfect Railroads Don't Work" 33 M. **Their plain
explainers flop:** "How Painkillers Actually Work" 0.34 M, "The Science Behind Slot Machines" 0.17 M. Our catalogue is almost
all plain explainers.
**Pattern 2: Zack's winners are danger, rescue, animals, body and "how a clever design works"**: "Trapped In A Car With No Brakes"
10 M, "The Dog That Learned To Walk Upright" 11 M, "Why Revolving Doors Have Side Doors" 11 M, "How Chainsaw Protective Pants Work"
8.9 M.
**Pattern 3: a story Short is a mini-film.** Setup → stakes → escalation → twist in ~60 s, and the title promises a story about a
person or object ("The [person/object] That/Who …", "How [scheme] Worked").
**Pattern 4: quality over quantity works for animation.** Rick's Clips reached 232 K with about 3–6 Shorts a week (Zack posts 5–6 a day).
**Pattern 5: subscriber conversion is normal for Shorts.** Ours 0.87 per 1,000 views (this period); Rick's Clips 0.48 and Zack
D. Films 0.35 (lifetime subscribers ÷ lifetime views, 7 Dec).
**Our gap is reach, not conversion.**
**Warning [HYPOTHESIS]:** Rick's newest Shorts are slower. Combined with the public generator, the cartoon-on-3D-set
look may be saturating, so we must not look like a copy of it.

---

## 5. YouTube compliance (official pages read 7 Dec 2026)

### 5.1 AI / altered or synthetic content
- The Help page is now called **"Disclosing use of GenAI content"** (answer 14328491). It covers content "altered or created using
  any AI audio, video, image creation or editing tools". You must disclose if it makes a real person appear to say/do something
  they didn't, alters footage of a real event or place, generates a realistic scene that didn't occur, or creates AI music that
  is the main focus. No disclosure: clearly unrealistic/animated content (its example: an AI missile "in a fully animated
  video"), production help (script, thumbnail, title), captions, minor edits. "Disclosing AI content alone won't limit a
  video's audience or impact its eligibility to earn money." Photorealistic content gets a **label on the player**; animated or
  AI-audio content gets a label in the expanded description. YouTube may add labels itself (its detection, C2PA). Creators who
  fail to disclose risk labels, removal or YPP suspension.
- **Per-video decisions:** the register (`docs/ai_disclosure.md`) matches the rule. **Keep it as it is:** all Style F/T videos
  = **No** (animation; a generic TTS narrator is not on the must-disclose list). Style R with clearly CG people on plain
  backdrops = **No**. A-033 ashtray, A-035 paper, A-037 magnet = **Yes** (photoreal CG, "unsure → Yes"). Note: these three
  were made in Blender, not with generative AI, so the GenAI page arguably does not even require it. Keeping "Yes" is
  the safe side and costs no reach, but it puts a visible label on the player.
- **Gap [CONFIRMED]:** the API does not return `containsSyntheticMedia` for any of our 79 videos, including the three uploaded
  with `true`. So the API cannot prove the setting stuck. **Owner: check A-035 (goes public 8 Dec 13:00 UTC), A-033 and A-037
  in Studio → Details → "Altered content" = Yes.**
- New videos: keep the test. Design tip: if a shot does not need to look like real footage, keep it clearly stylised. Then "No"
  is the honest answer and there is no player label.

### 5.2 Generic or repetitive content ("inauthentic content")
The monetization policy page (answer 1311392) now has a section **"Generic or Repetitive Content"**: "content that looks like it's
made with a template, or that may feel repetitive to viewers after watching several videos in a row from the same channel".
Not allowed: "similar or repetitive content with low educational value, commentary, narratives, or minimal variation across
videos", "videos where characters are put in the same situation over and over again with the same outcome", "AI-generated content
made with generic or unoriginal templates giving the impression of mass production". Allowed: "using AI to visualize a unique
character and narrative you invented". **Our risk is moderate:** every script is researched and original, but the *surface* is
uniform (same face, same layout, same question opening, 13 × Style F in a row). Part 7 adds a "channel grid" test.

### 5.3 Reused content, copyright, music
- No reused content (all original). Kevin MacLeod tracks are CC BY 4.0 with credit (the uploader enforces it). Freesound CC0.
- Never draw or show copyrighted characters, film clips or game footage, even in trend Shorts. Talk about the topic in our own pictures.
- "AI personas on sensitive topics" (new section): never present the narrator or Wy as a doctor or expert giving health/money advice.

### 5.4 How views are counted
Views count "the moment a video starts to play", including Shorts replays. Since Nov 2026, public counts also estimate co-viewing on
TVs. YPP uses "engaged views". So compare Shorts by engaged views / stayed %, not raw views.

### 5.5 Monetization path (YouTube YPP overview)
Ads: 1,000 subscribers + 4,000 long-form watch hours in 12 months **or** 10 M Shorts views in 90 days. Fan-funding tier: 500
subscribers + 3 uploads in 90 days + 3,000 watch hours or 3 M Shorts views. We are at 25 subscribers and ~32 K views in a month, so
this is a long road. Reach per Short is the only thing that changes it.

---

## 6. Strategy

### 6.1 The big change: from "trivia explainer" to "true story with stakes and a laugh"
Every new Short must pass the **4-S test** before scripting:
1. **Stakes:** money, danger, a cheat or loophole, a crime or escape, an absurd human decision, survival, an extreme number, a gross-out
   (no gore), or a live trend.
2. **Surprise:** the answer surprises someone who thinks they know the topic.
3. **Story:** a person, animal or object with a goal and a problem (not "here is how X works").
4. **Share line:** write the sentence a viewer would type when sending it to a friend ("bro, they fooled an army with balloons").
   No share line → no video.
Tone: a witty, dry narrator who talks to one friend. Visual gags and reaction shots every ~8–10 s. A comic "button" in the last
second that loops into frame 1. Never jokes about groups or religion.

### 6.2 Three lanes (portfolio for the next 8 weeks)
| Lane | Share of new Shorts | What | Length | Style | Why |
|---|---|---|---|---|---|
| A. Story Shorts | ~60 % | true story with stakes + twist + humour | 45–60 s | T (3D toon sets + acting cast) | the format of every 5–36 M Rick's hit; tests suspects 1, 2, 4 |
| B. Wow Shorts | ~25 % | one real physical phenomenon, objects only, realistic | 10–20 s, loops | R objects-only (Kaggle) | our best start (magnet); tests suspect 2 + 3 (no narrator for the first 1–2 s) |
| C. Trend Shorts | ~15 % | a live trend (gaming, film, tech, news) + a curiosity angle | 30–45 s | F (CPU, fast) | the only Shorts that broke 2,000 and earned search traffic (GTA 6) |

### 6.3 Posting frequency and times (decision)
- **Shorts: 3 per week, Tue + Thu + Sat at 13:00 UTC (18:00 Pakistan, 8:00 New York, 13:00 London).** Thursday is a NEW slot for
  new-formula Shorts. Tue and Sat use the finished backlog.
- **Long video: every 2nd Friday 14:00 UTC (keep).** Its cut Short goes on the next day (Sat 13:00 UTC). A 2nd cut Short goes on a
  later Tue/Thu/Sat. **A cut Short never goes public before its long video** (owner, 7 Dec).
- Why 3 and not 2: 50 % more tests per month (we must find the winning formula fast). Why not more: quality first, the owner's usage
  is shared with other projects, and flooding hurt us in week 1. Rick's Clips grew on about 3–6 per week.
- Why keep 13:00 UTC: our biggest audiences are US/UK/Canada. 13:00–14:00 UTC uploads did not do worse (weak signal, confounded).
  Changing the time now would add noise. Re-check after 30 days.
- Still true: max 1 post per day, ≥ 2 days per week with no post, standalone Shorts ≥ 6 h from any other video.
- The 30-day buffer rule does not apply to the Thursday test slot (owner's 7 Dec authorisation to change frequency). The Tue/Sat
  backlog stays as the buffer.

### 6.4 Long videos
- Publish L6 (18 Dec), L7 (1 Jan), L8 (15 Jan), L9 (29 Jan), L10 (12 Feb) as scheduled, each with its cut Short the next day.
- **No new long video until a Short theme breaks out** (one Short ≥ 10,000 views, or 3 Shorts in one theme ≥ 5,000). Then make the
  long video *on that theme* (for example "The Greatest Fakes in Military History" if the Ghost Army Short wins). Decide L11
  (26 Feb) on 20 Jan.

### 6.5 Titles, descriptions, tags, thumbnails
- Titles (Shorts): ≤ 60 characters, a story promise ("The Fake Army That…", "How [scheme] Worked", "The [object] That…"),
  ≤ 2 "Why" titles in a row, one emoji at most. Keep the owner's SEO step (`tools/seo_research.py`), but treat it as hygiene.
- Description: line 1 = the hook as a statement + main keyword. Line 2 = the twist teaser. Then sources and credits, 6–10 hashtags
  incl. #shorts (owner rule).
- Shorts thumbnails (channel page/search only): a frame from the cold open + 2–4 words that are not the title.
- Long thumbnails: no more same-face template. Each one needs a new composition, a different character, and an extreme emotion.

### 6.6 Stop doing
- Opening by reading the title as a question (as the default). Opening on a standing character + text block.
- Style R *humans* on plain backdrops (keep R for objects and environments).
- New rules after every result. Change one big thing at a time and measure it (Part 10).

---

## 7. Quality standard v3 (gates for every NEW video; add to qa.md)

- **G1 Topic:** 4-S test passed and written in topic.md (stakes, surprise, story, share line). Religion check: clear. Freshness: search
  the topic. If a top Short exists on the same angle, our angle must be clearly different and stronger (never copy).
- **G2 Script:** line 1 ≤ 9 spoken words with tension (a statement, a challenge or a shocking fact; no "Did you know"). Line 2 raises
  the stakes. A new story beat every 4–6 s. A humour beat every ~8–10 s. The twist in the last quarter. The last line is a button that
  loops. Story decides length (Story 45–60 s, Wow 10–20 s, Trend 30–45 s).
- **G3 Animatic:** frame 0 already moves, and shows the key object + a big readable emotion (or the phenomenon itself), filling ≥ 40 %
  of the frame. On-screen text ≤ 3 words in the hook. No shot static > 2.5 s. ≥ 3 shot sizes. No two framings the same in a row.
  ≥ 2 big reactions (shock, panic, triumph) per Story Short. Characters act with full-body poses, anticipation and follow-through.
- **G4 Sound:** voice_human_check PASS + a listen check of the first 3 s and every take join. Real SFX + ambience. Music sparing (not
  always). Prefer tracks that are not the most overused library tracks. In Wow Shorts the first 1–2 s may have no voice at all.
- **G5 Variety (channel grid test):** put frame 1 of the new Short next to frame 1 of the last 9 Shorts in one image. If it could be
  mistaken for any of them, redo the hook frame. Variety rules as in CLAUDE.md (style, lead, title shape).
- **G6 Compliance:** AI disclosure test, sources, credits, no copyrighted characters/footage, no real person's likeness.
- **G7 Measure:** 48-h and 7-day check (stayed %, rel. retention 10 %, avg % viewed, likes/view, shares) into topic_results.md,
  with one lesson in one line.

---

## 8. 30-day calendar (Tue 8 Dec 2026 – Sat 9 Jan 2027), all times UTC

Moves of already-scheduled videos are allowed by the owner (7 Dec). They fix the seasonal timing, the 13-in-a-row Style F run and
the 3-"Why" run, and they open the Thursday test slot. Every cut Short stays after its long video.

| Date | Time | Video | Style | Status / change | Hook (first line) | Target viewer |
|---|---|---|---|---|---|---|
| Tue 8 Dec | 13:00 | A-035 Fold Paper 42 Times and It Would Reach the Moon 🌕 (WXXfBNNTtJ0) | R | keep | "Fold this paper forty-two times… and it would reach the Moon." | science-curious 13–34 |
| Thu 10 Dec | 13:00 | A-030 Why One Bad Bulb Can Turn Off All Your Christmas Lights (jPrVioaxbNY) | F | **move from Tue 22 Dec** (decorating season is now) | "Why can one bulb turn off the whole string of lights?" | US/UK households, 25–44 |
| Sat 12 Dec | 13:00 | A-036 He Cracked His Knuckles 36,500 Times to Test a Myth 🖐️ (ka5Lt5BxeYE) | T | keep | "Crack your knuckles… and you'll get arthritis?" | everyone (myth), 18–44 |
| Tue 15 Dec | 13:00 | A-026 Why Your Tongue Gets Stuck to a Frozen Pole ❄️ (-8MLpCFqDuw) | F | keep | "Why does your tongue stick to a frozen pole?" | teens + parents, US/CA |
| **Thu 17 Dec** | 13:00 | **NEW-1 Ghost Army** (brief below) | T | **produce** | "Four soldiers just lifted a forty-ton tank." | men 18–44, history/military/gaming |
| Fri 18 Dec | 14:00 | L6 Why You Forget Why You Walked Into a Room (7 Brain Glitches) (acW1qBL5TzI) | F | keep | (cold open "WHY AM I HERE?") | adults 25–44 |
| Sat 19 Dec | 13:00 | L6-C1 Why You Feel Your Phone Buzz When It Didn't (zvHTp6BC06E) | F | keep (after L6 ✓) | "Your phone just buzzed in your pocket… but nobody called." | phone users 18–34 |
| **Tue 22 Dec** | 13:00 | **NEW-2 The Fake Town** (brief below) | T | **produce** | "This town was invented to catch thieves. Then people moved in." | curious adults US/UK, map lovers |
| Thu 24 Dec | 13:00 | A-027 Why Reindeer Eyes Turn Blue in Winter 🦌 (_6wnNSSo4fU) | F | **move from Sat 26 Dec** (before Christmas) | "Why do reindeer eyes turn blue in winter?" | families, animal fans |
| Sat 26 Dec | 13:00 | A-022 What's the Tiny Hole at the Bottom of a Padlock For? 🔒 (VAUl6EfZebw) | R | **move from Sat 23 Jan** (breaks the F run) | "What's this tiny hole in a padlock for?" | DIY/everyday-object fans, men 25–54 |
| Tue 29 Dec | 13:00 | A-031 The Real Reason for the New Year's Eve Ball Drop 🎆 (MC19B4dK33U) | F | keep | "Why do we drop a giant ball at New Year?" | US 18–44 |
| **Thu 31 Dec** | 13:00 | **NEW-3 The Candle** (Wow lane, brief below) | R | **produce** (Kaggle by 26 Dec) | (no voice for 1.5 s: the flame jumps down the smoke) | worldwide, satisfying/science |
| Fri 1 Jan | 14:00 | L7 Cats vs Dogs: Who's Smarter, and Who Loves You More? (NnTHvcf23Vc) | F | keep | (cold open "IGNORING YOU?") | pet owners, all ages |
| Sat 2 Jan | 13:00 | L7-C1 Why Dogs Make Puppy Eyes at You (KnGjNdHW0l4) | F | keep (after L7 ✓) | "Your dog grew a special face muscle… just to work on you." | dog owners |
| **Tue 5 Jan** | 13:00 | **NEW-4 Pigeon Missile** (brief below) | T | **produce** | "In 1943, America's newest missile had three pilots. All pigeons." | men 18–44, history/science |
| Thu 7 Jan | 13:00 | L5-C2 Why You Can't Break Spaghetti in Two 🍝 (Ydk7QtOzx7M) | F | **move from Tue 5 Jan** (after L5 ✓) | "Try snapping spaghetti into two pieces. You can't." | everyone, food/science |
| Sat 9 Jan | 13:00 | A-032 How a Failed 1957 Wallpaper Became Bubble Wrap 🫧 (3Kl_Unm5Uoc) | F | keep | "How did a failed wallpaper become bubble wrap?" | everyday-object fans |

Checks: style never 3 in a row ✓. ≤ 2 "Why" titles in a row ✓. 3–4 posts per week, ≥ 2 empty days ✓. Cut Shorts after their long ✓.
The rest of the calendar (12 Jan – 20 Feb, suggested moves to keep the variety rule) is in `docs/audit/2026-12-07_schedule.json`.
The production session re-checks lead characters and palettes, which this audit cannot see.

**Optional trend swap (verify on the day):** *Avengers: Doomsday* and *Dune: Part Three* are listed for Fri 18 Dec (aggregator
release calendars). If the topic explodes, a Trend Short with an original angle and no film characters, footage or logos (for
example "why trailers show scenes that aren't in the movie", facts verified) can go on **Sun 20 Dec 13:00 UTC**. That still leaves
2 empty days that week.

### NEW-1 (Thu 17 Dec) — Story lane, Style T
- **Title:** The Fake Army That Lifted Tanks With Their Hands 🎈 (48 chars). Category 24 (history story).
- **Frame 0:** a French country road. Two farmers on bicycles brake hard, jaws dropping, while four GIs lift a 40-ton Sherman tank
  over their heads like a sofa. On-screen: "40 TONS?" Real bicycle-brake squeal at 0.0 s.
- **Beats:** stakes ("If the enemy found out, the whole trick was dead") → the reveal: the tanks are inflatable rubber → the "Ghost
  Army" (1944–45): artists who faked whole divisions with balloons, giant speakers playing recorded tank noise, and fake radio
  chatter → escalation gag (a soldier patches a punctured tank with chewing gum… *only if sourced*, otherwise a visual gag that is
  clearly a joke) → twist: their deceptions are credited with saving thousands of lives, and their work stayed secret for about 50
  years → **button:** the farmers ask how; the soldier shrugs: "Americans are very strong." Back to frame 0.
- **Humour:** deadpan narrator vs absurd picture. A tank deflating with a sad squeak. Farmers' reaction cutaways (rule of three).
- **Description (draft):** "Four soldiers lifted a 40-ton tank, and two farmers saw it happen. The trick behind WWII's Ghost Army,
  the unit that fought with balloons, speakers and fake radio. Sources below." + sources + #shorts #history #ww2 #ghostarmy …
- **Facts to verify (2+ sources):** Ghost Army = 23rd Headquarters Special Troops; inflatable tanks, sound and radio deception;
  the bicycle-witness anecdote and the quote's wording; **the tank's real weight** (the anecdote is usually told with a "40-ton"
  Sherman, but an M4 Sherman weighed roughly 30–35 tons: say only what 2 sources support, e.g. "a 30-ton tank", in the hook, on
  screen and in the description); Congressional Gold Medal (law 2022, presented 2024); secrecy until the 1990s. Start with: the Ghost Army Legacy Project, the PBS documentary *The Ghost Army* (2013), Smithsonian, the US Congress record.
- **Ethics:** no violence, no enemy symbols. Religion check: clear.

### NEW-2 (Tue 22 Dec) — Story lane, Style T
- **Title:** The Fake Town That Accidentally Became Real 🗺️ (45 chars). Category 24.
- **Frame 0:** a 1930s map-maker's pen stamps a tiny dot "AGLOE" on a road map. The camera dives into the dot and lands on a real
  general store being built in the middle of nowhere. On-screen: "FAKE TOWN?"
- **Beats:** the mapmakers invent a town as a trap for copycats (name = their initials) → years later the rival's map shows "Agloe"
  → "Gotcha!" → twist: the rival says Agloe is real, and there is a store called the Agloe General Store, built by people who saw
  the name on the map → **button:** the trap caught… itself. Loop to the pen.
- **Humour:** smug mapmaker, a lawyer's dramatic gasp, the store owner waving from the dot.
- **Facts to verify:** General Drafting Co. (Esso maps), Otto G. Lindberg + Ernest Alpers, Rand McNally, the store, 1930s–1950s
  dates. Start with: the Library of Congress Geography and Map Division blog, NPR (2014).
- Religion check: clear.

### NEW-3 (Thu 31 Dec) — Wow lane, Style R objects only (Kaggle; submit by Sat 26 Dec because of queues)
- **Title:** This Candle Relights Itself Through Its Own Smoke 🕯️ (50 chars). Category 28.
- **Frame 0:** a candle just blown out, a white smoke ribbon rising. A match touches the smoke ~5 cm above the wick, and the flame
  **runs down the smoke** to relight the wick. Real match-strike and soft whoosh. **No voice for the first ~1.5 s** (the test of
  suspect 3).
- **Beats (12–18 s):** the jump in slow motion → one line: "That 'smoke' is wax gas. The candle never burns the wick, it burns the
  wax vapour." → repeat from another angle → loop.
- **Disclosure:** apply the test. Photoreal CG of a real experiment → by our rule "unsure → Yes". Alternatively, a deliberately
  stylised look → No.
- **Facts to verify:** Faraday, *The Chemical History of a Candle* (Royal Institution lectures); a modern chemistry source.
- Religion check: clear (a household object, no ritual context).

### NEW-4 (Tue 5 Jan) — Story lane, Style T
- **Title:** The Missile Steered by Pigeons (It Actually Worked) 🐦 (53 chars). Category 24.
- **Frame 0:** inside a missile nose cone, three pigeons in tiny harnesses peck furiously at a screen showing a ship. The missile
  banks hard. On-screen: "PIGEON PILOTS?"
- **Beats:** WWII, a psychologist (B. F. Skinner) trains pigeons to peck at the target's image, and the pecks steer the missile →
  the generals' faces → it works in tests → twist: cancelled because nobody took it seriously. The Navy revived it after the war,
  then dropped it again when electronics took over → **button:** the pigeons, unimpressed, peck the "cancel" stamp. Loop.
- **Humour:** pigeons as tiny serious pilots (salutes, headsets). The generals' deadpan.
- **Facts to verify:** Project Pigeon (1940s), funding, Pelican glide bomb, Project ORCON (Navy, late 1940s–1953), the nose cone at
  the Smithsonian National Museum of American History, Skinner's own account ("Pigeons in a Pelican", 1960).
- **Ethics:** no explosions on people or animals. No harm to pigeons shown. Religion check: clear.

### Backup ideas (pass the 4-S test, for 12 Jan onwards; verify facts first)
The Bounty That Bred More Rats (Hanoi 1902) · Why the Navy Painted Warships Like Zebras (dazzle camouflage) · The Stork That
Flew From Africa With a Spear in Its Neck (1822 "Pfeilstorch") · Why Light Bulbs Were Designed to Die (1924 Phoebus cartel) ·
The Man Who Hiccuped for 68 Years · Two Phone Books Not Even Two Tanks Could Pull Apart (Wow lane) · This Slinky Hangs in the Air
After You Drop It (Wow lane, after L8 on 15 Jan, which tells the Slinky's invention) · London Smelled So Bad Parliament Ran Away
(the Great Stink 1858) · The Olympics Used to Give Medals for Paintings · The Day the Air Force Accidentally Bombed a Backyard
(Mars Bluff 1958, nobody died).

---

## 9. Environment and tools: how to make it more professional

Checked 7 Dec: network unrestricted. Blender 5.0.1 (bpy, CPU), ffmpeg 6.1, Kokoro + faster-whisper, Node 22, Chromium + Playwright,
Kaggle CLI, Gemini TTS (two accounts, ~18 requests/day), Freesound / Pixabay / Sketchfab keys. No local GPU.
Connectors: Descript, HyperFrames (HeyGen), Metricool, Claude Docs, Artifacts.

| Resource | Use now | Better use |
|---|---|---|
| Kaggle GPU (2×T4, ~30 h/week) | static plates (2–5 min), a few Style R shots | **animated** Style T shots (real camera moves, character turns) for the hook and twist shots. Wow-lane renders. A test of an open-source expressive TTS (see below). Submit ≥ 2 days early (queues reached 20 h) |
| Gemini TTS | per-line moods | add a fixed narrator persona ("witty, dry storyteller talking to one friend; smiles on punchlines; a tiny laugh allowed") and write jokes into the script. Pauses of 0.3–0.5 s before punchlines |
| Open-source TTS on Kaggle (spike, optional) | — | blind A/B vs Gemini of 2–3 permissively licensed expressive models (e.g. Chatterbox MIT, Orpheus Apache-2.0, check licences on the day; built-in voices only, never a clone of a real person). Keep the one listeners can't tell from a human |
| Node + Chromium (HyperFrames local skill / HTML + GSAP) | not used | smoother eased 2D motion, kinetic labels and maps rendered on CPU. Worth a 1-day spike for Story-lane graphics |
| Blender 5 Grease Pencil / bone rigs | not used | a proper rig for the lead characters (squash and stretch, real turns), so they act instead of sliding |
| Pixabay / Freesound | SFX, plates | CC0 music beds from Freesound to replace overused tracks. Owner option: download ~20 tracks once from the YouTube Audio Library |
| Descript connector | not used | transcription/"Studio Sound" only if the owner's free plan allows it without a watermark. Otherwise skip (owner rule: free tools only) |
| Generative images/video (Gemini, Veo) | not used | **keep it that way** for the main visuals: the audience already says "AI slop", and photoreal AI forces disclosure |
| Claude Code scheduled tasks | both TrueWhys jobs off since 30 Nov | ONE lean Sonnet job, twice a week, for the analytics/48-h check (Part 11, step 2) |

---

## 10. Targets and the decision rule

New-formula Shorts (NEW-1…4) vs the median of the old Shorts in the same weeks:
| Metric | Old median now | Target for new Shorts |
|---|---|---|
| Stayed % | 50.5 % | ≥ 60 % |
| Rel. retention at 10 % | 0.40 | ≥ 0.50 |
| Likes per view | 1.2 % | ≥ 2 % |
| Shares per Short | ~0 | ≥ 5 |
| Views after 7 days | ~1,200 | ≥ 3,000 |
**Decision on Sat 9 Jan:** if ≥ 2 of the 4 new Shorts beat the old median by ≥ 50 % on stayed % or 7-day views, move to 2 new-formula
Shorts per week (Tue + Thu) and push the old backlog later. If only the Wow lane wins, shift there. If nothing wins, test the next
suspect (no narrator at all, or a different visual style). Judge the magnet Short (A-037) by its stayed % on 8–9 Dec.
Owner: once, paste Studio's "Viewed vs swiped away" for 3 Shorts, so we can calibrate our stayed % proxy.

---

## 11. Instructions for the production session (in this order)

1. **Today/tomorrow (one batch, ~410 quota units):** quickly re-check lead characters and palettes, then apply the 8 moves in
   `docs/audit/2026-12-07_schedule.json` (`"moves_30_days"`, then `"moves_jan_feb"`) in the listed order with
   `python tools/yt_reschedule.py <id> <to_utc> <episode_dir>` (A-030 → 10 Dec is first and most urgent). Verify with videos.list.
   Then rewrite the STATUS.md NEXT list as one clean, current calendar and delete the stale lines.
2. **Measurement loop:** run `lib/yt_stats.py 28` + `tools/topic_results.py` now, and the 48-h checks for A-036/A-037 on 8–9 Dec. Propose
   to the owner to re-enable ONE lean twice-weekly check (Sonnet, the existing "TrueWhys check" prompt plus the 48-h checks). Usage
   is shared with other projects, so keep it within ~10 tool calls.
3. **Produce NEW-1 (Ghost Army) for Thu 17 Dec** with the Quality standard v3 (Part 7) in its own fresh session. Then NEW-2 (22 Dec),
   NEW-3 (31 Dec; Kaggle by 26 Dec), NEW-4 (5 Jan). Each: 2+ sources per fact, religion check, variety check, AI disclosure test,
   SEO step, custom thumbnail, SRT. Same upload rules as today (private + publishAt ≥ 1 h ahead).
4. **Craft upgrades for the new Shorts:** an acting pack for the new leads (≥ 6 expressions incl. 2 extreme, ≥ 10 dynamic poses,
   turns). The narrator persona line in direction.json. Joke beats in the script. No title-as-question opening. Channel grid test (G5).
5. Keep publishing the finished backlog and the 5 long videos as scheduled. **No new long video before the 20 Jan decision.**
6. Fill the later Thursday slots (NEW-5 … NEW-10) from the backup list or the winner of the 9 Jan decision. Keep the style limits
   in the schedule file (`"new_video_rules"`): NEW titles never start with "Why".
7. Propose to the owner (do not change on your own): a slimmer CLAUDE.md with one length rule (by lane) and the removal of the
   outdated "AI field = No on all videos" line.
8. Report to the owner in ≤ 10 lines after step 1 and after each new upload.

## 12. Owner actions (simple)
1. In YouTube Studio, check that "Altered content" = **Yes** on: Fold Paper (goes public 8 Dec), Plane Ashtrays, Magnet.
2. Paste "Viewed vs swiped away" for any 3 Shorts (Studio → Analytics → the Short → Engagement), once.
3. Decided with your 7 Dec permission: 3 Shorts a week (Tue, Thu, Sat) and the moves in the calendar. Tell the production
   session only if you disagree with pausing NEW long videos until a Short theme breaks out (L11 is decided on 20 Jan).
   Say yes or no to one lean twice-weekly analytics check (it uses some of your Claude usage).
4. Optional: download ~20 tracks from the YouTube Audio Library into the music library (no software needed).

---

## Sources
- YouTube Help: Disclosing use of GenAI content — https://support.google.com/youtube/answer/14328491 (read 7 Dec 2026)
- YouTube Help: "How this content was made" — https://support.google.com/youtube/answer/15447836
- YouTube Help: Channel monetization policies — https://support.google.com/youtube/answer/1311392 (sections "Generic or Repetitive
  Content", "Reused content", "AI Personas Related to Sensitive Topics"; notice of 15 Jul 2025)
- YouTube Help: How engagement metrics are counted — https://support.google.com/youtube/answer/2991785
- YouTube Help: YPP overview and eligibility — https://support.google.com/youtube/answer/72851
- TechCrunch (26 Mar 2025): YouTube changes how Shorts views are counted — https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted
- Community benchmarks for "viewed vs swiped" (unofficial): https://contentmatch.io/youtube-shorts-algorithm-viewed-vs-swiped-ratio-2026/ ,
  https://www.vidpal.ai/blog/good-retention-rate-for-youtube-shorts-benchmarks-2026
- Format being mass-copied (vendor page, figures not verified): https://www.revid.ai/true-story-cartoon-shorts
- Release dates (aggregators, verify on the day): https://www.the-numbers.com/movies/release-schedule
- Our data: `docs/audit/2026-12-07_data.md`. Competitor data: YouTube Data API videos.list + yt-dlp flat playlists, 7 Dec 2026.

# Proposals to the owner (7 Dec 2026, audit Part 11 steps 2 + 7). Nothing here is changed until the owner says yes.

## A. One lean twice-weekly check (audit step 2) — OWNER SAID NO (7 Dec). Not enabled; measurements only when he asks.
- What: re-enable ONE scheduled task, Sonnet, Sun + Wed 02:00 Pakistan (Sat + Tue 21:00 UTC), bound to a small session with the repo.
- It does only: `python3 lib/yt_stats.py 28` + `python3 tools/topic_results.py`; the 48-h / 7-day checks due (stayed %, rel. retention 10 %,
  avg % viewed, likes/view, shares → topic_results.md, one lesson line); the "AFTER YOUTUBE QUOTA RESET" list; anything due in STATUS NEXT.
  Max ~10 tool calls; if nothing is due, stop in 3. No new videos, no edits beyond those files.
- Cost: a small part of your Claude usage twice a week. Without it nobody does the 48-h checks (both old jobs are off since 30 Nov).

## B. Slimmer CLAUDE.md (audit step 7) — OWNER SAID YES (7 Dec). DONE: 27.9 KB → 16.4 KB, full old text in docs/rules_history.md; AI field per video ("always decide yes or no as per video content").
- Today 27.5 KB, read by every session. Proposal: keep only current rules (~10 KB): ethics/religion, quality gates (link to Quality standard v3),
  keys, upload/timing rules, the 7 Dec plan; move history and examples to docs/rules_history.md.
- ONE Shorts length rule by lane (today 3 conflicting ones: 22–35 s, 25–40 s, 35–55 s): Story 45–60 s, Wow 10–20 s, Trend 30–45 s.
- Remove the outdated "(owner 16 Nov: never forget the AI field = No on all videos)" in the YouTube-quota line: the 18 Nov per-video
  AI-disclosure rule replaced it (some videos are correctly Yes).

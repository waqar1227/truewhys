# YouTube compliance check (21 Dec 2026), YT-Channel-Saver checklist (MIT, github.com/generalizingai/YT-Channel-Saver)

Installed: `pre-upload-checklist.md` (repo root) + skill `.claude/skills/preupload` (/preupload). 24 scheduled videos audited.

| Checklist section | Result | How we meet it |
|---|---|---|
| 1 Originality | PASS | own research/script/sets per video, variety rule + channel-grid test (G5), no reused clips, no compilations, no stock loops |
| 2 Facts & sources | PASS | 2+ sources per claim in sources.md; all 24 descriptions list sources |
| 3 AI disclosure | PASS | per-video decision (docs/ai_disclosure.md), upload refused without it; never hidden |
| 3 One consistent narrator voice | DIFFERENT BY DESIGN | owner rule 27 Nov picks a voice per video; not a YouTube policy requirement, kept |
| 4 Listen to narration | PARTLY | voice_human_check.py + numbers; sessions can't hear → owner spot-listen of first 3 s + joins |
| 4 Licensed music/SFX | PASS | CC0 / CC-BY credited in credits.md + description |
| 5 Policy & copyright | PASS | original cast/thumbnails, no logos/real people, no health advice, honest titles |
| 6 Packaging & metadata | PASS (1 fix) | A-039 description had "Strange Maps #643" (stray hashtag) → "no. 643", applied 21 Dec (snapshot saved) |
| 6 Made for kids | PASS | lib/youtube.py sets selfDeclaredMadeForKids = false on every upload |
| 7 Channel hygiene (monthly) | OWNER | Studio > Content: check copyright claims / limited-ads icons once a month (the API can't see claims) |

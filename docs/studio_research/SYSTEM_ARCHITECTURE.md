# System architecture: 12 roles mapped to real tools (16 Dec 2026)

Shared infrastructure (all channels): `lib/` + `tools/` + `library/`, Kaggle GPU jobs, YouTube tooling. Per channel: a
**profile** (language, voices, styles, length, captions, ethics notes, cast bible). Only the TrueWhys profile exists here (CLAUDE.md).

| # | Role | Input → Output | Tool now | Fallback | On failure |
|---|---|---|---|---|---|
| 1 | Researcher | topic idea → topic.md (4-S test, religion check), sources.md | web search, vidIQ (research only), TubeLab free, YouTube API | manual sources | drop topic |
| 2 | Scriptwriter | topic.md → lines.txt + direction.json | Claude (G2 rules) | — | rewrite until G2 passes |
| 3 | Film director | script → shots.json, look.md | Claude + skill §2b | — | animatic redo |
| 4 | Storyboard artist | shots.json → animatic frames | lib animatic tools (Blender preview / flat 2D) | stills | redo shot |
| 5 | Character designer | brief → cast sheet, rig | cast v2.1/2.2, MPFB 2, CC0 packs | new original toon | no Mixamo, no real likeness |
| 6 | Cinematographer | shots → camera/light per shot | Blender cameras, look.md palette | — | — |
| 7 | Animation engine | shots → plates | Blender on Kaggle T4 (T/R); CPU flat 2D (F); **new: WanGP I2V (Wan 2.2/LTX-2.x) from our own frames** | Blender keyframes | resume from render checkpoint; retry once; else simplify shot |
| 8 | Voice director | lines + tags → FLAC masters | Gemini TTS (`lib/voice_gemini.py`) | Kokoro (EN; **HI tested**) | voice_human_check must pass |
| 9 | Sound designer | timing → mix | `lib/audio.py` real mode, CC0 SFX, ambience | procedural (last resort) | listen-check |
| 10 | Editor | plates + mix → final MP4 | `lib/compose.py` (1080×1920 / 1920×1080) | ffmpeg | contact sheet re-check |
| 11 | QA agent | final → qa.md (G1–G7, AI test) | skill §9, contact sheet, `voice_human_check.py` | — | block upload |
| 12 | SEO specialist | final → upload_meta.json, seo.md, SRT, thumbnail | `tools/seo_research.py`, `lib/youtube.py`, `tools/make_srt.py` | — | quota → after reset |

AI-video rule inside role 7: only image-to-video starting from our rendered frame (identity lock), short shots (2–5 s), checked
frame-by-frame for morphing/hands; realistic-looking output → AI disclosure "Yes" per `docs/ai_disclosure.md`.

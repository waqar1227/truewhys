# System audit: TrueWhys production system (16 Dec 2026)

## Strengths (keep)
- Original cast (cast v2.1/v2.2) and sets in Blender; Kaggle T4 GPU renders (Style T/R); CPU flat 2D (Style F) allowed as final.
- Gemini TTS with per-line emotion tags + `tools/voice_human_check.py`; Kokoro fallback; FLAC masters.
- Real-sound mix (`lib/audio.py`: CC0 SFX, ambience beds, ducked music).
- Quality standard v3 gates G1–G7, animatic check, contact-sheet QA, AI-disclosure register, religion check.
- Full YouTube upload/schedule/SRT/thumbnail/SEO tooling; registers (looks, ai_disclosure, topic_results).

## Weaknesses (measured or known)
| Weakness | Evidence | Fix in plan |
|---|---|---|
| Kaggle dependency and queue risk | token outage 8–16 Dec left 4 renders blocked; Ghost Army missed its slot | P0: submit ≥ 2 days early (rule exists) + one retry script |
| Character motion is keyframed/procedural: stiff in places | QA notes on body mechanics (G3 "big full-body reactions") | P1: AI I2V shots for organic motion where it matters |
| No lip-sync for on-screen speakers | narrator-only format so far | P2: Rhubarb for toon mouths |
| Gemini TTS quota (~18 req/day shared) | STATUS history | Kokoro fallback; batch voicing |
| No single orchestrator command | many per-step scripts | P3: `tools/episode.py` stage runner with resume |
| Hindi/Urdu, child voices | not needed for TrueWhys; needed for other channels | Kokoro hi tested; UR/child to test |

## Not a weakness (checked)
- Auto stock-footage tools (MPT etc.) would lower quality and add YPP risk; do not add.

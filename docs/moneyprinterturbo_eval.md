# MoneyPrinterTurbo evaluation (16 Dec 2026)

Repo: https://github.com/harry0703/MoneyPrinterTurbo (MIT, v1.3.13). Restore: `bash tools/mpt/setup_mpt.sh` (own venv, outside the repo).
Run: from the MPT folder, `SSL_CERT_FILE=/root/.ccr/ca-bundle.crt .venv/bin/python <repo>/tools/mpt/mpt_run.py <cli flags>`.

## What it is
A pipeline: LLM script → search keywords → **stock clips** (Pexels / Pixabay / Coverr) or **paid AI video APIs**
(Seedance, Wavespeed, MuAPI, UseAPI, OFox, MiniMax, HiAPI, Infistar, Modelflare, Jalapeno, Aigei: all need `--confirm-*-charge`)
→ TTS (edge-tts, Azure, Gemini, Kokoro, ElevenLabs, Fish, SiliconFlow…) → Whisper/edge subtitles → MoviePy concat with
fade/slide/zoom transitions, burned-in subtitles, random BGM. Also: Ken-Burns image zoom, batch tasks, 9:16/16:9/1:1,
`--video-materials` (assemble your own clips), `--custom-audio-file`, `--stop-at` stages, WebUI (Streamlit), FastAPI, upload-post.

## Test (done, output inspected)
Topic "candle smoke relights a candle", 9:16, Pixabay stock + our Kokoro voice (edge-tts is blocked here by the proxy CA),
fade transitions, no BGM. Result: 1080×1920, 30 fps, 18.5 s, 1.5 Mb/s, rendered in ~2 min on CPU.
Contact-sheet check: unrelated clips (a real woman at a table, a burning letter "A", an AI fantasy dragon-candle image);
the actual phenomenon (flame jumping down the smoke) is never shown; no subtitles produced.

## Verdict: NOT used for our videos
| Gate | Result |
|---|---|
| Originality / YPP "reused content" | FAIL: other people's stock clips stitched together = the exact "generic/repetitive" pattern |
| Real people / brands (CLAUDE.md) | FAIL: stock search returns real people |
| G3 animatic (key object in frame 0, shows the phenomenon) | FAIL: keyword search can't stage our story beats |
| Cast / look / variety rules | FAIL: no characters, no look.md control |
| Free only | Only stock + local TTS are free; every AI-video provider is paid → never enable |
| Captions | It burns subtitles in; owner rule: no burned-in captions (off via `--subtitle-enabled false`) |
| Image zoom motion | Forbidden as a substitute for real animation |

Our own pipeline already does everything it does better: Blender/Kaggle GPU renders (T/R), code-drawn F style, Gemini TTS
with per-line direction + Kokoro fallback, faster-whisper timing + SRT upload, real-SFX mix (lib/audio.py), lib/compose.py.

## Allowed narrow uses (optional, never for a final frame)
- Quick throw-away mood/pace reference from our OWN clips: `--video-materials <our renders> --custom-audio-file <our voice> --bgm-type none`.
- Read its code for ideas (codec fallback, clip de-duplication). Nothing was copied into lib/.
- Do NOT: use stock footage as footage, use any `--confirm-*-charge` provider, use its LLM script as a script (G1/G2 need our research).

## Connectors checked the same day (no billing enabled)
Paid/credit-based, not used for production: vidIQ video/image generation (research only per CLAUDE.md), Faceless (credits),
OpusClip (needs Pro plan), Video2Prompt (credits), Adobe Firefly generation (credits), HyperFrames (edits a person's own clip).
Descript: only if a transcript job needs it and the free allowance covers it.

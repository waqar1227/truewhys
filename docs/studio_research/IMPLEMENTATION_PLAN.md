# Implementation plan (16 Dec 2026), in priority order

Rule: episode renders always go first on Kaggle (max 2 GPU sessions, ~30 GPU h/week). Tests run only when a slot is free.
Free tools only; nothing paid; experiments stay out of production paths until they pass QA.

| P | Item | Where | Cost | Done when |
|---|---|---|---|---|
| P0 | Episode renders A-038…A-041 re-pushed in slot order | Kaggle | episode GPU | all 4 uploaded |
| P1 | **WanGP I2V test on Kaggle T4**: pinned commit, Wan 2.2 TI2V-5B (and LTX-2.x if it fits), 3 shots of 3–5 s from our own cast renders (walk, turn, hand-object). Measure: fits 16 GB?, s/frame, morphing, hands, identity drift | private kernel `truewhys-test-wangp` | ~1–2 GPU h | BENCHMARK_RESULTS.md filled with real numbers + contact sheet |
| P2 | Rhubarb Lip Sync (MIT, CPU) → visemes for toon cast mouths | `lib/` | free | one test shot |
| P3 | `tools/episode.py`: stage runner (voice→animatic→render→compose→QA) with resume checkpoints | repo | free | used on next episode |
| P4 | Real-ESRGAN / RIFE post pass for Kaggle plates (only if P1 shows a need) | Kaggle | small GPU | A/B contact sheet |
| P5 | Other channels: Urdu + child voice test (Gemini TTS 1–2 requests on a spare-quota day; Indic Parler-TTS on Kaggle) | their repos | quota | needs those repos attached |
| P6 | ACE-Step music test (Apache-2.0) | Kaggle | ~0.5 GPU h | compare vs real CC0 music |

Not planned: stock-footage generators (MPT, purffle, MPV2, ShortGPT), paid video APIs, voice cloning, non-commercial models.

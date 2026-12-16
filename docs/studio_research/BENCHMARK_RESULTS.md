# Benchmark results (16 Dec 2026). Only real, executed tests are listed.

| Test | What ran | Result |
|---|---|---|
| MoneyPrinterTurbo v1.3.13 | 9:16 Short "candle smoke relights a candle", Pixabay stock + Kokoro voice, CPU | 1080×1920, 30 fps, 18.5 s, ~2 min render. **Fail**: unrelated stock clips incl. a real person and an AI fantasy image; phenomenon never shown. Details: `docs/moneyprinterturbo_eval.md` |
| Kokoro v1.0 Hindi TTS | 2 sentences (kindness scene), voices `hm_omega` (male) and `hf_alpha` (female), CPU | 8.8 s / 8.4 s of audio in 2.3 s each. Whisper-small read it back almost word for word (minor spelling only). **Pass** for clarity; emotion range is flatter than Gemini. Samples: `docs/voice_samples/kokoro_hindi_*.flac` |

## Not produced (honest status)
- **Benchmark 1 (Dil Jeeto Yaar, Hindi/Urdu, 9:16)** and **Benchmark 2 (Sheru Bhai, 16:9)**: not made. Those channels' repos,
  characters (incl. Sheru Bhai references) and voices are not in this session; moving-character AI video is untested on our GPU.
- **Benchmark 3 (educational, English)**: this is the existing TrueWhys pipeline; recent finished examples are the scheduled
  Shorts (e.g. A-022 padlock, A-017 cloudy ice). No new 60–90 s benchmark was rendered, to keep Gemini quota and Kaggle GPU for
  the real episodes.
- **AI video (Wan 2.2 / LTX-2.x via WanGP)**: not run yet (plan P1).

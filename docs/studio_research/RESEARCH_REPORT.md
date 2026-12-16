# Research report: AI video production upgrade (16 Dec 2026)

Scope note: this repository is **TrueWhys only**. Dil Jeeto Yaar, Sheru Bhai, Arcigma and Wobble Parade are not in this session's
repositories (GitHub access is limited to waqar1227/truewhys), so their profiles below are plans, not built systems.

## 1. Bottom line
1. **Keep our core** (original Blender 3D cast + sets on Kaggle T4, code-drawn flat 2D, Gemini TTS with per-line direction, Kokoro
   fallback, real CC0 SFX, faster-whisper timing, own compose/QA/upload). It already beats every "auto Shorts" repo tested or read,
   because those all assemble **stock footage** (reused-content risk) or call **paid** video APIs.
2. **One real upgrade path for "genuine moving characters":** open-weight video models (**Wan 2.2 TI2V-5B / LTX-2.x**) run through
   **WanGP** on Kaggle's free T4, used as **image-to-video from our own rendered character frames** (keeps identity), never as
   text-to-video of random people. Not yet tested on T4 → first item of the plan.
3. **Audio:** Kokoro speaks Hindi (tested today, male `hm_omega`, female `hf_alpha`, ~4× faster than real time on CPU). Urdu and
   child voices still need a free, commercially-licensed model (candidates below, unverified).
4. **Nothing paid was enabled.** Repos whose core needs paid APIs or forbid commercial use are marked and excluded.

## 2. Findings by weak area
| Area | Best free option found | Licence | Status |
|---|---|---|---|
| Character movement (A) | Blender rigs (ours) for exact control; Wan 2.2 / LTX-2.x I2V via WanGP for organic motion | GPL app (outputs free) / Apache-2.0 / LTX ≤ $10 M | Blender verified; AI video **unverified on T4** |
| Consistency (B) | 3D rigs = identity by construction; for AI shots: I2V from a rendered reference frame + optional Wan LoRA trained on our renders | Apache-2.0 | plan |
| Inconsistency detection (B) | frame-to-reference similarity with DINOv2/CLIP embeddings (Apache/MIT). Avoid InsightFace weights (non-commercial) | Apache/MIT | plan |
| Voices (C) | EN: Gemini TTS + Kokoro (in use). HI: Kokoro hi (**tested**). UR + child voices: Gemini TTS multilingual or Indic Parler-TTS (Apache-2.0) | — | UR/child **unverified** |
| Lip-sync (C) | Toon rigs: Rhubarb Lip Sync (MIT, CPU) → mouth shapes in Blender. AI faces: LatentSync (Apache-2.0, GPU) | MIT / Apache | plan |
| Music (C) | Real CC0 / Kevin MacLeod (in use). Generative: ACE-Step (Apache-2.0) | Apache | ACE-Step unverified |
| SFX (C) | Freesound CC0 + BigSoundBank (in use). Avoid models with NC weights | — | in use |
| Mastering (C) | ffmpeg loudnorm + our lib/audio.py ducking (in use) | — | in use |
| Upscale / interpolation (D) | Real-ESRGAN (BSD-3), Practical-RIFE (MIT); also inside WanGP | BSD/MIT | plan (GPU) |
| Story / retention (E) | Our Quality standard v3 (hook ≤ 9 words, beat every 4–6 s, twist, loop) is stricter than any repo's prompt system. Borrow: VideoAgents/OpenMovie "story bible" for episodic series | — | in use |
| Automation (F) | Our lib/ + tools/ cover research→upload; missing: one orchestrator command per episode | — | plan |
| Cost (G) | CPU here (F style, audio, compose); Kaggle T4 ~30 GPU h/week free for 3D + AI video | — | in use |

**Excluded by licence:** KupkaProd (non-commercial), ai-film-director (no licence), XTTS-v2 (CPML non-commercial),
F5-TTS weights (CC-BY-NC), MusicGen weights (CC-BY-NC), Wav2Lip (non-commercial), InsightFace models (non-commercial).
(Licences of models not cloned today are from prior knowledge — re-check each model card before use.)

**Excluded by policy:** voice cloning of any real person; stock footage as story footage; paid generation credits.

## 3. Successors found
LTX-2 → **LTX-2.5** (in the same repo's model table). Wan 2.2 → used inside **WanGP**, which also bundles newer models
(Hunyuan 1.5, Kandinsky, upscalers). MoneyPrinterTurbo → purffle-shorts / MPV2 are the same stock-montage idea (no gain).

## 4. Tests actually run
See BENCHMARK_RESULTS.md: MoneyPrinterTurbo render (rejected), Kokoro Hindi TTS (passed). No AI-video render yet.

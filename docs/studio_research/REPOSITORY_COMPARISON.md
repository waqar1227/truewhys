# Repository comparison scorecard (16 Dec 2026)

**How verified:** every repo was shallow-cloned on 16 Dec 2026 (exists, last commit, licence file, file count, API keys referenced in code).
Only **MoneyPrinterTurbo** was installed and run (see `docs/moneyprinterturbo_eval.md`). All other scores are a **desk assessment
of source + docs, NOT a render test** — marked "unverified" where it matters. No GPU was used (Kaggle is reserved for episode renders).

Scoring: quality 20 · animation 15 · consistency 15 · audio 10 · automation 10 · hardware 10 · maintenance 5 · integration 5 · licence 5 · cost 5.

| # | Repo | Licence (code) | Last commit | Paid APIs in code | Score | Verdict |
|---|---|---|---|---|---|---|
| 1 | [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP) | WanGP Community 2.0: free use, outputs may be sold (credit WanGP when selling an output); no SaaS resale | 2026-12-15 | optional only (Kling/BFL/Replicate) | **77** | **Best candidate.** One app for Wan 2.1/2.2, LTX-2.x, Hunyuan, upscalers, TTS; low-VRAM (claims 4 GB), supports older NVIDIA (20xx gen → Kaggle T4 likely). Unverified on T4. |
| 2 | [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) | code Apache-2.0; **weights LTX-2.x Community Licence: free under US$10 M annual revenue** | 2026-11-24 | none required | 67 | Audio+video in one model; successor LTX-2.5 exists. Run via WanGP rather than alone. |
| 3 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | MIT | 2026-12-15 | HeyGen, ElevenLabs, fal, Kling, BFL (heavy) | 66 | Agentic editor on Remotion. Good ideas (agent roles), but most paths are paid. Borrow structure only. |
| 4 | [AgenticsWorld/VideoAgents](https://github.com/AgenticsWorld/VideoAgents) | MIT | 2026-12-11 | Kling, fal, OpenRouter, MiniMax, Pexels/Pixabay | 65 | Novel→episodes multi-agent; README itself quotes ~$3 per video → paid. Borrow the episodic continuity "bible" idea. |
| 5 | [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | Apache-2.0 (code + weights) | 2026-09-21 | none | 61 | TI2V-5B (720p, 24 fps) is the realistic size; official code needs ~24 GB → use WanGP/diffusers offload on T4 (unverified). |
| 6 | [Lightricks/LTX-Desktop](https://github.com/Lightricks/LTX-Desktop) | Apache-2.0 | 2026-11-23 | optional LTX/fal/Gemini keys | 61 | Desktop GUI app; not usable headless in our cloud. Owner's laptop is too weak. Skip. |
| 7 | [BitraAI/ai-film-director](https://github.com/BitraAI/ai-film-director) | **no licence file → all rights reserved** | 2026-08-26 | ComfyUI local | 60 | Good ComfyUI story→sheets→storyboard flow, but code cannot legally be reused. Ideas only. |
| 8 | [Matticusnicholas/KupkaProd-Cinema-Pipeline](https://github.com/Matticusnicholas/KupkaProd-Cinema-Pipeline) | **Non-commercial** | 2026-07-19 | none (Ollama + ComfyUI + LTX 2.3) | 60 | Fully local, but licence forbids monetised channels. **Excluded.** |
| 9 | [changji-ai/ChangJi](https://github.com/changji-ai/ChangJi) | Apache-2.0 | 2026-09-29 | PPIO (paid cloud) | 58 | Chapter→shot→image→video; needs paid PPIO. |
| 10 | [mojomast/open-higgsfield-skills](https://github.com/mojomast/open-higgsfield-skills) | MIT | 2026-10-30 | Comfy cloud API key | 58 | Claude-skill style camera-move prompt library; prompts worth reading, cloud part paid. |
| 11 | [zh683/narrascape](https://github.com/zh683/narrascape) | MIT | 2026-07-26 | ARK, MiniMax, OpenAI, DeepSeek | 57 | Narration-driven docs on Remotion; paid model APIs. |
| 12 | [OpenMovieLabs/OpenMovie](https://github.com/OpenMovieLabs/OpenMovie) | MIT | 2026-09-09 | Anthropic key + "models you choose" | 57 | Desktop studio (TypeScript). Character/storyboard bible concept useful; app not headless. |
| 13 | [itsjwill/vanta](https://github.com/itsjwill/vanta) | MIT | 2026-07-25 | none core (Remotion + Kokoro) | 56 | Wrapper of 40+ repos; includes **voice cloning** (GPT-SoVITS) — we never clone voices. |
| 14 | [Chamanrajragu/purffle-shorts](https://github.com/Chamanrajragu/purffle-shorts) | MIT | 2026-12-09 | optional; Ollama + Kokoro + Pexels | 54 | Stock-footage Shorts generator — same reused-content problem as MPT. |
| 15 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | MIT | (v1.3.13) | many paid video APIs | 52 (**tested**) | Ran it: stock montage, real people, phenomenon never shown. Rejected. |
| 16 | [FujiwaraChoki/MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) | MIT | 2026-09-16 | Gemini, Post Bridge | 44 | Social-posting bot more than a video engine. |
| 17 | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | MIT | **2025-02-10 (stale)** | OpenAI, ElevenLabs, Pexels | 40 | Unmaintained. Skip. |

### Score breakdown (top 5)
| Repo | Qual | Anim | Cons | Audio | Auto | HW | Maint | Integ | Lic | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| WanGP | 17 | 12 | 9 | 6 | 5 | 10 | 5 | 4 | 4 | 5 |
| LTX-2 | 16 | 11 | 8 | 7 | 3 | 5 | 5 | 4 | 3 | 5 |
| OpenMontage | 12 | 8 | 8 | 7 | 9 | 5 | 5 | 4 | 5 | 3 |
| VideoAgents | 13 | 9 | 10 | 6 | 9 | 4 | 5 | 3 | 5 | 1 |
| Wan2.2 | 16 | 11 | 8 | 0 | 3 | 5 | 4 | 4 | 5 | 5 |

Unknown for all except MPT: real max duration, real T4 speed, morphing rate, Hindi/Urdu lip-sync quality → to be measured by the Kaggle test in IMPLEMENTATION_PLAN.md (P1).

**Security notes:** nothing except MPT was executed. MPT ran in its own venv; keys injected in memory only. WanGP is huge (4,361 files)
and downloads model weights at runtime → run only on Kaggle (isolated), pin a commit, download weights only from the official
Hugging Face orgs (Wan-AI, Lightricks). Never use tools with voice cloning of real people (vanta's GPT-SoVITS path).

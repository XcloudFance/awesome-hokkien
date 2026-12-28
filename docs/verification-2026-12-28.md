# Verification report — 2026-12-28

Method: Hugging Face API (existence, `createdAt`, license metadata, file lists, Space runtime), model-card text, arXiv abstract pages, HTTP status checks, a few web searches. One machine, one network.

Rule applied to the final list: only verified entries, and only entries with a stated license.

## In the list (verified)

- **ASR:** Breeze-ASR-26 (Apache-2.0; CER 30.13 on 30 samples, on the card), MERaLiON-3-3B-ASR (WER 46.50 / 36.43; Qwen3-ASR 66.17–128.21 in the same table), Qwen3-ASR (README lists Minnan; Apache-2.0).
- **TTS:** MERaLiON-OmniVoice-Hokkien-TTS, OmniVoice-Taigi-SuiSiann (CC-BY-SA-4.0), Paradee-Hokkien (CC-BY-NC-4.0), Kuih TTS Yiklung (two repos, Apache-2.0).
- **Dialogue:** Myna-Hokkien (Apache-2.0), LFM3-Omni-2B-Taigi + GGUF (`lfm1.0`; data counts and CER match the card), Meta 2022 (paper, blog; Space down).
- **Text LLM:** SARC-Taigi-LLM (Gemma terms), Taigi-Llama-2 (MIT / CC-BY-NC-SA-4.0).
- **Datasets:** Taiwan-Tongues-ASR-CE sample (CC0), tw-hokkien-seed-text (CC-BY-4.0, gated), Southeast Asian Hokkien TTS (paid, MDC-DLA-1.0).
- **Tools:** Gua-hang Taigi ASR / TTS (model repos).
- **Papers:** 10 arXiv / ACL papers, titles and dates checked.

## Left out, and why

| Item | Reason |
|---|---|
| WS-Min-ASR, WS-MIN-TTS (ASLP Lab) | No license stated |
| WenetSpeech-Min dataset | No license; HF repos contain only `.gitattributes` |
| BreezyVoice 26 | No open weights; demo not tested |
| MERaLiON-3-10B | Model card never mentions Hokkien |
| Xiamen Univ. + Tianju system | Proprietary; WeChat mini-programs not tested |
| TAIDE learning companion | Not an open resource; no license |
| IMA Taiwan Tongues literature datasets | Gated; license terms not verifiable (HF metadata says only `cc`) |
| SuiSiann_raw_tone | HF card empty, no license |
| TAT, TaigiSpeech, YT-THDC data | License / download not verified |
| tw-hokkien-audio | API 401 |
| SuíSiann TTS service | No official page found; the Vercel app is third-party |
| Penang Hokkien TTS paper | Content not read |
| NYCU SARC demo hub, GitHub topic pages | Servers unreachable / HTTP 429 |
| `AlanCh29/language-confussion` | GitHub 404 |
| MinSpeech | Not found |
| Philippines / Indonesia Hokkien | Out of scope by decision |
| Qwen3-TTS / CosyVoice3 Minnan support | Not confirmed |

## Differences from the initial notes

- Myna-Hokkien: HF created 2026-07-21, not 2026-10.
- Gua-hang Taigi: model repos only, no datasets.
- Meta Hokkien Space: `RUNTIME_ERROR`.
- Breeze-ASR-26: HF repo created 2025-11-28.
- Qwen3-ASR: Minnan is in its own README.

## Not pushed

Nothing has been committed, created remotely or pushed.

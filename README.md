# awesome-hokkien

> **Make Hokkien Great Again.**

[English](README.md) · [简体中文](README.zh-CN.md) · [閩南語](README.nan.md) (machine translation, unreviewed)

A curated list of **AI resources for Hokkien / Taigi / Minnan / 闽南语 / 福建话**: speech recognition (ASR), speech synthesis (TTS), spoken-dialogue / omni models, text LLMs and translation, datasets, benchmarks and papers. Scope: Hokkien / Taigi / Minnan only, all regions (Taiwan, Singapore, Fujian, Malaysia, …).

- **Links only.** This repo contains no third-party weights, audio or data.
- **Verified on 2026-12-28.** Every entry was opened and checked (existence, files, license, dates). Only verified entries are listed. An entry with no stated license is left out.
- **Self-reported numbers stay with their source.** Scores come from different test sets and are **not comparable across rows**. Never rank them against each other.
- Non-AI resources (dictionaries, input methods, learning sites): see [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi). This list does not duplicate it.

**Legend** — `✅` checked on 2026-12-28 · `⚠️` caveat worth knowing · `❌` listed but currently broken · **Demo**: `live` = interactive, `samples` = pre-generated audio only, `none`. **Source**: `official` = released by the authors' own org, `3rd` = third party.

## Contents

- [ASR](#asr)
- [TTS](#tts)
- [Spoken dialogue / Omni / Audio LLM](#spoken-dialogue--omni--audio-llm)
- [Text LLMs and translation](#text-llms-and-translation)
- [Datasets](#datasets)
- [Evaluation and tools](#evaluation-and-tools)
- [Papers](#papers)
- [Related lists](#related-lists)

## ASR

| Name | Region / accent | Year | Org / author | Weights | Demo | License | Links | Notes |
|---|---|---|---|---|---|---|---|---|
| Breeze-ASR-26 (official) | Taiwan | 2026 (HF repo created 2025-11-28) | MediaTek Research, NYCU SARC | ✅ yes (Whisper-large-v2 fine-tune) | live, 3rd: [suko Space](https://huggingface.co/spaces/suko/whisper-taiwanese-demo) (running on 2026-12-28) | Apache-2.0 | [model](https://huggingface.co/MediaTek-Research/Breeze-ASR-26) · [faster-whisper, 3rd](https://huggingface.co/paulpengtw/faster-whisper-Breeze-ASR-26) · [announcement](https://www.cio.com.tw/108084/) | ✅ Trained on ~10,000 h of **synthetic** speech. Outputs **Mandarin characters**, not Taigi orthography. Self-reported avg CER 30.13% on **30 samples** (model card; compared there with Taiwan MOE input method 30.70, Yating 32.11, Gemini 3 Flash 32.52). |
| MERaLiON-3-3B-ASR (official) | Singapore | 2026 (HF 2026-05-24) | A\*STAR I²R | ✅ yes | none for this checkpoint; the hosted ASR API variant is reported separately | MERaLiON-3 Public Licence | [model](https://huggingface.co/MERaLiON/MERaLiON-3-3B-ASR) | ✅ Covers Hokkien and Cantonese. Self-reported Hokkien WER 46.50 (3B) and 36.43 (hosted API) on the authors' locked suite (3 test sets, incl. `taiwan_tongues_hokkien_test`). The same table lists Qwen3-ASR at 66.17–128.21 WER on those sets. Author-run. |
| Qwen3-ASR (official) | General; README lists "Minnan language" among 22 Chinese dialects | 2026 (HF 2026-01-28) | Alibaba Qwen | ✅ yes | none listed | Apache-2.0 (HF metadata) | [GitHub](https://github.com/QwenLM/Qwen3-ASR) · [blog](https://qwen.ai/blog?id=qwen3asr) | ✅ Minnan listed in the README. ⚠️ MERaLiON's third-party evaluation found high error rates on Hokkien (see above). |

## TTS

| Name | Region / accent | Year | Org / author | Weights | Demo | License | Links | Notes |
|---|---|---|---|---|---|---|---|---|
| MERaLiON-OmniVoice-Hokkien-TTS (official) | Singapore | 2026-05 (HF 2026-05-23) | A\*STAR I²R | ✅ yes | none | MERaLiON-3 Public Licence | [model](https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS) | ✅ Built on OmniVoice, SFT + GRPO. Input is Chinese characters (Malay/English loanwords ok). Voice cloning. Training data source not stated on the card. |
| OmniVoice-Taigi-SuiSiann (3rd) | Taiwan | 2026 (HF 2026-11-23) | ga642381 (community) | ✅ yes | samples (in model repo) | CC-BY-SA-4.0 | [model](https://huggingface.co/ga642381/OmniVoice-Taigi-SuiSiann) | ✅ OmniVoice fine-tuned on the SuíSiann single-speaker corpus (Ms. Ông Siù-iông). Accepts Tâi-lô. Used as the teacher for LFM3-Omni-2B-Taigi's TTS corpus. |
| Paradee-Hokkien (3rd) | Singapore | 2026 (HF 2026-12-14) | sivasub987 | ✅ yes (~7.9M params, 8.1 MB int8 ONNX, CPU) | none | CC-BY-NC-4.0 | [model](https://huggingface.co/sivasub987/paradee-hokkien-tts) | ✅ Distilled from MERaLiON-OmniVoice-Hokkien-TTS. Card has a CER benchmark on 125 sentences judged by MERaLiON-3-3B-ASR (author-run). |
| Kuih TTS Yiklung Hokkien 1MB (3rd) | Singapore, Malaysia | 2026 (HF 2026-12-23) | Suarify | ✅ yes (ONNX voice 986,248 bytes; dictionaries add 10.53 MB) | samples (in repo) | Apache-2.0 for weights and runtime; upstream components keep their own licenses (card says so) | [v0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1) · [fast-0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1) | ✅ Original voice pipeline used MERaLiON's TTS, whose licence applies upstream. Some components are non-commercial only; read the card before commercial use. |

## Spoken dialogue / Omni / Audio LLM

| Name | Region / accent | Year | Org / author | Weights | Demo | License | Links | Notes |
|---|---|---|---|---|---|---|---|---|
| Myna-Hokkien (official) | Singapore | 2026 (HF created 2026-07-21, updated 2026-08-11) | SUTD iNLP Lab | ✅ yes | project page | Apache-2.0 | [model](https://huggingface.co/iNLP-Lab/Myna-Hokkien) · [project page](https://inlp-lab.github.io/Myna-Hokkien/) | ✅ End-to-end speech-to-speech on a Qwen3-Omni architecture; text in/out also supported. Card claims no existing open or closed omni model natively supports Hokkien. |
| LFM3-Omni-2B-Taigi (3rd, base: Liquid AI) | Taiwan | 2026 (HF created 2026-12-18) | justin0711 (community) | ✅ yes (+ [GGUF](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi-GGUF)) | samples (audio in repo); Colab mentioned on card | LFM Open License 1.0 (`lfm1.0`) | [model](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi) | ✅ ASR + TTS. Self-reported: real-speech ASR avg CER 0.2945 on 200 held-out sentences (52 speakers); TTS syllable error rate ~0.28 scored by Ryanjelly/gua-hang-taigi-asr. Training data: 20,107 real ASR sentences (14.78 h, from Taiwan-Tongues-ASR-CE, filtered), 14,557 long TTS sentences (23.39 h) plus 2,000 short ones, synthetic. See [datasets](#datasets) for the sources. |
| Meta Hokkien speech translation (official) | Taiwan | 2022 | Meta AI | — | ❌ HF Space status `RUNTIME_ERROR` on 2026-12-28 | CC-BY-NC-4.0 (Space) | [paper](https://arxiv.org/abs/2211.06474) · [blog](https://ai.meta.com/blog/ai-translation-hokkien/) · [Space](https://huggingface.co/spaces/facebook/Hokkien_Translation) | ✅ Paper and blog open. Hokkien↔English speech translation. Demo is down. |

## Text LLMs and translation

| Name | Region | Year | Org / author | Weights | Demo | License | Links | Notes |
|---|---|---|---|---|---|---|---|---|
| SARC-Taigi-LLM 27B / 12B (official) | Taiwan | 2026 (HF 2026-03-31 / 04-05) | NYCU Speech AI Research Center | ✅ QLoRA adapters on Gemma-3 (+ GGUF) | none | Gemma Terms of Use | [GitHub](https://github.com/taigikeyboard/SARC-Taigi-LLM) · [27b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-27b) · [12b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-12b) | ✅ Trained on IMA Taiwan Tongues Taigi datasets. GRPO phase listed as planned. The adapters need the Gemma base. |
| Taigi-Llama-2 (3rd) | Taiwan | 2024 (translator HF 2024-05-13) | lbh0830 / Bohanlu | ✅ yes (base, chat, translator) | none | repo MIT; Translator-7B CC-BY-NC-SA-4.0 | [GitHub](https://github.com/lbh0830/TW-Hokkien-LLM) · [Translator-7B](https://huggingface.co/Bohanlu/Taigi-Llama-2-Translator-7B) | ✅ Older, not 2026. |

No dedicated Singapore- or Fujian-accent text LLM found. I did not search exhaustively.

## Datasets

| Name | Content | Region | Year | Access | License | Links | Notes |
|---|---|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE (hokkien-sample) | Real Taigi speech, from Mozilla Common Voice | Taiwan | 2025-10 | ✅ open (tar shards) | CC0-1.0 | [dataset](https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample) | ✅ Card forbids trying to identify speakers. |
| tw-hokkien-seed-text (3rd) | ~3M synthetic all-Hanzi Hokkien sentences | Taiwan | 2026-03 | gated (manual approval) | CC-BY-4.0 | [dataset](https://huggingface.co/datasets/lianghsun/tw-hokkien-seed-text) | ✅ Metadata checked. |
| Southeast Asian Hokkien TTS | 2 h studio single speaker | Singapore / Malaysia | 2026-08-24 | **paid**: $8,400 | MDC-DLA-1.0 | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmt7ly2jb002mns07yuplkfbk) | ✅ Page shows the price and licence. |

## Evaluation and tools

| Name | Region | Year | Org / author | Weights | License | Links | Notes |
|---|---|---|---|---|---|---|---|
| Gua-hang Taigi ASR (3rd) | Taiwan | 2026 (HF 2026-11-25) | Ryanjelly | ✅ yes (adapter) | Apache-2.0 adapter; MIT code | [model](https://huggingface.co/Ryanjelly/gua-hang-taigi-asr) | ✅ Independent syllable-error-rate (SER) scorer and test sentences for Taigi TTS. Used by LFM3-Omni-2B-Taigi to score and filter audio. |
| Gua-hang Taigi TTS (3rd) | Taiwan | 2026 (HF 2026-11-25) | Ryanjelly | ✅ yes | CC-BY-SA-4.0; MIT code | [model](https://huggingface.co/Ryanjelly/gua-hang-taigi-tts) | ✅ Tâi-lô G2P lexicon and TTS. Built on ChhoeTaigi tables and Common Voice nan-tw sentences (CC0); the upstream Suí-siann transcripts are licensed for speech synthesis only (per its card). |

## Papers

| Title | Year | Link | Checked |
|---|---|---|---|
| Breeze Taigi: Benchmarks and Models for Taiwanese Hokkien Speech Recognition and Synthesis | 2026-02 | [arXiv:2603.19259](https://arxiv.org/abs/2603.19259) | ✅ title/date |
| WenetSpeech-Min: A Large-Scale Minnan Speech Corpus with Dual Transcriptions for Dialectal Speech Processing | 2026-09 | [arXiv:2609.36834](https://arxiv.org/abs/2609.36834) | ✅ |
| TaigiSpeech: A Low-Resource Real-World Speech Intent Dataset and Preliminary Results with Scalable Data Mining In-the-Wild | 2026-03 | [arXiv:2603.21478](https://arxiv.org/abs/2603.21478) | ✅ |
| TG-ASR: Translation-Guided Learning with Parallel Gated Cross Attention for Low-Resource ASR | 2026-02 | [arXiv:2602.22039](https://arxiv.org/abs/2602.22039) | ✅ |
| T-SANDHI: Tone Sandhi-aware Adaptive Network with Decoupled Hybrid Injection for Low-resource Taiwanese Hokkien ASR | 2026-09 | [arXiv:2609.18194](https://arxiv.org/abs/2609.18194) | ✅ |
| Lightweight Structured Chain-of-Thought Learning for Low-Resource Taiwanese Hokkien ASR | 2026-12 | [arXiv:2612.10578](https://arxiv.org/abs/2612.10578) | ✅ |
| Anchoring Speech with Semantics: A Multimodal Adapter Mechanism for ASR in Low-Resource Languages (SAMA-ASR) | 2026-08 | [arXiv:2608.29239](https://arxiv.org/abs/2608.29239) | ✅ |
| CLiFT-ASR: A Cross-Lingual Fine-Tuning Framework for Low-Resource Taiwanese Hokkien Speech Recognition | 2025-11 | [arXiv:2511.06860](https://arxiv.org/abs/2511.06860) | ✅ |
| Fantastic Taiwanese Hokkien Corpora and Where to Find Them: Bootstrapping Low-Resource Speech and Text via Off-the-Shelf LLMs and TTS (ROCLING 2026) | 2026 | [ACL Anthology](https://aclanthology.org/2026.rocling-main.10/) · [code + demo (MIT)](https://github.com/GuoYuKai-SaMuEl/taigi-speech) | ✅ |
| Speech-to-Speech Translation For A Real-world Unwritten Language (Meta) | 2022-11 | [arXiv:2211.06474](https://arxiv.org/abs/2211.06474) | ✅ |

## Related lists

- [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi) — dictionaries, input methods, learning sites, Bible audio. Complements this list.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections and broken-link reports are welcome.

## License

[CC0 1.0](LICENSE). Listed resources keep their own licenses.

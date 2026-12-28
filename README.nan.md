# awesome-hokkien

> **Make Hokkien Great Again.**

[English](README.md) · [简体中文](README.zh-CN.md) · [閩南語](README.nan.md)

> ⚠️ **機器翻譯初稿，未經人工校對。** 這份 README 是 AI 翻譯的，用字佮語法可能有錯，歡迎校對指正。
> *Machine-translated draft, not proofread by a human. Corrections welcome.*
>
> - **翻譯模型 / Model**：[SARC-Taigi-LLM-12b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-12b)（國立陽明交通大學語音 AI 研究中心，QLoRA adapter，Gemma-3-12b-it 為底座）。實際使用 4-bit 量化底座 [unsloth/gemma-3-12b-it-bnb-4bit](https://huggingface.co/unsloth/gemma-3-12b-it-bnb-4bit) 加載 adapter，貪婪解碼（`do_sample=False`）。
> - **設備 / Hardware**：NVIDIA GeForce RTX 5080（16 GB），Linux（Manjaro）；Python 3.14、PyTorch 2.11.0+cu128、transformers 5.27.1、peft 0.22.0、bitsandbytes 0.51.0。
> - **流程 / Pipeline**：以 [README.zh-CN.md](README.zh-CN.md) 為原稿 → OpenCC（`s2twp`）轉做臺灣正體用字佮詞彙 → 按片段交予模型翻成臺語漢字。連結、網址、數字、模型名先用佔位符保護，翻完才還原；每一段都檢查佔位符有保留，無過就重試。表格欄位數佮原稿全部 55 條連結（含目錄錨點）已經逐一對照過。
> - **日期 / Date**：2026-12-28。翻譯腳本：[docs/translation/translate_nan.py](docs/translation/translate_nan.py)。
> - 模型佮 adapter 的使用條款：Gemma Terms of Use。

閩南語 / 福建話 / Hokkien / Taigi / Minnan 的 AI 資源清單：語音辨識（ASR）、語音合成（TTS）、語音對話 / Omni / Audio LLM、文字 LLM 佮翻譯、資料集、評測、論文。範圍：干焦收閩南語 / 臺語 / Minnan，無限地區（臺灣、新加坡、福建、馬來西亞等）。

- 干焦放連結。 倉庫內底無任何第三方權重、音訊抑是資料。
- 2026-12-28 逐條核實。每條攏實際開啟檢查過（是否存在、有無檔案、許可證、日期）。 只收已核實的條目；無明確許可證的不收。
- 效能數字註明來源。無仝測試集的分數袂當互相較，嘛袂當用來排名。
- 詞典、輸入法、學習網站等非 AI 資源，見 [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi)。本清單無重複收錄。

圖例 `✅` 2026-12-28 已核實 · `⚠️` 需要留意的注意事項 · `❌` 已收錄但當前不可用 · Demo：`在線` = 可互動，`樣本` = 干焦預生成音訊，`無`。來源：`官方` = 作者所在機構釋出，`第三方` = 伊人製作。

## 目錄

- [ASR 語音辨識](#asr-語音辨識)
- [TTS 語音合成](#tts-語音合成)
- [語音對話 / Omni / Audio LLM](#語音對話--omni--audio-llm)
- [文字 LLM 佮翻譯](#文字-llm-佮翻譯)
- [資料集](#資料集)
- [評測佮工具](#評測佮工具)
- [論文](#論文)
- [相關清單](#相關清單)

## ASR 語音辨識

| 名稱 | 地區 / 口音 | 年份 | 機構 / 作者 | 權重 | Demo | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|---|
| Breeze-ASR-26（官方） | 臺灣 | 2026（HF 倉庫建立佇 2025-11-28） | 聯發創新基地（MediaTek Research）、 陽明交大 SARC | ✅ 有（Whisper-large-v2 微調） | 線上，第三方：[suko Space](https://huggingface.co/spaces/suko/whisper-taiwanese-demo)（2026-12-28 執行中） | Apache-2.0 | [模型](https://huggingface.co/MediaTek-Research/Breeze-ASR-26) · [faster-whisper 版，第三方](https://huggingface.co/paulpengtw/faster-whisper-Breeze-ASR-26) · [釋出報導](https://www.cio.com.tw/108084/) | ✅ 約 1 萬點鐘合成語音訓練。輸出華語漢字，毋是臺語正字。作者自測平均 CER 30.13%，干焦 30 條樣本（模型卡；同表對比：臺灣教育部輸入法 30.70、雅婷 32.11、Gemini 3 Flash 32.52）。 |
| MERaLiON-3-3B-ASR（官方） | 新加坡 | 2026(HF 2026-05-24) | A\*STAR I²R | ✅ 有 | 該權重無 demo；託管 API 版另有成績 | MERaLiON-3 Public Licence | [模型](https://huggingface.co/MERaLiON/MERaLiON-3-3B-ASR) | ✅ 含福建話、粵語。作者自測福建話 WER：3B 46.50、託管 API 36.43（作者的 locked 測試套件，3 個福建話測試集，含 `taiwan_tongues_hokkien_test`）。仝一張表裡 Qwen3-ASR 在遮的測試集上的 WER 為 66.17–128.21。作者自跑。 |
| Qwen3-ASR（官方） | 通用；README 佇 22 種中文方言中列出 "Minnan language" | 2026(HF 2026-01-28) | 阿里 Qwen | ✅ 有 | 未列出 | Apache-2.0（HF 後設資料） | [GitHub](https://github.com/QwenLM/Qwen3-ASR) · [部落格](https://qwen.ai/blog?id=qwen3asr) | ✅ README 列出閩南語。⚠️ MERaLiON 的第三方評測中福建話錯誤率很高（見頂懸）。 |

## TTS 語音合成

| 名稱 | 地區 / 口音 | 年份 | 機構 / 作者 | 權重 | Demo | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|---|
| MERaLiON-OmniVoice-Hokkien-TTS（官方） | 新加坡 | 2026-05(HF 2026-05-23) | A\*STAR I²R | ✅ 有 | 無 | MERaLiON-3 Public Licence | [模型](https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS) | ✅ 基於 OmniVoice，SFT + GRPO。輸入漢字（支援馬來語 / 英語藉詞）。 支援聲音克隆。模型卡未說明訓練資料來源。 |
| OmniVoice-Taigi-SuiSiann（第三方） | 臺灣 | 2026(HF 2026-11-23) | ga642381（社群） | ✅ 有 | 樣本（模型倉庫內底） | CC-BY-SA-4.0 | [模型](https://huggingface.co/ga642381/OmniVoice-Taigi-SuiSiann) | ✅ 用 SuíSiann 單人語料（王秀容女士錄製）微調 OmniVoice。支援臺羅輸入。是 LFM3-Omni-2B-Taigi 合成語料的教師模型。 |
| Paradee-Hokkien（第三方） | 新加坡 | 2026(HF 2026-12-14) | sivasub987 | ✅ 有（約 790 萬參數，8.1 MB int8 ONNX，CPU 即可） | 無 | CC-BY-NC-4.0 | [模型](https://huggingface.co/sivasub987/paradee-hokkien-tts) | ✅ 由 MERaLiON-OmniVoice-Hokkien-TTS 蒸餾而來。模型卡有 125 句 CER 基準，由 MERaLiON-3-3B-ASR 評判（作者自測）。 |
| Kuih TTS Yiklung Hokkien 1MB（第三方） | 新加坡、馬來西亞 | 2026(HF 2026-12-23) | Suarify | ✅ 有（ONNX 聲音 986,248 位元組；詞典另外加 10.53 MB） | 樣本（倉庫內底） | 權重佮執行時 Apache-2.0；上游元件保留各自許可證（模型卡所述） | [v0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1) · [fast-0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1) | ✅ 原始聲音流程用過 MERaLiON 的 TTS，其許可證對上游生效。部分元件限非商用；商用前請讀模型卡。 |

## 語音對話 / Omni / Audio LLM

| 名稱 | 地區 / 口音 | 年份 | 機構 / 作者 | 權重 | Demo | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|---|
| Myna-Hokkien（官方） | 新加坡 | 2026（建立 2026-07-21，更新 2026-08-11） | SUTD iNLP Lab | ✅ 有 | 專案頁 | Apache-2.0 | [模型](https://huggingface.co/iNLP-Lab/Myna-Hokkien) · [專案頁](https://inlp-lab.github.io/Myna-Hokkien/) | ✅ 端到端語音對話，基於 Qwen3-Omni 架構，嘛支援文字輸入輸出。模型卡稱此前無開源抑是閉源 omni 模型原生支援福建話。 |
| LFM3-Omni-2B-Taigi（第三方；底座 Liquid AI） | 臺灣 | 2026（HF 建立 2026-12-18） | justin0711（社群） | ✅ 有（另有 [GGUF](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi-GGUF)） | 樣本（倉庫內音訊）； 模型卡提到 Colab | LFM Open License 1.0(`lfm1.0`) | [模型](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi) | ✅ 臺語 ASR + TTS。作者自測：真人 ASR 平均 CER 0.2945（200 句留出集，52 位說話人）；TTS 音節錯誤率約 0.28，由 Ryanjelly/gua-hang-taigi-asr 打分。訓練資料：真人 ASR 20,107 句（14.78 小時，來自 Taiwan-Tongues-ASR-CE，經過濾）、長句 TTS 14,557 句（23.39 小時）另外加 2,000 句短句，均為合成。資料來源見[資料集](#資料集)。 |
| Meta 福建話語音翻譯（官方） | 臺灣 | 2022 | Meta AI | — | ❌ HF Space 在 2026-12-28 狀態為 `RUNTIME_ERROR` | CC-BY-NC-4.0(Space) | [論文](https://arxiv.org/abs/2211.06474) · [部落格](https://ai.meta.com/blog/ai-translation-hokkien/) · [Space](https://huggingface.co/spaces/facebook/Hokkien_Translation) | ✅ 論文佮部落格會當開啟。福建話↔英語語音翻譯。Demo 已經掛。 |

## 文字 LLM 佮翻譯

| 名稱 | 地區 | 年份 | 機構 / 作者 | 權重 | Demo | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|---|
| SARC-Taigi-LLM 27B / 12B（官方） | 臺灣 | 2026(HF 2026-03-31 / 04-05) | 陽明交大語音 AI 研究中心 | ✅ Gemma-3 之上的 QLoRA adapter（另外有 GGUF） | 無 | Gemma 使用條款 | [GitHub](https://github.com/taigikeyboard/SARC-Taigi-LLM) · [27b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-27b) · [12b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-12b) | ✅ 用 IMA Taiwan Tongues 臺語資料集訓練。GRPO 階段寫的是"計劃中"。adapter 需要 Gemma 底座。 |
| Taigi-Llama-2（第三方） | 臺灣 | 2024（翻譯版 HF 2024-05-13） | lbh0830 / Bohanlu | ✅ 有（基座、對話、翻譯） | 無 | 倉庫 MIT；Translator-7B 為 CC-BY-NC-SA-4.0 | [GitHub](https://github.com/lbh0830/TW-Hokkien-LLM) · [Translator-7B](https://huggingface.co/Bohanlu/Taigi-Llama-2-Translator-7B) | ✅ 較早的工作，非 2026。 |

新加坡、福建口音的專門文字 LLM 無揣著；我無做窮盡搜揣。

## 資料集

| 名稱 | 內容 | 地區 | 年份 | 得著 | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE(hokkien-sample) | 臺語真人語音，來自 Mozilla Common Voice | 臺灣 | 2025-10 | ✅ 開放（tar 分片） | CC0-1.0 | [資料集](https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample) | ✅ 模型卡禁止試圖識別講話人身份。 |
| tw-hokkien-seed-text（第三方） | 約 300 萬條合成全漢字閩南語句 | 臺灣 | 2026-03 | 受限（需人工批准） | CC-BY-4.0 | [資料集](https://huggingface.co/datasets/lianghsun/tw-hokkien-seed-text) | ✅ 後設資料已經核對。 |
| Southeast Asian Hokkien TTS | 單人錄音棚 2 小時 | 新加坡 / 馬來西亞 | 2026-08-24 | 付費：$8,400 | MDC-DLA-1.0 | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmt7ly2jb002mns07yuplkfbk) | ✅ 頁面標有價數佮許可證。 |

## 評測佮工具

| 名稱 | 地區 | 年份 | 機構 / 作者 | 權重 | 許可證 | 連結 | 備註 |
|---|---|---|---|---|---|---|---|
| Gua-hang Taigi ASR（第三方） | 臺灣 | 2026(HF 2026-11-25) | Ryanjelly | ✅ 有（adapter） | adapter Apache-2.0；程式碼 MIT | [模型](https://huggingface.co/Ryanjelly/gua-hang-taigi-asr) | ✅ 獨立的音節錯誤率（SER）打分器佮臺語 TTS 測試句。LFM3-Omni-2B-Taigi 用伊給音訊打分佮過濾。 |
| Gua-hang Taigi TTS（第三方） | 臺灣 | 2026(HF 2026-11-25) | Ryanjelly | ✅ 有 | CC-BY-SA-4.0；程式碼 MIT | [模型](https://huggingface.co/Ryanjelly/gua-hang-taigi-tts) | ✅ 臺羅 G2P 詞庫佮 TTS。素材來自 ChhoeTaigi 表佮 Common Voice nan-tw 句仔（CC0）； 上游 Suí-siann 文字干焦允准用佇語音合成（據其模型卡）。 |

## 論文

| 標題 | 年份 | 連結 | 核實 |
|---|---|---|---|
| Breeze Taigi：Benchmarks and Models for Taiwanese Hokkien Speech Recognition and Synthesis | 2026-02 | [arXiv:2603.19259](https://arxiv.org/abs/2603.19259) | ✅ 標題 / 日期 |
| WenetSpeech-Min：A Large-Scale Minnan Speech Corpus with Dual Transcriptions for Dialectal Speech Processing | 2026-09 | [arXiv:2609.36834](https://arxiv.org/abs/2609.36834) | ✅ |
| TaigiSpeech：A Low-Resource Real-World Speech Intent Dataset and Preliminary Results with Scalable Data Mining In-the-Wild | 2026-03 | [arXiv:2603.21478](https://arxiv.org/abs/2603.21478) | ✅ |
| TG-ASR：Translation-Guided Learning with Parallel Gated Cross Attention for Low-Resource ASR | 2026-02 | [arXiv:2602.22039](https://arxiv.org/abs/2602.22039) | ✅ |
| T-SANDHI：Tone Sandhi-aware Adaptive Network with Decoupled Hybrid Injection for Low-resource Taiwanese Hokkien ASR | 2026-09 | [arXiv:2609.18194](https://arxiv.org/abs/2609.18194) | ✅ |
| Lightweight Structured Chain-of-Thought Learning for Low-Resource Taiwanese Hokkien ASR | 2026-12 | [arXiv:2612.10578](https://arxiv.org/abs/2612.10578) | ✅ |
| Anchoring Speech with Semantics：A Multimodal Adapter Mechanism for ASR in Low-Resource Languages(SAMA-ASR) | 2026-08 | [arXiv:2608.29239](https://arxiv.org/abs/2608.29239) | ✅ |
| CLiFT-ASR：A Cross-Lingual Fine-Tuning Framework for Low-Resource Taiwanese Hokkien Speech Recognition | 2025-11 | [arXiv:2511.06860](https://arxiv.org/abs/2511.06860) | ✅ |
| Fantastic Taiwanese Hokkien Corpora and Where to Find Them：Bootstrapping Low-Resource Speech and Text via Off-the-Shelf LLMs and TTS(ROCLING 2026) | 2026 | [ACL Anthology](https://aclanthology.org/2026.rocling-main.10/) · [程式碼佮 demo（MIT）](https://github.com/GuoYuKai-SaMuEl/taigi-speech) | ✅ |
| Speech-to-Speech Translation For A Real-world Unwritten Language(Meta) | 2022-11 | [arXiv:2211.06474](https://arxiv.org/abs/2211.06474) | ✅ |

## 相關清單

- [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi)：詞典、輸入法、學習網站、聖經音訊，佮本清單互補。

## 參與貢獻

見 [CONTRIBUTING.md](CONTRIBUTING.md)。歡迎指出錯誤佮失效連結。

## 許可證

[CC0 1.0](LICENSE)。清單裡的資源保留各自的許可證。

# awesome-hokkien

> **Make Hokkien Great Again.**

[English](README.md) · [简体中文](README.zh-CN.md) · [閩南語](README.nan.md)(机器翻译,未校对)

**闽南语 / 福建话 / Hokkien / Taigi / Minnan 的 AI 资源清单**:语音识别(ASR)、语音合成(TTS)、语音对话 / Omni / Audio LLM、文字 LLM 与翻译、数据集、评测、论文。范围:只收闽南语 / 台语 / Minnan,不限地区(台湾、新加坡、福建、马来西亚等)。

- **只放链接。** 仓库里没有任何第三方权重、音频或数据。
- **2026-12-28 逐条核实。** 每条都实际打开检查过(是否存在、有无文件、许可证、日期)。只收已核实的条目;没有明确许可证的不收。
- **性能数字注明来源。** 不同测试集的分数不能互相比较,也不要拿来排名。
- 词典、输入法、学习网站等非 AI 资源,见 [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi)。本清单不重复收录。

**图例** — `✅` 2026-12-28 已核实 · `⚠️` 需要留意的注意事项 · `❌` 已收录但当前不可用 · **Demo**:`在线` = 可交互,`样本` = 仅预生成音频,`无`。**来源**:`官方` = 作者所在机构发布,`第三方` = 他人制作。

## 目录

- [ASR 语音识别](#asr-语音识别)
- [TTS 语音合成](#tts-语音合成)
- [语音对话 / Omni / Audio LLM](#语音对话--omni--audio-llm)
- [文字 LLM 与翻译](#文字-llm-与翻译)
- [数据集](#数据集)
- [评测与工具](#评测与工具)
- [论文](#论文)
- [相关清单](#相关清单)

## ASR 语音识别

| 名称 | 地区 / 口音 | 年份 | 机构 / 作者 | 权重 | Demo | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|---|
| Breeze-ASR-26(官方) | 台湾 | 2026(HF 仓库创建于 2025-11-28) | 联发创新基地(MediaTek Research)、阳明交大 SARC | ✅ 有(Whisper-large-v2 微调) | 在线,第三方:[suko Space](https://huggingface.co/spaces/suko/whisper-taiwanese-demo)(2026-12-28 运行中) | Apache-2.0 | [模型](https://huggingface.co/MediaTek-Research/Breeze-ASR-26) · [faster-whisper 版,第三方](https://huggingface.co/paulpengtw/faster-whisper-Breeze-ASR-26) · [发布报道](https://www.cio.com.tw/108084/) | ✅ 约 1 万小时**合成**语音训练。输出**华语汉字**,不是台语正字。作者自测平均 CER 30.13%,仅 **30 条**样本(模型卡;同表对比:台湾教育部输入法 30.70、雅婷 32.11、Gemini 3 Flash 32.52)。 |
| MERaLiON-3-3B-ASR(官方) | 新加坡 | 2026(HF 2026-05-24) | A\*STAR I²R | ✅ 有 | 该权重无 demo;托管 API 版另有成绩 | MERaLiON-3 Public Licence | [模型](https://huggingface.co/MERaLiON/MERaLiON-3-3B-ASR) | ✅ 含福建话、粤语。作者自测福建话 WER:3B 46.50、托管 API 36.43(作者的 locked 测试套件,3 个福建话测试集,含 `taiwan_tongues_hokkien_test`)。同一张表里 Qwen3-ASR 在这些测试集上的 WER 为 66.17–128.21。作者自跑。 |
| Qwen3-ASR(官方) | 通用;README 在 22 种中文方言中列出 "Minnan language" | 2026(HF 2026-01-28) | 阿里 Qwen | ✅ 有 | 未列出 | Apache-2.0(HF 元数据) | [GitHub](https://github.com/QwenLM/Qwen3-ASR) · [博客](https://qwen.ai/blog?id=qwen3asr) | ✅ README 列出闽南语。⚠️ MERaLiON 的第三方评测中福建话错误率很高(见上)。 |

## TTS 语音合成

| 名称 | 地区 / 口音 | 年份 | 机构 / 作者 | 权重 | Demo | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|---|
| MERaLiON-OmniVoice-Hokkien-TTS(官方) | 新加坡 | 2026-05(HF 2026-05-23) | A\*STAR I²R | ✅ 有 | 无 | MERaLiON-3 Public Licence | [模型](https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS) | ✅ 基于 OmniVoice,SFT + GRPO。输入汉字(支持马来语/英语借词)。支持声音克隆。模型卡未说明训练数据来源。 |
| OmniVoice-Taigi-SuiSiann(第三方) | 台湾 | 2026(HF 2026-11-23) | ga642381(社区) | ✅ 有 | 样本(模型仓库内) | CC-BY-SA-4.0 | [模型](https://huggingface.co/ga642381/OmniVoice-Taigi-SuiSiann) | ✅ 用 SuíSiann 单人语料(王秀容女士录制)微调 OmniVoice。支持台罗输入。是 LFM3-Omni-2B-Taigi 合成语料的教师模型。 |
| Paradee-Hokkien(第三方) | 新加坡 | 2026(HF 2026-12-14) | sivasub987 | ✅ 有(约 790 万参数,8.1 MB int8 ONNX,CPU 即可) | 无 | CC-BY-NC-4.0 | [模型](https://huggingface.co/sivasub987/paradee-hokkien-tts) | ✅ 由 MERaLiON-OmniVoice-Hokkien-TTS 蒸馏而来。模型卡有 125 句 CER 基准,由 MERaLiON-3-3B-ASR 评判(作者自测)。 |
| Kuih TTS Yiklung Hokkien 1MB(第三方) | 新加坡、马来西亚 | 2026(HF 2026-12-23) | Suarify | ✅ 有(ONNX 声音 986,248 字节;词典另加 10.53 MB) | 样本(仓库内) | 权重与运行时 Apache-2.0;上游组件保留各自许可证(模型卡所述) | [v0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1) · [fast-0.1](https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1) | ✅ 原始声音流程用过 MERaLiON 的 TTS,其许可证对上游生效。部分组件限非商用;商用前请读模型卡。 |

## 语音对话 / Omni / Audio LLM

| 名称 | 地区 / 口音 | 年份 | 机构 / 作者 | 权重 | Demo | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|---|
| Myna-Hokkien(官方) | 新加坡 | 2026(HF 创建 2026-07-21,更新 2026-08-11) | SUTD iNLP Lab | ✅ 有 | 项目页 | Apache-2.0 | [模型](https://huggingface.co/iNLP-Lab/Myna-Hokkien) · [项目页](https://inlp-lab.github.io/Myna-Hokkien/) | ✅ 端到端语音对话,基于 Qwen3-Omni 架构,也支持文字输入输出。模型卡称此前没有开源或闭源 omni 模型原生支持福建话。 |
| LFM3-Omni-2B-Taigi(第三方;底座 Liquid AI) | 台湾 | 2026(HF 创建 2026-12-18) | justin0711(社区) | ✅ 有(另有 [GGUF](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi-GGUF)) | 样本(仓库内音频);模型卡提到 Colab | LFM Open License 1.0(`lfm1.0`) | [模型](https://huggingface.co/justin0711/LFM3-Omni-2B-Taigi) | ✅ 台语 ASR + TTS。作者自测:真人 ASR 平均 CER 0.2945(200 句留出集,52 位说话人);TTS 音节错误率约 0.28,由 Ryanjelly/gua-hang-taigi-asr 打分。训练数据:真人 ASR 20,107 句(14.78 小时,来自 Taiwan-Tongues-ASR-CE,经过滤)、长句 TTS 14,557 句(23.39 小时)另加 2,000 句短句,均为合成。数据来源见[数据集](#数据集)。 |
| Meta 福建话语音翻译(官方) | 台湾 | 2022 | Meta AI | — | ❌ HF Space 在 2026-12-28 状态为 `RUNTIME_ERROR` | CC-BY-NC-4.0(Space) | [论文](https://arxiv.org/abs/2211.06474) · [博客](https://ai.meta.com/blog/ai-translation-hokkien/) · [Space](https://huggingface.co/spaces/facebook/Hokkien_Translation) | ✅ 论文和博客可打开。福建话↔英语语音翻译。Demo 已挂。 |

## 文字 LLM 与翻译

| 名称 | 地区 | 年份 | 机构 / 作者 | 权重 | Demo | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|---|
| SARC-Taigi-LLM 27B / 12B(官方) | 台湾 | 2026(HF 2026-03-31 / 04-05) | 阳明交大语音 AI 研究中心 | ✅ Gemma-3 之上的 QLoRA adapter(另有 GGUF) | 无 | Gemma 使用条款 | [GitHub](https://github.com/taigikeyboard/SARC-Taigi-LLM) · [27b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-27b) · [12b](https://huggingface.co/Speech-AI-Research-Center/SARC-Taigi-LLM-12b) | ✅ 用 IMA Taiwan Tongues 台语数据集训练。GRPO 阶段写的是"计划中"。adapter 需要 Gemma 底座。 |
| Taigi-Llama-2(第三方) | 台湾 | 2024(翻译版 HF 2024-05-13) | lbh0830 / Bohanlu | ✅ 有(基座、对话、翻译) | 无 | 仓库 MIT;Translator-7B 为 CC-BY-NC-SA-4.0 | [GitHub](https://github.com/lbh0830/TW-Hokkien-LLM) · [Translator-7B](https://huggingface.co/Bohanlu/Taigi-Llama-2-Translator-7B) | ✅ 较早的工作,非 2026。 |

新加坡、福建口音的专门文字 LLM 没有找到;我没有做穷尽搜索。

## 数据集

| 名称 | 内容 | 地区 | 年份 | 获取 | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE(hokkien-sample) | 台语真人语音,来自 Mozilla Common Voice | 台湾 | 2025-10 | ✅ 开放(tar 分片) | CC0-1.0 | [数据集](https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample) | ✅ 模型卡禁止试图识别说话人身份。 |
| tw-hokkien-seed-text(第三方) | 约 300 万条合成全汉字闽南语句子 | 台湾 | 2026-03 | 受限(需人工批准) | CC-BY-4.0 | [数据集](https://huggingface.co/datasets/lianghsun/tw-hokkien-seed-text) | ✅ 元数据已核对。 |
| Southeast Asian Hokkien TTS | 单人录音棚 2 小时 | 新加坡 / 马来西亚 | 2026-08-24 | **付费**:$8,400 | MDC-DLA-1.0 | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmt7ly2jb002mns07yuplkfbk) | ✅ 页面标有价格和许可证。 |

## 评测与工具

| 名称 | 地区 | 年份 | 机构 / 作者 | 权重 | 许可证 | 链接 | 备注 |
|---|---|---|---|---|---|---|---|
| Gua-hang Taigi ASR(第三方) | 台湾 | 2026(HF 2026-11-25) | Ryanjelly | ✅ 有(adapter) | adapter Apache-2.0;代码 MIT | [模型](https://huggingface.co/Ryanjelly/gua-hang-taigi-asr) | ✅ 独立的音节错误率(SER)打分器与台语 TTS 测试句。LFM3-Omni-2B-Taigi 用它给音频打分和过滤。 |
| Gua-hang Taigi TTS(第三方) | 台湾 | 2026(HF 2026-11-25) | Ryanjelly | ✅ 有 | CC-BY-SA-4.0;代码 MIT | [模型](https://huggingface.co/Ryanjelly/gua-hang-taigi-tts) | ✅ 台罗 G2P 词库与 TTS。素材来自 ChhoeTaigi 表和 Common Voice nan-tw 句子(CC0);上游 Suí-siann 文本仅许可用于语音合成(据其模型卡)。 |

## 论文

| 标题 | 年份 | 链接 | 核实 |
|---|---|---|---|
| Breeze Taigi: Benchmarks and Models for Taiwanese Hokkien Speech Recognition and Synthesis | 2026-02 | [arXiv:2603.19259](https://arxiv.org/abs/2603.19259) | ✅ 标题/日期 |
| WenetSpeech-Min: A Large-Scale Minnan Speech Corpus with Dual Transcriptions for Dialectal Speech Processing | 2026-09 | [arXiv:2609.36834](https://arxiv.org/abs/2609.36834) | ✅ |
| TaigiSpeech: A Low-Resource Real-World Speech Intent Dataset and Preliminary Results with Scalable Data Mining In-the-Wild | 2026-03 | [arXiv:2603.21478](https://arxiv.org/abs/2603.21478) | ✅ |
| TG-ASR: Translation-Guided Learning with Parallel Gated Cross Attention for Low-Resource ASR | 2026-02 | [arXiv:2602.22039](https://arxiv.org/abs/2602.22039) | ✅ |
| T-SANDHI: Tone Sandhi-aware Adaptive Network with Decoupled Hybrid Injection for Low-resource Taiwanese Hokkien ASR | 2026-09 | [arXiv:2609.18194](https://arxiv.org/abs/2609.18194) | ✅ |
| Lightweight Structured Chain-of-Thought Learning for Low-Resource Taiwanese Hokkien ASR | 2026-12 | [arXiv:2612.10578](https://arxiv.org/abs/2612.10578) | ✅ |
| Anchoring Speech with Semantics: A Multimodal Adapter Mechanism for ASR in Low-Resource Languages(SAMA-ASR) | 2026-08 | [arXiv:2608.29239](https://arxiv.org/abs/2608.29239) | ✅ |
| CLiFT-ASR: A Cross-Lingual Fine-Tuning Framework for Low-Resource Taiwanese Hokkien Speech Recognition | 2025-11 | [arXiv:2511.06860](https://arxiv.org/abs/2511.06860) | ✅ |
| Fantastic Taiwanese Hokkien Corpora and Where to Find Them: Bootstrapping Low-Resource Speech and Text via Off-the-Shelf LLMs and TTS(ROCLING 2026) | 2026 | [ACL Anthology](https://aclanthology.org/2026.rocling-main.10/) · [代码与 demo(MIT)](https://github.com/GuoYuKai-SaMuEl/taigi-speech) | ✅ |
| Speech-to-Speech Translation For A Real-world Unwritten Language(Meta) | 2022-11 | [arXiv:2211.06474](https://arxiv.org/abs/2211.06474) | ✅ |

## 相关清单

- [jhuangtw/awesome-taigi](https://github.com/jhuangtw/awesome-taigi):词典、输入法、学习网站、圣经音频,与本清单互补。

## 参与贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。欢迎指出错误和失效链接。

## 许可证

[CC0 1.0](LICENSE)。清单里的资源保留各自的许可证。

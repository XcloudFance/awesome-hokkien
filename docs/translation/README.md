# README.nan.md translation record

- Source: `README.zh-CN.md` (Simplified Chinese), converted to Taiwan Traditional with OpenCC `s2twp`.
- Model: SARC-Taigi-LLM-12b (QLoRA adapter) on `unsloth/gemma-3-12b-it-bnb-4bit`, greedy decoding.
- Hardware: NVIDIA GeForce RTX 5080 16 GB; Python 3.14, PyTorch 2.11.0+cu128, transformers 5.27.1, peft 0.22.0, bitsandbytes 0.51.0.
- Date: 2026-12-28.
- Run result: 128 segments, 128 passed validation on the first attempt, 0 fell back to Mandarin.
- Post-processing after the model run (by hand/script, not by the model): table-of-contents anchors regenerated from the translated headings; stray spaces and mixed full/half-width punctuation normalised; a few mis-placed brackets and one corrupted price (`$8,400`) repaired; `引數` replaced by `參數`; header note added.
- Not reviewed by a native speaker.

`translate_nan.py` expects the Chinese README at `~/hokkien-test/README.zh-CN.md` and the model files already in the Hugging Face cache; adjust paths before reuse.

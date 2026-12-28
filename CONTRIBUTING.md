# Contributing / 参与贡献

Make Hokkien Great Again. PRs and issues are welcome. 欢迎 PR 和 issue。

## Scope / 收录范围

AI resources for Hokkien / Taigi / Minnan only, from any region (Taiwan, Singapore, Fujian, Malaysia, …): ASR, TTS, spoken-dialogue / omni models, text LLMs and translation, datasets, benchmarks, papers.

Not here: dictionaries, input methods, learning sites. Send those to [awesome-taigi](https://github.com/jhuangtw/awesome-taigi).

只收闽南语 / 台语 / Minnan 相关的 AI 资源,不限地区。词典、输入法、学习网站请投给 awesome-taigi。

## Inclusion criteria / 收录标准

1. **It exists and you opened it.** The link works; model/dataset pages actually contain files (weights, data), or the entry says they do not.
2. **It says Hokkien.** Hokkien / Taigi / Minnan must be a stated target or a measured result, not only a rumour. A general multilingual model is fine if its own docs or an independent evaluation covers Hokkien. Say which.
3. **A license is stated** on the repo, card or page. No stated license, no entry.
4. **Links only.** Do not upload third-party weights, audio or data to this repo.
5. **No invented facts.** If you could not check something, leave it out of the entry. If you cannot verify the resource itself, do not submit it.

## Rules for numbers / 数字的规矩

- Give the source and the **test set**, and say whether it is author-run.
- Never put scores from different test sets in a ranking or a single comparison column.
- 注明来源和测试集,标明是否作者自测;不同测试集的分数不要放在一起排名。

## Distinctions to keep / 需要区分

- `live` interactive demo vs `samples` pre-generated audio.
- `official` (released by the authors' org) vs `3rd` (third party).
- A repo that exists vs a repo that has files.

## Entry template / 条目模板

Add one table row in the right section of **both** `README.md` and `README.zh-CN.md`.

```markdown
| Name (official / 3rd) | Region / accent | Year | Org / author | Weights or data | Demo (live / samples / none) | License | [link](https://…) | ✅/⚠️/❌ what you verified, caveats, self-reported numbers with test set |
```

Fields:

| Field | Meaning |
|---|---|
| Name | As the authors name it. Add `(official)` or `(3rd)`. |
| Region / accent | Taiwan, Singapore, Fujian, Penang, … or `general`. |
| Year | Release year; add the exact date if you checked HF `createdAt` or the paper date. |
| Org / author | Institution or account. |
| Weights / data | Yes / no / gated / paid; for datasets, size and whether files exist. |
| Demo | `live` (say where), `samples`, or `none`. Note if the demo is down. |
| License | As written on the repo or card. Required. |
| Links | Model, paper, demo, one per role. |
| Notes | What you checked, on what date, plus caveats. |

## Checking a Hugging Face repo quickly

```bash
curl -s https://huggingface.co/api/models/ORG/NAME | python3 -m json.tool | head -40
# datasets: /api/datasets/ORG/NAME   spaces: /api/spaces/ORG/NAME
```

Look at `createdAt`, `cardData.license`, `siblings` (are there weight or data files?), `gated`, and for Spaces `runtime.stage`.

## Pull requests

- One resource per PR is easiest to review.
- Update both language files. `README.nan.md` (閩南語) is a machine translation of `README.zh-CN.md` (see its header). Do not edit it by hand to add entries; add the row to `README.md` and `README.zh-CN.md`, and the maintainer will regenerate it. Proofreading fixes to wording are welcome.
- If you find a dead link, open an issue or fix the row with the date you checked.

## License

By contributing you agree your contribution is released under [CC0 1.0](LICENSE).

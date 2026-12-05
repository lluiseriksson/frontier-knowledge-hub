# Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs: Constructive Lean 4 Universal Multi-Token Decode Reduction proving predicting `2 <= k` audio tokens per forward step across `1 <= s` chunks strictly slashes decode steps `s < k * s` with exact saved forward passes `(k - 1) * s`

- **Original Paper:** Haoning Xu, Zhaoqing Li, Shuang Liu, Huimeng Wang, Youjun Chen, Wenqian Cui, Jiajun Deng, Tianzi Wang, Wang Geng, Xiang Wen, Xunying Liu, [arXiv:2612.06192](https://arxiv.org/abs/2612.06192)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ebd1cfc9139fa973`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mask_mtp_speech.py`](src/verify_mask_mtp_speech.py), [`lean/MaskMtpSpeech.lean`](lean/MaskMtpSpeech.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoning Xu, Zhaoqing Li, Shuang Liu, Huimeng Wang, Youjun Chen, Wenqian Cui, Jiajun Deng, Tianzi Wang, Wang Geng, Xiang Wen, Xunying Liu ([arXiv:2612.06192](https://arxiv.org/abs/2612.06192), *Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs*) study Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs.

## Our Verified Contribution

1. **Universal Multi-Token Decode Reduction proving predicting `2 <= k` audio tokens per forward step across `1 <= s` chunks strictly slashes decode steps `s < k * s` with exact saved forward passes `(k - 1) * s` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mask-Driven Multi-Token Speech-LLM Decode-Step Speedup Law) (Python `0/0/0`, `ebd1cfc9139fa973`):** exact-Q/integer verification.

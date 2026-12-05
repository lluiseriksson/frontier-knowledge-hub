# Sweep #5834 — Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs: Constructive Lean 4 Universal Multi-Token Decode Reduction proving predicting `2 <= k` audio tokens per forward step across `1 <= s` chunks strictly slashes decode steps `s < k * s` with exact saved forward passes `(k - 1) * s` (`arXiv:2612.06192`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Haoning Xu, Zhaoqing Li, Shuang Liu, Huimeng Wang, Youjun Chen, Wenqian Cui, Jiajun Deng, Tianzi Wang, Wang Geng, Xiang Wen, Xunying Liu ([arXiv:2612.06192](https://arxiv.org/abs/2612.06192))
- **Contribution:** `contributions/2026-12-04_mask-mtp-speech-lean` (#5658)
- **Verification:** Python `0/0/0` (`ebd1cfc9139fa973`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-Token Decode Reduction proving predicting `2 <= k` audio tokens per forward step across `1 <= s` chunks strictly slashes decode steps `s < k * s` with exact saved forward passes `(k - 1) * s` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mask-Driven Multi-Token Speech-LLM Decode-Step Speedup Law) (`0/0/0`):** exact arithmetic audit (`ebd1cfc9139fa973`).

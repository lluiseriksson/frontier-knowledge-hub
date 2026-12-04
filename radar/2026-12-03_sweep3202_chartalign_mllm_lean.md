# Sweep #3202 — ChartAlign: Decoder-Free Visual Adaptation for Pictorial Chart Understanding in Large MLLMs: Constructive Lean 4 Universal decoder-free tuning savings proving updating only visual adaptation parameters (`pVis`) while freezing the MLLM decoder (`1 <= pDec`) strictly reduces trainable parameters (`pVis < pVis + pDec`) (`arXiv:2612.03124`)

- **Date (UTC):** 2026-12-04T04:51:21Z
- **Original author(s):** Jing Xu, Lutao Yan, Zhihao Shuai, Yiyun Chen, Weikai Yang ([arXiv:2612.03124](https://arxiv.org/abs/2612.03124))
- **Contribution:** `contributions/2026-12-03_chartalign-mllm-lean` (#3111)
- **Verification:** Python `0/0/0` (`e0bb13bf308af3c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal decoder-free tuning savings proving updating only visual adaptation parameters (`pVis`) while freezing the MLLM decoder (`1 <= pDec`) strictly reduces trainable parameters (`pVis < pVis + pDec`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ChartAlign Decoder-Free Visual Adaptation Parameter Footprint Dominance) (`0/0/0`):** exact arithmetic audit (`e0bb13bf308af3c6`).

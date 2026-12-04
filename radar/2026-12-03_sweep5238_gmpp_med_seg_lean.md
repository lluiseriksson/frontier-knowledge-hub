# Sweep #5238 — GMPP: Geometry-Aware Multi-Prototype Prompting for Training-Free Cross-Domain One-Shot Medical Image Segmentation: Constructive Lean 4 Universal Prototype-Prompt Conservation proving foreground organ prototypes `kFg` plus background anatomical prototypes `kBg` (`kFg + kBg = kTot`) satisfy `kFg <= kTot ∧ kTot - kFg = kBg` (`arXiv:2612.05237`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Chuang Jia, Jian Xue, Xiuyuan Zhu, Shun Mao, Zihao Huang, Meng Yang, Ke Lu ([arXiv:2612.05237](https://arxiv.org/abs/2612.05237))
- **Contribution:** `contributions/2026-12-04_gmpp-med-seg-lean` (#5074)
- **Verification:** Python `0/0/0` (`f413692da2216b8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Prototype-Prompt Conservation proving foreground organ prototypes `kFg` plus background anatomical prototypes `kBg` (`kFg + kBg = kTot`) satisfy `kFg <= kTot ∧ kTot - kFg = kBg` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GMPP Geometry-Aware Multi-Prototype Foreground-Background Conservation) (`0/0/0`):** exact arithmetic audit (`f413692da2216b8e`).

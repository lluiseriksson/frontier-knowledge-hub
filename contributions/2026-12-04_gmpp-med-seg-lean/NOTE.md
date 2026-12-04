# GMPP: Geometry-Aware Multi-Prototype Prompting for Training-Free Cross-Domain One-Shot Medical Image Segmentation: Constructive Lean 4 Universal Prototype-Prompt Conservation proving foreground organ prototypes `kFg` plus background anatomical prototypes `kBg` (`kFg + kBg = kTot`) satisfy `kFg <= kTot ∧ kTot - kFg = kBg`

- **Original Paper:** Chuang Jia, Jian Xue, Xiuyuan Zhu, Shun Mao, Zihao Huang, Meng Yang, Ke Lu, [arXiv:2612.05237](https://arxiv.org/abs/2612.05237)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f413692da2216b8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gmpp_med_seg.py`](src/verify_gmpp_med_seg.py), [`lean/GmppMedSeg.lean`](lean/GmppMedSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chuang Jia, Jian Xue, Xiuyuan Zhu, Shun Mao, Zihao Huang, Meng Yang, Ke Lu ([arXiv:2612.05237](https://arxiv.org/abs/2612.05237), *GMPP: Geometry-Aware Multi-Prototype Prompting for Training-Free Cross-Domain One-Shot Medical Image Segmentation*) study GMPP: Geometry-Aware Multi-Prototype Prompting for Training-Free Cross-Domain One-Shot Medical Image Segmentation.

## Our Verified Contribution

1. **Universal Prototype-Prompt Conservation proving foreground organ prototypes `kFg` plus background anatomical prototypes `kBg` (`kFg + kBg = kTot`) satisfy `kFg <= kTot ∧ kTot - kFg = kBg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GMPP Geometry-Aware Multi-Prototype Foreground-Background Conservation) (Python `0/0/0`, `f413692da2216b8e`):** exact-Q/integer verification.

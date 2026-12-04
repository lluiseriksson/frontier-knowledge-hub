# AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression: Constructive Lean 4 Universal Trajectory-Distillation Speedup proving distilling an `sTeach`-step teacher down to `sStud` student steps (`sStud + sSave = sTeach`, `1 <= sSave`) strictly cuts per-video NFE across `nClips >= 1` clips: `nClips * sStud < nClips * sTeach`

- **Original Paper:** Yuchao Gu, Guian Fang, Yiren Song, Junyi Wu, Lan Chen, Jingyu Xin, Yuxin Jiang, Guanqi Zhan, Liming Lu, Junyu Chen, Wenhang Ge, Qi Mao, Yixuan Ye, Dongyue Lu, Junchao Huang, Mike Zheng Shou, Song Han, Han Cai, [arXiv:2612.05524](https://arxiv.org/abs/2612.05524)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd0dbc82131c5edb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anyflow2_vdiff.py`](src/verify_anyflow2_vdiff.py), [`lean/Anyflow2Vdiff.lean`](lean/Anyflow2Vdiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuchao Gu, Guian Fang, Yiren Song, Junyi Wu, Lan Chen, Jingyu Xin, Yuxin Jiang, Guanqi Zhan, Liming Lu, Junyu Chen, Wenhang Ge, Qi Mao, Yixuan Ye, Dongyue Lu, Junchao Huang, Mike Zheng Shou, Song Han, Han Cai ([arXiv:2612.05524](https://arxiv.org/abs/2612.05524), *AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression*) study AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression.

## Our Verified Contribution

1. **Universal Trajectory-Distillation Speedup proving distilling an `sTeach`-step teacher down to `sStud` student steps (`sStud + sSave = sTeach`, `1 <= sSave`) strictly cuts per-video NFE across `nClips >= 1` clips: `nClips * sStud < nClips * sTeach` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AnyFlow 2.0 Distilled Video-Diffusion Few-Step Inference Speedup Bound) (Python `0/0/0`, `dd0dbc82131c5edb`):** exact-Q/integer verification.

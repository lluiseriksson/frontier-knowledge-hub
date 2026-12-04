# Sweep #5388 — AnyFlow 2.0: Large-Scale Video Diffusion Distillation with Distributional Trajectory Regression: Constructive Lean 4 Universal Trajectory-Distillation Speedup proving distilling an `sTeach`-step teacher down to `sStud` student steps (`sStud + sSave = sTeach`, `1 <= sSave`) strictly cuts per-video NFE across `nClips >= 1` clips: `nClips * sStud < nClips * sTeach` (`arXiv:2612.05524`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yuchao Gu, Guian Fang, Yiren Song, Junyi Wu, Lan Chen, Jingyu Xin, Yuxin Jiang, Guanqi Zhan, Liming Lu, Junyu Chen, Wenhang Ge, Qi Mao, Yixuan Ye, Dongyue Lu, Junchao Huang, Mike Zheng Shou, Song Han, Han Cai ([arXiv:2612.05524](https://arxiv.org/abs/2612.05524))
- **Contribution:** `contributions/2026-12-04_anyflow2-vdiff-lean` (#5224)
- **Verification:** Python `0/0/0` (`dd0dbc82131c5edb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Trajectory-Distillation Speedup proving distilling an `sTeach`-step teacher down to `sStud` student steps (`sStud + sSave = sTeach`, `1 <= sSave`) strictly cuts per-video NFE across `nClips >= 1` clips: `nClips * sStud < nClips * sTeach` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AnyFlow 2.0 Distilled Video-Diffusion Few-Step Inference Speedup Bound) (`0/0/0`):** exact arithmetic audit (`dd0dbc82131c5edb`).

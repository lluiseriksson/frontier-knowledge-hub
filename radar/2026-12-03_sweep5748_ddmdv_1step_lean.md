# Sweep #5748 — DDMD-V: Distilling Uniform Discrete Diffusion Models into a One-Step Video Generator: Constructive Lean 4 Universal One-Step Distillation Speedup proving collapsing a `K >= 2`-step video denoiser (`1 <= c` FLOPs/step) into a single generation pass strictly lowers cost `c < K * c` by exact saved passes `(K - 1) * c` (`arXiv:2612.06298`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Jinbin Bai, Yuanzhi Zhu, Zheng Lu, Aosong Feng, Zijian Zhou, Jason Li, Ming-Hsuan Yang ([arXiv:2612.06298](https://arxiv.org/abs/2612.06298))
- **Contribution:** `contributions/2026-12-04_ddmdv-1step-lean` (#5572)
- **Verification:** Python `0/0/0` (`273dd814ce84f3f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal One-Step Distillation Speedup proving collapsing a `K >= 2`-step video denoiser (`1 <= c` FLOPs/step) into a single generation pass strictly lowers cost `c < K * c` by exact saved passes `(K - 1) * c` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DDMD-V One-Step Discrete Video Diffusion Distillation Speedup Bound) (`0/0/0`):** exact arithmetic audit (`273dd814ce84f3f3`).

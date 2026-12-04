# Sweep #3937 — Use What Helps, Ignore What Doesn't: Utility-Aware One-Step Diffusion for Reference-Based Super-Resolution: Constructive Lean 4 Universal one-step distillation speedup proving a single denoising pass (`C`) strictly beats `2 <= T` iterative diffusion passes (`C < T * C`) for every positive UNet/DiT step cost `1 <= C` (`arXiv:2612.01952`)

- **Date (UTC):** 2026-12-04T09:44:37Z
- **Original author(s):** Jiachen Jiang, Tianyu Ding, Jinxin Zhou, Huminhao Zhu, Zhao-Yang Wang, Junhua Liu ([arXiv:2612.01952](https://arxiv.org/abs/2612.01952))
- **Contribution:** `contributions/2026-12-04_util-onestep-sr-lean` (#3837)
- **Verification:** Python `0/0/0` (`c475d6526545e22b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal one-step distillation speedup proving a single denoising pass (`C`) strictly beats `2 <= T` iterative diffusion passes (`C < T * C`) for every positive UNet/DiT step cost `1 <= C` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Utility-Aware One-Step Reference Diffusion-SR Compute Dominance) (`0/0/0`):** exact arithmetic audit (`c475d6526545e22b`).

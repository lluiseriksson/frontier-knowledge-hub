# Sweep #4267 — Regularized Online Residual RL for High-Dimensional Action Chunks: Constructive Lean 4 Universal residual-action safety box proving clamping online residual delta within `[-eps, eps]` (`-eps <= d` and `d <= eps`) keeps the executed action `a + d` inside `[a - eps, a + eps]` (`arXiv:2612.01035`)

- **Date (UTC):** 2026-12-04T12:05:21Z
- **Original author(s):** Minsung Yoon, Yonghoon Dong, Seonil Son, Seongmin Lee, Jeongwon Pyo, Sung-Eui Yoon ([arXiv:2612.01035](https://arxiv.org/abs/2612.01035))
- **Contribution:** `contributions/2026-12-04_resrl-chunk-clamp-lean` (#4164)
- **Verification:** Python `0/0/0` (`5cdec4f8f1c0cb6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal residual-action safety box proving clamping online residual delta within `[-eps, eps]` (`-eps <= d` and `d <= eps`) keeps the executed action `a + d` inside `[a - eps, a + eps]` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Regularized Online Residual-RL Action-Chunk Trust-Region Envelope) (`0/0/0`):** exact arithmetic audit (`5cdec4f8f1c0cb6c`).

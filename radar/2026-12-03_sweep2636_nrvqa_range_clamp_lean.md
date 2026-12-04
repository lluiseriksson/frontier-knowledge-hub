# Sweep #2636 — Lightweight No-Reference Video Quality Assessment for Consumer Devices With Dual Heterogeneously Pre-Trained CNNs and Trainable-Range Control: Constructive Lean 4 Universal range-clamping soundness proving `clamp(lo, hi, y)` lies inside `[lo, hi]` for ALL raw predictions `y : Int` (when `lo <= hi`) and leaves in-range predictions identically unchanged (`arXiv:2612.03138`)

- **Date (UTC):** 2026-12-04T02:34:22Z
- **Original author(s):** Sungman Hong, Yujeong Sim, Jinsoo Jeong, Sojung Lee ([arXiv:2612.03138](https://arxiv.org/abs/2612.03138))
- **Contribution:** `contributions/2026-12-03_nrvqa-range-clamp-lean` (#2561)
- **Verification:** Python `0/0/0` (`e75239f3fb8007bd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal range-clamping soundness proving `clamp(lo, hi, y)` lies inside `[lo, hi]` for ALL raw predictions `y : Int` (when `lo <= hi`) and leaves in-range predictions identically unchanged (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Lightweight NR-VQA Trainable-Range Control Clamping Soundness) (`0/0/0`):** exact arithmetic audit (`e75239f3fb8007bd`).

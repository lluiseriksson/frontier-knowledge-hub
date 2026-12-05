# Sweep #6682 — AI-Q: Quadrature by Learned Reconstruction for the Material Point Method: Constructive Lean 4 Universal MPM Quadrature-Point Reduction proving replacing `mpm` particles per cell with `1 <= aiq` (`aiq < mpm`) learned quadrature points saves `mpm - aiq` evaluations with `1 ≤ mpm - aiq`, `mpm - aiq < mpm`, and `(mpm - aiq) + aiq = mpm`. (`arXiv:2611.41464`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Yupeng Jiang, Minchen Li ([arXiv:2611.41464](https://arxiv.org/abs/2611.41464))
- **Contribution:** `contributions/2026-12-04_aiq-mpm-quad-lean` (#6421)
- **Verification:** Python `0/0/0` (`9b9489158ea6971f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MPM Quadrature-Point Reduction proving replacing `mpm` particles per cell with `1 <= aiq` (`aiq < mpm`) learned quadrature points saves `mpm - aiq` evaluations with `1 ≤ mpm - aiq`, `mpm - aiq < mpm`, and `(mpm - aiq) + aiq = mpm`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AI-Q Material-Point-Method Learned-Quadrature Sample Savings Identity) (`0/0/0`):** exact arithmetic audit (`9b9489158ea6971f`).

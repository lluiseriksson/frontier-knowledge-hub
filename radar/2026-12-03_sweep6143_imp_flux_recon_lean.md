# Sweep #6143 — Implicit Time Stepping for Higher Order Flux-Reconstruction Schemes: Constructive Lean 4 Universal Implicit-Horizon Advance proving larger implicit CFL step `dtExp < dtImp` marched for `1 <= S` steps strictly advances simulated time `S * dtExp < S * dtImp` by exact `S * (dtImp - dtExp)` (`arXiv:2612.04665`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Rishit B. Modi, Mark W. Lohry, Luigi Martinelli, Freddie D. Witherden ([arXiv:2612.04665](https://arxiv.org/abs/2612.04665))
- **Contribution:** `contributions/2026-12-04_imp-flux-recon-lean` (#5930)
- **Verification:** Python `0/0/0` (`2a7b163a6d705886`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Implicit-Horizon Advance proving larger implicit CFL step `dtExp < dtImp` marched for `1 <= S` steps strictly advances simulated time `S * dtExp < S * dtImp` by exact `S * (dtImp - dtExp)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Higher-Order Flux-Reconstruction Implicit Time-Step Advantage) (`0/0/0`):** exact arithmetic audit (`2a7b163a6d705886`).

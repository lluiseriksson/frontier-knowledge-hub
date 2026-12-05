# Sweep #6799 — Physics-Informed Neural Networks with Adaptive Kernel Correction for Solving Ill-Posed Fredholm Equations: Constructive Lean 4 Universal Fredholm-Inversion Error Reduction proving adaptive kernel correction reducing PINN reconstruction error from `eRaw` to `1 <= eCorr` (`eCorr < eRaw`) eliminates `eRaw - eCorr` error with `1 ≤ eRaw - eCorr`, `eRaw - eCorr < eRaw`, and `(eRaw - eCorr) + eCorr = eRaw`. (`arXiv:2611.38198`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Vasily Yu. Kozhevnikov, Victor F. Tarasenko, Andrey V. Kozyrev et al. ([arXiv:2611.38198](https://arxiv.org/abs/2611.38198))
- **Contribution:** `contributions/2026-12-04_pinn-fred-kern-lean` (#6538)
- **Verification:** Python `0/0/0` (`bf0103dbd91f5705`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Fredholm-Inversion Error Reduction proving adaptive kernel correction reducing PINN reconstruction error from `eRaw` to `1 <= eCorr` (`eCorr < eRaw`) eliminates `eRaw - eCorr` error with `1 ≤ eRaw - eCorr`, `eRaw - eCorr < eRaw`, and `(eRaw - eCorr) + eCorr = eRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Adaptive-Kernel PINN Ill-Posed Fredholm Residual-Reduction Bound) (`0/0/0`):** exact arithmetic audit (`bf0103dbd91f5705`).

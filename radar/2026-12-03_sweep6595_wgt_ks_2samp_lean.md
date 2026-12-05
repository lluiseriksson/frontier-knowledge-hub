# Sweep #6595 — On weighted Kolmogorov-Smirnov-type tests for the two-sample problem: Constructive Lean 4 Universal Two-Sample ECDF Pointwise Gap proving quantized empirical CDF values `(f1, f2)` obey `min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2`, vanishing (identical distributions at point) iff `f1 = f2`. (`arXiv:2612.05321`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Teresa Ledwina ([arXiv:2612.05321](https://arxiv.org/abs/2612.05321))
- **Contribution:** `contributions/2026-12-04_wgt-ks-2samp-lean` (#6334)
- **Verification:** Python `0/0/0` (`1d16d9f13fbeb916`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Sample ECDF Pointwise Gap proving quantized empirical CDF values `(f1, f2)` obey `min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2`, vanishing (identical distributions at point) iff `f1 = f2`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Two-Sample Weighted Kolmogorov-Smirnov Empirical-CDF Supremum Identity) (`0/0/0`):** exact arithmetic audit (`1d16d9f13fbeb916`).

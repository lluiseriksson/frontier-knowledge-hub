# On weighted Kolmogorov-Smirnov-type tests for the two-sample problem: Constructive Lean 4 Universal Two-Sample ECDF Pointwise Gap proving quantized empirical CDF values `(f1, f2)` obey `min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2`, vanishing (identical distributions at point) iff `f1 = f2`.

- **Original Paper:** Teresa Ledwina, [arXiv:2612.05321](https://arxiv.org/abs/2612.05321)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d16d9f13fbeb916`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wgt_ks_2samp.py`](src/verify_wgt_ks_2samp.py), [`lean/WgtKs2samp.lean`](lean/WgtKs2samp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Teresa Ledwina ([arXiv:2612.05321](https://arxiv.org/abs/2612.05321), *On weighted Kolmogorov-Smirnov-type tests for the two-sample problem*) study On weighted Kolmogorov-Smirnov-type tests for the two-sample problem.

## Our Verified Contribution

1. **Universal Two-Sample ECDF Pointwise Gap proving quantized empirical CDF values `(f1, f2)` obey `min f1 f2 + Int.natAbs ((f1 : Int) - (f2 : Int)) = max f1 f2`, vanishing (identical distributions at point) iff `f1 = f2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Sample Weighted Kolmogorov-Smirnov Empirical-CDF Supremum Identity) (Python `0/0/0`, `1d16d9f13fbeb916`):** exact-Q/integer verification.

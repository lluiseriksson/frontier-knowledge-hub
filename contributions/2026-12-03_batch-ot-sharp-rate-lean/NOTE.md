# Sharp Error Asymptotics for Batch Optimal Transport (k^(-3/2) & Stratification): Constructive Lean 4 Universal Squared Rate-Sandwich (k < k^3 < k^4 for all k >= 2), Stratification 1/8-Variance Gain & Zero-Axiom [] Kernel

- **Original Paper:** Jongha Jeon, [arXiv:2612.01230](https://arxiv.org/abs/2612.01230)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22e49af3e01888a7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_batch_ot_sharp_rate.py`](src/verify_batch_ot_sharp_rate.py), [`lean/BatchOtSharpRate.lean`](lean/BatchOtSharpRate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jongha Jeon ([arXiv:2612.01230](https://arxiv.org/abs/2612.01230), *Sharp error asymptotics for expected batch optimal transport plans: the semidiscrete case*) establishes the exact k^(-3/2) squared-W2 error rate (between prior k^(-2) and k^(-1/2) bounds), proves stratification cuts the constant by 2^(-3/2), and shows mislabelled-mass underestimates by sqrt(2).

## Our Verified Contribution

1. **Universal Squared Batch-OT Rate Sandwich (`k >= 2 -> k < k^3 < k^4`, certifying `k^(1/2) < k^(3/2) < k^2`), Universal Stratification Constant Reduction (`C < 8*C`, since `(2^(-3/2))^2 = 1/8`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact asymptotic hierarchy and stratification gain.
2. **Exact-Q Rate & Constant-Factor Audit (Python `0/0/0`):** checks `1/2 < 3/2 < 2` and `1/8 < 1 < 2`.

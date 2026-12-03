# Higher-Order Nonlinear Shrinkage of Covariance & Precision Matrices: Constructive Lean 4 Universal Frobenius-Projection Pythagorean Optimality & Zero-Axiom [] Singular 4x4 Degree-0/1/2 Gain Kernel

- **Original Paper:** Taras Bodnar, Alexis Derumigny & Nestor Parolya, [arXiv:2612.04254](https://arxiv.org/abs/2612.04254)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70ffd4deefdd33fa`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonlinear_shrinkage_cov.py`](src/verify_nonlinear_shrinkage_cov.py), [`lean/NonlinearShrinkageCov.lean`](lean/NonlinearShrinkageCov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taras Bodnar, Alexis Derumigny, and Nestor Parolya ([arXiv:2612.04254](https://arxiv.org/abs/2612.04254), *Higher-order nonlinear shrinkage estimation of large-dimensional covariance and precision matrices*) optimize matrix-polynomial shrinkage estimators `sum c_k S^k` under Frobenius loss for both nonsingular and singular sample covariance matrices.

## Our Verified Contribution

1. **Universal Frobenius-Projection Pythagorean Optimality & Zero-Axiom `[]` Singular-Spectrum Degree-0 > 1 > 2 Gain Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Pythagorean optimality `||R + D||^2 = ||R||^2 + ||D||^2 >= ||R||^2` whenever `<R, D> = 0`; (b) universal Frobenius squared-norm nonnegativity `dot4 v v >= 0`; and (c) **ZERO-AXIOM `[]`** exact verification on singular `S = diag(0, 1, 3, 6)` that quadratic shrinkage beats linear (`25/9 < 139/42 < 27/4`).
2. **Exact Rational Normal-Equation (`p = 0, 1, 2`) Shrinkage & Orthogonality Audit on Singular & Full-Rank 4x4 Matrices (Python `0/0/0`):** Solves exact Gram normal equations `G c = b` for `p = 0, 1, 2`, verifying exact Pythagorean residual identity, `tr(S^k R_p) == 0`, and strict `err_2 < err_1 < err_0`.

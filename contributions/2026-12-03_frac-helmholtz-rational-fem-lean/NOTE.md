# Optimal Rational Approximation + Adaptive FEM for Fractional Helmholtz: Constructive Lean 4 Universal Two-Stage Rational-FEM Error Decomposition, Weighted Estimator Reliability & Zero-Axiom [] Kernel

- **Original Paper:** Youngho Min, Young Ju Lee, Seungil Kim, [arXiv:2612.03050](https://arxiv.org/abs/2612.03050)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f29784bb2f61a08`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_frac_helmholtz_rational_fem.py`](src/verify_frac_helmholtz_rational_fem.py), [`lean/FracHelmholtzRationalFem.lean`](lean/FracHelmholtzRationalFem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youngho Min, Young Ju Lee, and Seungil Kim ([arXiv:2612.03050](https://arxiv.org/abs/2612.03050), *Optimal rational approximation with anisotropic adaptive finite elements for the spectral fractional Helmholtz equation*) combine exponentially convergent rational approximation with parameter-robust anisotropic adaptive FEM a posteriori estimators.

## Our Verified Contribution

1. **Universal Two-Stage Rational-FEM Total-Error Triangle Decomposition (`|u - uRh| <= |u - uR| + |uR - uRh|`), Weighted Estimator Reliability Additivity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact two-stage error aggregation.
2. **Exact-Q Two-Stage Fractional-Helmholtz Error (`1/12 <= 2/15 + 1/20`) Audit (Python `0/0/0`):** certifies exact rational error bounds.

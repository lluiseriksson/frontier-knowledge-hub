# Uniqueness in Passive Imaging from Two-Surface Covariance Measurements: Constructive Lean 4 Universal Cross-Covariance PSD Form, Lagrange Coherence Bound |C(x,y)|^2 <= C(x,x)C(y,y) & Zero-Axiom [] Two-Surface Invertibility Kernel

- **Original Paper:** Bjoern Mueller, Thorsten Hohage, [arXiv:2612.04202](https://arxiv.org/abs/2612.04202)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ac743e0c47cf63f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_passive_imaging_covariance_uniqueness.py`](src/verify_passive_imaging_covariance_uniqueness.py), [`lean/PassiveImagingCovarianceUniqueness.lean`](lean/PassiveImagingCovarianceUniqueness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bjoern Mueller and Thorsten Hohage ([arXiv:2612.04202](https://arxiv.org/abs/2612.04202), *Uniqueness in Passive Imaging from Two-Surface Covariance Measurements*) prove unique potential recovery in time-harmonic passive imaging from cross-covariance measurements on two distinct hypersurfaces.

## Our Verified Contribution

1. **Universal Passive-Imaging Covariance PSD Quadratic Form `v^T C v >= 0`, Universal Lagrange Cross-Coherence Bound `(a1^2+a2^2)(b1^2+b2^2) - (a1 b1 + a2 b2)^2 = (a1 b2 - a2 b1)^2 >= 0` & Zero-Axiom `[]` Two-Surface Invertibility Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively covariance positive-semidefiniteness and Cauchy-Schwarz coherence.
2. **Two-Surface Green-Matrix Cross-Covariance `C_12 = G_1 diag(s) G_2^T` Exact Source Inversion & Lagrange Determinant Audit (Python `0/0/0`):** certifies exact unique source recovery `diag(s) = G_1^{-1} C_12 (G_2^T)^{-1}`.

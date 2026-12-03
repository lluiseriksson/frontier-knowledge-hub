# Minimax Order Estimation of Separated Gaussian Location Mixtures: Constructive Lean 4 Universal 4th-Cumulant Order-Identifiability Law kappa_4 = -2*mu^4 <= 0, Hankel Positivity & Zero-Axiom [] 6th-Cumulant Kernel

- **Original Paper:** Elisabeth Gassiat, Zacharie Naulet, [arXiv:2612.04129](https://arxiv.org/abs/2612.04129)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a66183530d762ad`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gaussian_mixture_order_moments.py`](src/verify_gaussian_mixture_order_moments.py), [`lean/GaussianMixtureOrderMoments.lean`](lean/GaussianMixtureOrderMoments.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elisabeth Gassiat and Zacharie Naulet ([arXiv:2612.04129](https://arxiv.org/abs/2612.04129), *Minimax estimation of the order of separated Gaussian location mixtures*) establish minimax rates for estimating the number of components in separated Gaussian location mixtures.

## Our Verified Contribution

1. **Universal 2-Component Gaussian-Mixture 4th-Cumulant Identifiability `kappa_4 = m_4 - 3 m_2^2 = -2 v^2 <= 0`, Universal Hankel Moment-Matrix Positivity `m_4 - m_2^2 = 2 + 4v >= 2` & Zero-Axiom `[]` 6th-Cumulant Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that excess kurtosis strictly separates `K = 2` from `K = 1` (`kappa_4 = 0 <-> v = 0`).
2. **15-Separation 2-Component (`kappa_4 = -2 mu^4, kappa_6 = 16 mu^6`), Hankel Determinant & 3-Component Separation Audit (Python `0/0/0`):** verifies exact moment-cumulant separation between `K = 1, 2, 3`.

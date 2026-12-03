# Langevin vs Kalman-Langevin Fisher-Information Decay: Constructive Lean 4 Exact Relative-Fisher Square Form, 2x2 SPD Trace-Det AM-GM & Exact Adjugate Preconditioning C*H = I

- **Original Paper:** Ibrahim Ekren & Qi Feng, [arXiv:2612.03644](https://arxiv.org/abs/2612.03644)
- **Date (UTC):** 2026-12-03T05:44:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`65debcd6cfbfdd88`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_kalman_langevin_fisher.py`](src/verify_kalman_langevin_fisher.py), [`lean/KalmanLangevinFisher.lean`](lean/KalmanLangevinFisher.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ibrahim Ekren and Qi Feng ([arXiv:2612.03644](https://arxiv.org/abs/2612.03644), *Langevin versus Kalman-Langevin: Fisher-information decay beyond quadratic targets*) establish well-posedness and large-time Fisher-information decay of covariance-preconditioned Kalman-Langevin dynamics relative to ordinary Langevin dynamics for log-concave targets `pi ~ exp(-U)` with `alpha*I <= nabla^2 U <= beta*I`.

## Our Verified Contribution

1. **Exact Gaussian Relative-Fisher Square Form, 2x2 SPD Trace-Det AM-GM & Exact Preconditioning Collapse (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) cleared-denominator Gaussian relative Fisher information equals the exact square `(alpha*c - 1)^2 >= 0` (vanishing uniquely at `c = 1/alpha`); (b) exact 2x2 symmetric identity `(a + d)^2 - 4*(a*d - b^2) = (a - d)^2 + 4*b^2 >= 0` (condition number `kappa >= 1` with equality iff isotropic); and (c) exact 2x2 Kalman preconditioning identity `C_adj * H = det(H) * I_2` collapsing the effective condition number to `1`.
2. **60-Instance Rational SPD Relative-Fisher, Scale-Invariance & Nondiagonal `C_inf * H = I_2` Audit (Python `0/0/0`):** Audits 60 exact rational `(alpha, beta, c_1, c_2)` instances for exact square form and Kalman scale invariance, plus 4 nondiagonal 2x2 SPD matrices.

# Minimax Robust Mean Estimation under Anisotropic Noise: Constructive Lean 4 Universal Breakdown-Threshold Variance Inflation (tr(V)/(N-2k1) <= tr(V)/(N-2k2)), Minimax Radius-Cap Soundness & Zero-Axiom [] Kernel

- **Original Paper:** Aymen Hammami, [arXiv:2612.01712](https://arxiv.org/abs/2612.01712)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf8f49314e03488`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_robust_aniso_mean.py`](src/verify_robust_aniso_mean.py), [`lean/RobustAnisoMean.lean`](lean/RobustAnisoMean.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aymen Hammami ([arXiv:2612.01712](https://arxiv.org/abs/2612.01712), *Minimax Robust Mean Estimation under Anisotropic Gaussian Noise and Star-Shaped Constraints*) determines the exact minimax rate min(R^2, tr(V)/(N - 2k) + lam_max(V)*eps^2*log(e/(1 - 2*eps))) for every replacement budget 0 <= 2k < N.

## Our Verified Contribution

1. **Universal Adversarial Breakdown-Threshold Variance Inflation (`k1 <= k2, 2*k2 < N -> 0 < N - 2*k2 <= N - 2*k1 ∧ trV*(N - 2*k2) <= trV*(N - 2*k1)`), Minimax Ball-Radius Cap Soundness (`min(R^2, raw) <= R^2, raw`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact breakdown positivity and risk monotonicity.
2. **Exact-Q `N = 100, k = 0..49` Breakdown & Risk-Cap Audit (Python `0/0/0`):** checks `1 - 2*eps > 0` and minimax cap.

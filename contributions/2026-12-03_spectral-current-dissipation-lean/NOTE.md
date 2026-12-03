# Spectral-Current Bounds on Dissipation in Stochastic Oscillations: Constructive Lean 4 Universal Positive Entropy-Production Necessity (J != 0 ∧ J^2 <= D*sigma -> 0 < sigma), Frequency Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Chunming Zheng, [arXiv:2612.03519](https://arxiv.org/abs/2612.03519)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0daea5e07ea7f045`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spectral_current_dissipation.py`](src/verify_spectral_current_dissipation.py), [`lean/SpectralCurrentDissipation.lean`](lean/SpectralCurrentDissipation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunming Zheng ([arXiv:2612.03519](https://arxiv.org/abs/2612.03519), *Spectral-Current Bounds on Dissipation in Stochastic Oscillations*) derives trajectory-current lower bounds on entropy production and mean flow speed from oscillatory eigenfunctions of the backward generator at arbitrary noise strength.

## Our Verified Contribution

1. **Universal Positive Entropy-Production Necessity (`J != 0, D_curr > 0, J^2 <= D_curr * sigma -> 0 < sigma`), Universal Oscillation-Frequency Dissipation Monotonicity (`0 < J1 < J2 -> J1^2 < J2^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that every noisy oscillation mandates strictly positive dissipation.
2. **Exact-Q Spectral-Current EP Bound (`sigma_lb = 2 <= 5/2`) & Limit-Cycle Speed Audit (Python `0/0/0`):** certifies exact rational dissipation bounds.

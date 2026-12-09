# Kalman Posterior Sampling with Diffusion Priors and Simulation-Based Likelihoods: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Gérôme Andry, Thomas Savary, François Rozet et al., [arXiv:2612.07328](https://arxiv.org/abs/2612.07328)
- **Date (UTC):** 2026-12-09T20:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd0eda5515927bf5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kalman_posterior_sampling_07328.py`](src/verify_kalman_posterior_sampling_07328.py), [`lean/KalmanPosteriorSampling07328.lean`](lean/KalmanPosteriorSampling07328.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gérôme Andry, Thomas Savary, François Rozet et al. ([arXiv:2612.07328](https://arxiv.org/abs/2612.07328), *Kalman Posterior Sampling with Diffusion Priors and Simulation-Based Likelihoods*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `dd0eda5515927bf5`):** exact rational/integer verification.

# State-space modeling and Bayesian inference for pulsar timing data with CARMA processes: Constructive Lean 4 Universal CARMA Kalman Linear-vs-Quadratic/Cubic Likelihood Dominance Theorem (c*N < N^2 < N^3)

- **Original Paper:** Hippolyte Quelquejay Leclere, Luc de Montella, [arXiv:2612.04153](https://arxiv.org/abs/2612.04153)
- **Date (UTC):** 2026-12-03T21:00:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81661113c9842ed2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pta_carma_kalman.py`](src/verify_pta_carma_kalman.py), [`lean/PtaCarmaKalman.lean`](lean/PtaCarmaKalman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hippolyte Quelquejay Leclere, Luc de Montella ([arXiv:2612.04153](https://arxiv.org/abs/2612.04153), *State-space modeling and Bayesian inference for pulsar timing data with CARMA processes*) accelerate pulsar-timing Bayesian inference via continuous-time CARMA state-space models avoiding quadratic Fourier-GP scaling.

## Our Verified Contribution

1. **Universal CARMA Kalman Linear-vs-Quadratic/Cubic Likelihood Dominance Theorem (c*N < N^2 < N^3) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer State-Space vs Fourier-GP Crossover Audit (Python `0/0/0`, `81661113c9842ed2`):** exact-Q/integer verification.

# Fundamental Limits and Surprises in Statistical Inference for Mean: Constructive Lean 4 Universal Two-Scale Exponent Strict Ordering (1/2 < 1 - 1/q < 1 for every q > 2)

- **Original Paper:** Arun Kumar Kuchibhotla, [arXiv:2612.00728](https://arxiv.org/abs/2612.00728)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5575efdc0b374b6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mean_ci_twoscale.py`](src/verify_mean_ci_twoscale.py), [`lean/MeanCiTwoscale.lean`](lean/MeanCiTwoscale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arun Kumar Kuchibhotla ([arXiv:2612.00728](https://arxiv.org/abs/2612.00728), *Fundamental Limits and Surprises in Statistical Inference for Mean*) establish the two-scale minimax expected CI width sigma*n^{-1/2} + K*n^{-1+1/q} (q > 2) and show no uniformly valid CI attains uniform convergence to a deterministic profile.

## Our Verified Contribution

1. **Universal Two-Scale Exponent Strict Ordering (1/2 < 1 - 1/q < 1 for every q > 2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Moment-Order q > 2 Second-Order Gap Audit (Python `0/0/0`, `5575efdc0b374b6c`):** exact-Q/integer verification.

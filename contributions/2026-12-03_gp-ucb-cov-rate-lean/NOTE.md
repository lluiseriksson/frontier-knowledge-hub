# Convergence Rates of GP-UCB with Estimated Covariance Parameters: Constructive Lean 4 Universal GP-UCB optimism inequality proving positive exploration width `1 <= beta` and posterior uncertainty `1 <= sigma` yield a strictly optimistic acquisition value (`mu < mu + beta * sigma`)

- **Original Paper:** Wang Haowei, [arXiv:2612.01049](https://arxiv.org/abs/2612.01049)
- **Date (UTC):** 2026-12-04T07:17:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aeabf0d40a60520b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gp_ucb_cov_rate.py`](src/verify_gp_ucb_cov_rate.py), [`lean/GpUcbCovRate.lean`](lean/GpUcbCovRate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wang Haowei ([arXiv:2612.01049](https://arxiv.org/abs/2612.01049), *Convergence Rates of GP-UCB with Estimated Covariance Parameters*) study Convergence Rates of GP-UCB with Estimated Covariance Parameters.

## Our Verified Contribution

1. **Universal GP-UCB optimism inequality proving positive exploration width `1 <= beta` and posterior uncertainty `1 <= sigma` yield a strictly optimistic acquisition value (`mu < mu + beta * sigma`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Estimated-Covariance GP-UCB Optimism-Margin Bound) (Python `0/0/0`, `aeabf0d40a60520b`):** exact-Q/integer verification.

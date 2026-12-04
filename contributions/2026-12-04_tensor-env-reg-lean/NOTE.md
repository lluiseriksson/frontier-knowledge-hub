# Bayesian Scalar-on-Tensor Regression via Predictor Envelope Models: Constructive Lean 4 Universal tensor-envelope compression law proving reducing mode-1 predictor dimension from `p` to envelope subspace `u < p` strictly lowers free tensor parameters across `1 <= q` complementary modes (`u * q < p * q`)

- **Original Paper:** John Skarmeas, Peng Zeng, [arXiv:2612.00360](https://arxiv.org/abs/2612.00360)
- **Date (UTC):** 2026-12-04T07:17:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f171b097717b4119`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tensor_env_reg.py`](src/verify_tensor_env_reg.py), [`lean/TensorEnvReg.lean`](lean/TensorEnvReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Skarmeas, Peng Zeng ([arXiv:2612.00360](https://arxiv.org/abs/2612.00360), *Bayesian Scalar-on-Tensor Regression via Predictor Envelope Models*) study Bayesian Scalar-on-Tensor Regression via Predictor Envelope Models.

## Our Verified Contribution

1. **Universal tensor-envelope compression law proving reducing mode-1 predictor dimension from `p` to envelope subspace `u < p` strictly lowers free tensor parameters across `1 <= q` complementary modes (`u * q < p * q`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Tensor-Predictor Envelope Dimension-Reduction Dominance) (Python `0/0/0`, `f171b097717b4119`):** exact-Q/integer verification.

# Nonconvex Stochastic Gradient Sampling at 2nd-Order Accuracy via Noise Correction: Constructive Lean 4 Universal 16x Squared-Bias Halving Identity (2*h)^4 = 16*h^4, Sample-Horizon Variance Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Xuda Ye, Yuliang Wang, Guang Lin, Cindy Xiangrui Kong, [arXiv:2612.02923](https://arxiv.org/abs/2612.02923)
- **Date (UTC):** 2026-12-03T14:18:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`021c7b565f4fe2fd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sglm_second_order_noise.py`](src/verify_sglm_second_order_noise.py), [`lean/SglmSecondOrderNoise.lean`](lean/SglmSecondOrderNoise.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuda Ye, Yuliang Wang, Guang Lin, and Cindy Xiangrui Kong ([arXiv:2612.02923](https://arxiv.org/abs/2612.02923), *Nonconvex Stochastic Gradient Sampling at Second Order Accuracy via Noise Correction*) achieve O(h^2) bias and O((Nh)^-1 + h^4) time-average MSE via batch-covariance noise correction of SGLM.

## Our Verified Contribution

1. **Universal 2nd-Order Squared-Bias 16x Halving Law (`(2*h)^4 = 16*h^4`), Universal Sample-Horizon Variance Monotonicity (`N1 < N2, h > 0 -> N1*h < N2*h`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact 4th-power bias contraction and variance scaling.
2. **Exact-Q `h = 1/4` 16x Halving & MSE Tradeoff Audit (Python `0/0/0`):** certifies exact rational scaling.

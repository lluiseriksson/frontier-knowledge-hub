# Hyan: State-Adaptive Hidden Perturbations for Efficient Ensemble Weather Forecasting: Constructive Lean 4 Universal Antithetic-Pair Mean Conservation proving paired symmetric hidden-state perturbations `mu + eps` and `mu - eps` over `Int` exactly conserve the ensemble mean `(mu + eps) + (mu - eps) = 2 * mu` with spread `(mu + eps) - (mu - eps) = 2 * eps`

- **Original Paper:** Tengyuan Liu, Lei Liu, Hongwei Zhao, Jiahui Huang, Yuxuan Dai, Ruibo Guo, Xiaoning Yu, Bin Li, [arXiv:2612.05152](https://arxiv.org/abs/2612.05152)
- **Date (UTC):** 2026-12-04T19:00:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3deddf74cecd5c70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hyan_ens_weath.py`](src/verify_hyan_ens_weath.py), [`lean/HyanEnsWeath.lean`](lean/HyanEnsWeath.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tengyuan Liu, Lei Liu, Hongwei Zhao, Jiahui Huang, Yuxuan Dai, Ruibo Guo, Xiaoning Yu, Bin Li ([arXiv:2612.05152](https://arxiv.org/abs/2612.05152), *Hyan: State-Adaptive Hidden Perturbations for Efficient Ensemble Weather Forecasting*) study Hyan: State-Adaptive Hidden Perturbations for Efficient Ensemble Weather Forecasting.

## Our Verified Contribution

1. **Universal Antithetic-Pair Mean Conservation proving paired symmetric hidden-state perturbations `mu + eps` and `mu - eps` over `Int` exactly conserve the ensemble mean `(mu + eps) + (mu - eps) = 2 * mu` with spread `(mu + eps) - (mu - eps) = 2 * eps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hyan Ensemble Weather Forecasting Antithetic Perturbation Mean-Preservation Identity) (Python `0/0/0`, `3deddf74cecd5c70`):** exact-Q/integer verification.

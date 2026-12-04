# Sweep #5104 — Hyan: State-Adaptive Hidden Perturbations for Efficient Ensemble Weather Forecasting: Constructive Lean 4 Universal Antithetic-Pair Mean Conservation proving paired symmetric hidden-state perturbations `mu + eps` and `mu - eps` over `Int` exactly conserve the ensemble mean `(mu + eps) + (mu - eps) = 2 * mu` with spread `(mu + eps) - (mu - eps) = 2 * eps` (`arXiv:2612.05152`)

- **Date (UTC):** 2026-12-04T19:00:22Z
- **Original author(s):** Tengyuan Liu, Lei Liu, Hongwei Zhao, Jiahui Huang, Yuxuan Dai, Ruibo Guo, Xiaoning Yu, Bin Li ([arXiv:2612.05152](https://arxiv.org/abs/2612.05152))
- **Contribution:** `contributions/2026-12-04_hyan-ens-weath-lean` (#4958)
- **Verification:** Python `0/0/0` (`3deddf74cecd5c70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Antithetic-Pair Mean Conservation proving paired symmetric hidden-state perturbations `mu + eps` and `mu - eps` over `Int` exactly conserve the ensemble mean `(mu + eps) + (mu - eps) = 2 * mu` with spread `(mu + eps) - (mu - eps) = 2 * eps` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hyan Ensemble Weather Forecasting Antithetic Perturbation Mean-Preservation Identity) (`0/0/0`):** exact arithmetic audit (`3deddf74cecd5c70`).

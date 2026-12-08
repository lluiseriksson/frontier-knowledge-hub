# Cycle #2016 — Spatial-Block Bagged Predictive Posteriors & Comonotonic Seam Bounds (`arXiv:2612.11689`)

- **Paper:** Michel d. S. Mesquita, *Spatial-Block Bagged Predictive Posteriors for Non-Gaussian Environmental Fields*, [`arXiv:2612.11689`](https://arxiv.org/abs/2612.11689) (`stat.ME`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_spatial_block_predictive_posteriors.py`](./verify_spatial_block_predictive_posteriors.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/SpatialBlockPredictivePosteriors.lean`](./lean/SpatialBlockPredictivePosteriors.lean)

## Verified Core Results
1. **$C^2$ Quintic Seam Blending & Comonotonic Variance Bound (`lem:comonotonic`):** Exact verification of the $C^2$ quintic transition kernel $w(u) = 10u^3 - 15u^4 + 6u^5$ satisfying $w(0)=0$, $w(1)=1$, $w'(0)=w'(1)=w''(0)=w''(1)=0$, $w(u)+w(1-u)=1$, and Fr\'echet–Hoeffding comonotonic upper bound $(\psi\sigma_L + (1-\psi)\sigma_R)^2 \ge \mathrm{Var}(\psi X + (1-\psi)Y)$.
2. **Sequential Vecchia Regional Variance & LRV vs. i.i.d. Bagging (`cor:regional`, `prop:bagging_failure`):** Exact rational verification of $\Sigma_{\mathrm{seq}} = (I - C_{\mathrm{te}})^{-1} \mathrm{diag}(d) (I - C_{\mathrm{te}})^{-\top}$ positive-semidefiniteness and unbagged/i.i.d. spatial variance underestimation under positive spatial correlation.

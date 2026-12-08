# Cycle #2095 — Multi-Horizon Survival Decision Tree Trapezoidal Quadrature & Brier Conservation (`arXiv:2612.11676`)

- **Paper:** Pedro Chumpitaz-Flores, Oscar Miranda, *Learning One Decision Tree Across Survival Prediction Horizons*, [`arXiv:2612.11676`](https://arxiv.org/abs/2612.11676) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_survival_tree_trapezoidal_weights.py`](./verify_survival_tree_trapezoidal_weights.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SurvivalTreeTrapezoidalWeights.lean`](./lean/SurvivalTreeTrapezoidalWeights.lean)

## Verified Core Results
1. **Trapezoidal Horizon Weights Conservation (`3_appendix.tex`):** Exact rational proof that for any strictly increasing horizon grid `0 < tau_1 < ... < tau_K`, weights `alpha_1 = (tau_2 - tau_1)/(2(tau_K - tau_1))`, `alpha_k = (tau_{k+1} - tau_{k-1})/(2(tau_K - tau_1))`, `alpha_K = (tau_K - tau_{K-1})/(2(tau_K - tau_1))` strictly satisfy `alpha_k > 0` and telescoping `sum_{k=1}^K alpha_k == 1`.
2. **Minimum Weighted Leaf Loss (`thm:optimal-leaf`, `cor:leaf-cost`):** Exact check that optimal leaf predictor `y_{B,k} = R_{B,k}/W_{B,k} in [0, 1]` achieves nonnegative residual Brier loss.

# Cycle #2113 — Category Coincidence Estimator & Brand Association Bounds (`arXiv:2612.11509`)

- **Paper:** Benjamin Tannenbaum, *Is There a "17" for Brands? Category-Specific Brand Associations in Real Consumer AI Prompts*, [`arXiv:2612.11509`](https://arxiv.org/abs/2612.11509) (`cs.IR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_brand_association_coincidence_estimator.py`](./verify_brand_association_coincidence_estimator.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BrandAssociationCoincidenceEstimator.lean`](./lean/BrandAssociationCoincidenceEstimator.lean)

## Verified Core Results
1. **Unbiased Coincidence Concentration Estimator (`main.tex`):** Exact rational checks on $A(c, c) = \frac{\sum_b n_{cb}(n_{cb} - 1)}{M(M - 1)}$ where $M = N_c - u_c = \sum_b n_{cb}$, proving $0 \le A(c, c) \le 1$ via subadditivity $n_1(n_1-1) + n_2(n_2-1) \le (n_1+n_2)(n_1+n_2-1)$.
2. **Cross-Category Dot Association (`main.tex`):** Exact bounds $0 \le A(c, d) = \sum_b q_{cb} q_{db} \le 1$ when $q_{cb}, q_{db} \ge 0$ and $\sum_b q_{cb} = \sum_b q_{db} = 1$.

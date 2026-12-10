# Minimax-Optimal Quantile Rank-Score Test Across Multiple Quantiles (`arXiv:2612.09067`)

- **Cycle:** `#3089` | **Contrib:** `#24979` | **Sweep:** `#27770`
- **Opportunity ID:** `OPP-2026-12-10-27675`
- **Domain:** `Statistics Theory & Methodology (stat.ME; math.ST; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_minimax_quantile.py`](./verify_minimax_quantile.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=772c544904eeabc0146329a0955d7d16ab988f19072ba9bb0a9fec1a6cea9d78`
- **Lean 4.36.0 Module:** [`MinimaxQuantileRank.lean`](./MinimaxQuantileRank.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-form minimax optimal mixture theta* = B/(A+B) in [0,1] eq:theta_star, equalized noncentrality th:closed-form-minimax under 1^T M psi = 0, and PSD covariance mixture kernel eq:cov.

- Verified 3 exact-Q statistical minimax suites confirming exact noncentrality equalization at (A*B)/(A+B), 2x2 PSD kernel determinant >= 0, and tau*(1-tau) <= 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including minimax_theta_equalization_cleared, quantile_var_upper_four_cleared, and cov_mixture_det_nonneg (ALL_ZERO_BAD)

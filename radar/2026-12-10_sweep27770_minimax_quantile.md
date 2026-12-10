# Sweep #27770 — Minimax-Optimal Quantile Rank-Score Test Across Multiple Quantiles (`arXiv:2612.09067`, Cycle #3089)

- **Date:** 2026-12-10
- **Paper:** *Minimax-Optimal Quantile Rank-Score Test Across Multiple Quantiles*, `arXiv:2612.09067` (`Statistics Theory & Methodology (stat.ME; math.ST; cs.LG)`)
- **Contribution:** [#24979 — `contributions/2026-12-10_minimax_quantile/NOTE.md`](../contributions/2026-12-10_minimax_quantile/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27675` | **Verifier SHA-256:** `772c544904eeabc0146329a0955d7d16ab988f19072ba9bb0a9fec1a6cea9d78`
- **Verification:** **CLEAN PASS** — `python -W error verify_minimax_quantile.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinimaxQuantileRank.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q statistical minimax suites confirming exact noncentrality equalization at (A*B)/(A+B), 2x2 PSD kernel determinant >= 0, and tau*(1-tau) <= 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including minimax_theta_equalization_cleared, quantile_var_upper_four_cleared, and cov_mixture_det_nonneg (ALL_ZERO_BAD)

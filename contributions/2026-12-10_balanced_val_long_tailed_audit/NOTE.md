# What Are Twenty Balanced Labels per Class Worth in Long-Tailed Recognition? (`arXiv:2612.15422`)

- **Cycle:** `#3421` | **Contrib:** `#26791` | **Sweep:** `#29882`
- **Opportunity ID:** `OPP-2026-12-10-29787`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_balanced_val_long_tailed_audit.py`](./verify_balanced_val_long_tailed_audit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d49dac0859c83ae632ffc1fd0b44a4119246e9dcaffc11bd7e8214a78ca09680`
- **Lean 4.36.0 Module:** [`BalancedValLongTailedAudit.lean`](./BalancedValLongTailedAudit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies balanced split label totals (Places-LT 7,300 & ImageNet-LT 20,000) and cRT split-fitting gains (+3.67/+1.40 vs selection-only +2.54/+0.26), L2-regularized refit strong convexity (eq:refit) with <=0.20/0.17 pt gap bounds, and balanced vs marginal accuracy skew.

- Verified 3 exact-Q long-tailed audit suites confirming split-fit vs selection-only gains, L2-refit objective convexity, and balanced-accuracy skew
- Formalized 20 Init-only Lean 4.36.0 theorems including places_lt_balanced_labels, refit_ridge_penalty_nonneg, and class_balanced_mean_bounds (ALL_ZERO_BAD)

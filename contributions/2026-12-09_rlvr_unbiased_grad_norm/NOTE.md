# Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR (`arXiv:2612.11064`)

- **Cycle:** `#2296` | **Contrib:** `#19642` | **Sweep:** `#21638`
- **Opportunity ID:** `OPP-2026-12-09-21668`
- **Domain:** `RLVR Gradient Variance & U-Statistic Estimators (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_rlvr_unbiased_grad_norm.py`](./verify_rlvr_unbiased_grad_norm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3b0fe1e6ead3882869e575a7789042879420a5582397c67e84a19b934730d88d`
- **Lean 4.36.0 Module:** [`lean/RlvrUnbiasedGradNorm.lean`](./lean/RlvrUnbiasedGradNorm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unbiased leave-diagonal-out gradient inner-product identity (sum g_b)^2 - sum g_b^2 = sum_{b!=c} <g_b, g_c> and cross-product upper bound.

- Verified 3 exact-Q K(K-1) U-statistic gradient inner-product estimators vs minibatch mean squared norm
- Formalized 20 Init-only Lean 4.36.0 theorems including gradSumSq3_decomp, gradCross3_eq_diff, and gradCross3_le_two_indiv (ALL_ZERO_BAD)

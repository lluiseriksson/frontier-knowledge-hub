# Sweep #21638 — Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR (`arXiv:2612.11064`, Cycle #2296)

- **Date:** 2026-12-09
- **Paper:** *Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR*, `arXiv:2612.11064` (`RLVR Gradient Variance & U-Statistic Estimators (cs.LG)`)
- **Contribution:** [#19642 — `contributions/2026-12-09_rlvr_unbiased_grad_norm/NOTE.md`](../contributions/2026-12-09_rlvr_unbiased_grad_norm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21668` | **Verifier SHA-256:** `3b0fe1e6ead3882869e575a7789042879420a5582397c67e84a19b934730d88d`
- **Verification:** **CLEAN PASS** — `python -W error verify_rlvr_unbiased_grad_norm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RlvrUnbiasedGradNorm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q K(K-1) U-statistic gradient inner-product estimators vs minibatch mean squared norm
- Formalized 20 Init-only Lean 4.36.0 theorems including gradSumSq3_decomp, gradCross3_eq_diff, and gradCross3_le_two_indiv (ALL_ZERO_BAD)

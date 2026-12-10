# Sweep #29882 — What Are Twenty Balanced Labels per Class Worth in Long-Tailed Recognition? (`arXiv:2612.15422`, Cycle #3421)

- **Date:** 2026-12-10
- **Paper:** *What Are Twenty Balanced Labels per Class Worth in Long-Tailed Recognition?*, `arXiv:2612.15422` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#26791 — `contributions/2026-12-10_balanced_val_long_tailed_audit/NOTE.md`](../contributions/2026-12-10_balanced_val_long_tailed_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29787` | **Verifier SHA-256:** `d49dac0859c83ae632ffc1fd0b44a4119246e9dcaffc11bd7e8214a78ca09680`
- **Verification:** **CLEAN PASS** — `python -W error verify_balanced_val_long_tailed_audit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BalancedValLongTailedAudit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q long-tailed audit suites confirming split-fit vs selection-only gains, L2-refit objective convexity, and balanced-accuracy skew
- Formalized 20 Init-only Lean 4.36.0 theorems including places_lt_balanced_labels, refit_ridge_penalty_nonneg, and class_balanced_mean_bounds (ALL_ZERO_BAD)

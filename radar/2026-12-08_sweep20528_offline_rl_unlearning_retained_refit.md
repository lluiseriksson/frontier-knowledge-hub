# Sweep #20528 — Value Suppression Is Not Evidence of Deletion: Auditing Offline RL Unlearning Against Retained-Data Retraining (`arXiv:2612.11626`, Cycle #2076)

- **Date:** 2026-12-08
- **Paper:** *Value Suppression Is Not Evidence of Deletion: Auditing Offline RL Unlearning Against Retained-Data Retraining*, `arXiv:2612.11626` (`Offline RL Unlearning & LSTD Exact Refit (cs.LG, cs.AI)`)
- **Contribution:** [#18742 — `contributions/2026-12-08_offline_rl_unlearning_retained_refit/NOTE.md`](../contributions/2026-12-08_offline_rl_unlearning_retained_refit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20558` | **Verifier SHA-256:** `f045b32661e13083c2dd1c1d72d1b1ac02de753bad55059e72436d3c483a5098`
- **Verification:** **CLEAN PASS** — `python -W error verify_offline_rl_unlearning_retained_refit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OfflineRlUnlearningRetainedRefit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 regularized LSTD retained-data refits matching from-scratch retraining and suppression Cauchy-Schwarz bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including lstd_one_dim_factor_identity, suppress_cauchy_1d, and regDiag_pos (ALL_ZERO_BAD)

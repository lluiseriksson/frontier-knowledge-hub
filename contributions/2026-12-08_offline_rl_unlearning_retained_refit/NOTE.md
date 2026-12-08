# Value Suppression Is Not Evidence of Deletion: Auditing Offline RL Unlearning Against Retained-Data Retraining (`arXiv:2612.11626`)

- **Cycle:** `#2076` | **Contrib:** `#18742` | **Sweep:** `#20528`
- **Opportunity ID:** `OPP-2026-12-08-20558`
- **Domain:** `Offline RL Unlearning & LSTD Exact Refit (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_offline_rl_unlearning_retained_refit.py`](./verify_offline_rl_unlearning_retained_refit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f045b32661e13083c2dd1c1d72d1b1ac02de753bad55059e72436d3c483a5098`
- **Lean 4.36.0 Module:** [`lean/OfflineRlUnlearningRetainedRefit.lean`](./lean/OfflineRlUnlearningRetainedRefit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies retained LSTD matrix subtraction A_r = A_D - A_F, exact two-factor identity A_r_bar (w_r - w) = g(F), and suppression distance lower bound.

- Verified 3 exact-Q 2x2 regularized LSTD retained-data refits matching from-scratch retraining and suppression Cauchy-Schwarz bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including lstd_one_dim_factor_identity, suppress_cauchy_1d, and regDiag_pos (ALL_ZERO_BAD)

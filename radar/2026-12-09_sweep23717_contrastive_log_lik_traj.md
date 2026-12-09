# Sweep #23717 — Position-Aware Machine-Generated Text Detection via Contrastive Likelihood Trajectories (`arXiv:2612.10386`, Cycle #2596)

- **Date:** 2026-12-09
- **Paper:** *Position-Aware Machine-Generated Text Detection via Contrastive Likelihood Trajectories*, `arXiv:2612.10386` (`Computation and Language, Contrastive Trajectory Detection (cs.CL)`)
- **Contribution:** [#21486 — `contributions/2026-12-09_contrastive_log_lik_traj/NOTE.md`](../contributions/2026-12-09_contrastive_log_lik_traj/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23622` | **Verifier SHA-256:** `66d64fbc30362ac101dc29c712b306ec6fff932e5a687283c68646a28f79afd1`
- **Verification:** **CLEAN PASS** — `python -W error verify_contrastive_log_lik_traj.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ContrastiveLogLikTraj.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q prompt log-likelihood telescoping (sum_ell=43/30), linear position-weighted score (c_lin=1), and hinge separation loss checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rlpd_clip_nonneg, sep_hinge_zero_margin, and traj_sum_additive (ALL_ZERO_BAD)

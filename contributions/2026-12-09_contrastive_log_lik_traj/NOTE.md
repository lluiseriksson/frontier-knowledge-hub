# Position-Aware Machine-Generated Text Detection via Contrastive Likelihood Trajectories (`arXiv:2612.10386`)

- **Cycle:** `#2596` | **Contrib:** `#21486` | **Sweep:** `#23717`
- **Opportunity ID:** `OPP-2026-12-09-23622`
- **Domain:** `Computation and Language, Contrastive Trajectory Detection (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_contrastive_log_lik_traj.py`](./verify_contrastive_log_lik_traj.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=66d64fbc30362ac101dc29c712b306ec6fff932e5a687283c68646a28f79afd1`
- **Lean 4.36.0 Module:** [`lean/ContrastiveLogLikTraj.lean`](./lean/ContrastiveLogLikTraj.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies token-level log-likelihood telescoping identity, position-linear convex weights C_linear, and hinge separation loss nonnegativity.

- Verified 3 exact-Q prompt log-likelihood telescoping (sum_ell=43/30), linear position-weighted score (c_lin=1), and hinge separation loss checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rlpd_clip_nonneg, sep_hinge_zero_margin, and traj_sum_additive (ALL_ZERO_BAD)

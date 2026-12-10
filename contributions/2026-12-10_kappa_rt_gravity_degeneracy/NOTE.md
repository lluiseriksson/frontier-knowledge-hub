# What Can Test kappa(R,T) Gravity: Degeneracy, Exchange and Saturation (`arXiv:2612.09824`)

- **Cycle:** `#2826` | **Contrib:** `#23216` | **Sweep:** `#25727`
- **Opportunity ID:** `OPP-2026-12-10-25632`
- **Domain:** `Modified Gravity & Relativistic Astrophysics, kappa(R,T) Gravity (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_kappa_rt_gravity.py`](./verify_kappa_rt_gravity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0c167e01a3d586bb2ded39ea94da7400bdb372bcbe714df744bc209f7c12253a`
- **Lean 4.36.0 Module:** [`KappaRTGravity.lean`](./KappaRTGravity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies branchwise GR geometric degeneracy, normalized trace-anomaly invariance, vacuum saturation cap varepsilon_vac <= rho_f/8 via square completion, and fold-before-criticality Phi > T.

- Verified 3 exact-Q suites covering constant-w and trace-anomaly invariance, exact vacuum parabola cap rho_f/8 at rho=rho_f/4, and susceptibility fold gap Phi-T
- Formalized 20 Init-only Lean 4.36.0 theorems including vacuum_cap_square_completion, vacuum_cap_inequality, fold_precedes_critical_gap, and const_w_degeneracy (ALL_ZERO_BAD)

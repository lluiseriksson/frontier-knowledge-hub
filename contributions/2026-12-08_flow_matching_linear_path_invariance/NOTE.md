# ACUC-FM: Anchored Contextual Utility-Calibrated Flow Matching for Multi-Agent Interactive Trajectory Prediction (`arXiv:2612.11458`)

- **Cycle:** `#2133` | **Contrib:** `#18799` | **Sweep:** `#20585`
- **Opportunity ID:** `OPP-2026-12-08-20615`
- **Domain:** `Conditional Flow Matching & Trajectory Prediction (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_flow_matching_linear_path_invariance.py`](./verify_flow_matching_linear_path_invariance.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=881adc07abb05214d3dfba0e0a7c0e9a5016cbe338fb7d6fd2f6e775ad799078`
- **Lean 4.36.0 Module:** [`lean/FlowMatchingLinearPathInvariance.lean`](./lean/FlowMatchingLinearPathInvariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear flow path z_tau = (1 - tau) eps + tau y convex containment, constant velocity displacement (t2 - t1)(y - eps), and zero CFM loss on target.

- Verified 6 exact-Q Q^3 conditional flow interpolation evaluations confirming endpoint matching and path increment invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including zTau_step_diff, zTau_lower, and fmLoss2_even_err (ALL_ZERO_BAD)

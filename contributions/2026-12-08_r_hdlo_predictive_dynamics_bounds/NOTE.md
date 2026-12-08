# R-HDLO: Routing Hoses and Tubing Using Learned Predictive Dynamics for Hollow Deformable Linear Objects (`arXiv:2612.11634`)

- **Cycle:** `#2080` | **Contrib:** `#18746` | **Sweep:** `#20532`
- **Opportunity ID:** `OPP-2026-12-08-20562`
- **Domain:** `Deformable Linear Object Manipulation & Predictive Dynamics (cs.RO, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_r_hdlo_predictive_dynamics_bounds.py`](./verify_r_hdlo_predictive_dynamics_bounds.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=2e6c568aea468b3bf77fe4e00541fbab8edae65439cfc7141ea1d80821b36ccf`
- **Lean 4.36.0 Module:** [`lean/RHdloPredictiveDynamicsBounds.lean`](./lean/RHdloPredictiveDynamicsBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies residual predictive transition C_{t+1} = C_t + b + r_theta, trajectory displacement telescoping, and quadratic step bound ||b+r||^2 <= 2(||b||^2 + ||r||^2).

- Verified 4 exact-Q residual transition sequences confirming step-norm enclosures and exact multi-step state telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including nextPos_two_steps, stepDelta_sq_le_double, and hdlo_quad_gap (ALL_ZERO_BAD)

# Sweep #20532 — R-HDLO: Routing Hoses and Tubing Using Learned Predictive Dynamics for Hollow Deformable Linear Objects (`arXiv:2612.11634`, Cycle #2080)

- **Date:** 2026-12-08
- **Paper:** *R-HDLO: Routing Hoses and Tubing Using Learned Predictive Dynamics for Hollow Deformable Linear Objects*, `arXiv:2612.11634` (`Deformable Linear Object Manipulation & Predictive Dynamics (cs.RO, cs.AI)`)
- **Contribution:** [#18746 — `contributions/2026-12-08_r_hdlo_predictive_dynamics_bounds/NOTE.md`](../contributions/2026-12-08_r_hdlo_predictive_dynamics_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20562` | **Verifier SHA-256:** `2e6c568aea468b3bf77fe4e00541fbab8edae65439cfc7141ea1d80821b36ccf`
- **Verification:** **CLEAN PASS** — `python -W error verify_r_hdlo_predictive_dynamics_bounds.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RHdloPredictiveDynamicsBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q residual transition sequences confirming step-norm enclosures and exact multi-step state telescoping
- Formalized 20 Init-only Lean 4.36.0 theorems including nextPos_two_steps, stepDelta_sq_le_double, and hdlo_quad_gap (ALL_ZERO_BAD)

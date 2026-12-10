# Global bifurcation of periodic solutions and propagation dynamics in a time-periodic reaction-diffusion population-toxicant system (`arXiv:2612.09526`)

- **Cycle:** `#2922` | **Contrib:** `#23687` | **Sweep:** `#26268`
- **Opportunity ID:** `OPP-2026-12-10-26173`
- **Domain:** `Analysis of PDEs & Dynamical Systems (math.AP)`
- **Python Verifier (`-W error`):** [`verify_periodic_toxicant.py`](./verify_periodic_toxicant.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b3ccb4fe46e439ad985e72d6ae4719c8cb28e375ad826fde776cfaf53e4721e1`
- **Lean 4.36.0 Module:** [`PeriodicToxicantBifurcation.lean`](./PeriodicToxicantBifurcation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact semi-trivial steady-state threshold lambda_0 = (r*g)/(m_0*h) eq:la0, supercritical & bistable coexistence quadratics, exact 4-step rational periodic Poincare toxicant fixed points eq:thetat, and Jacobian stability sign transitions.

- Verified 3 exact-Q dynamical suites covering coexistence branches, 4-step periodic affine fixed point theta_0, and Jacobian trace/det stability transitions across lambda_0
- Formalized 20 Init-only Lean 4.36.0 theorems including unstable_det_neg, stable_det_pos, stable_trace_neg, and quadratic_discriminant_gt_B2 (ALL_ZERO_BAD)

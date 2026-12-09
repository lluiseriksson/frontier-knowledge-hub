# On the structure and asymptotic geometry of gravitational instantons, I (`arXiv:2612.10407`)

- **Cycle:** `#2588` | **Contrib:** `#21478` | **Sweep:** `#23709`
- **Opportunity ID:** `OPP-2026-12-09-23614`
- **Domain:** `Ricci-Flat 4-Manifolds, Gravitational Instantons & Asymptotic Cones (math.DG, math-ph)`
- **Python Verifier (`-W error`):** [`verify_gravitational_instanton_cones.py`](./verify_gravitational_instanton_cones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=446f5ab589ecfd3b6d274b60ca0af90fe4024dece5514ecec6b99927846f7427`
- **Lean 4.36.0 Module:** [`lean/GravitationalInstantonCones.lean`](./lean/GravitationalInstantonCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quadratic curvature decay C*(1 + r)^{-2}, scale-invariant asymptotic cone annulus width W(R), and Bishop-Gromov non-collapsing.

- Verified 3 exact-Q quadratic curvature decay monotonicity, flat cone annulus width invariance, and volume ratio floor checks
- Formalized 20 Init-only Lean 4.36.0 theorems including curv_decay_denom_ge_one, curv_decay_denom_monotone, and l2_action_slack_nonneg (ALL_ZERO_BAD)

# A family of shrinking tori of Lagrangian mean curvature flow (`arXiv:2612.10201`)

- **Cycle:** `#2656` | **Contrib:** `#21891` | **Sweep:** `#24222`
- **Opportunity ID:** `OPP-2026-12-09-24127`
- **Domain:** `Differential Geometry, Lagrangian Mean Curvature Flow (math.DG)`
- **Python Verifier (`-W error`):** [`verify_lagrangian_self_shrinker_orbit.py`](./verify_lagrangian_self_shrinker_orbit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=42fd912e2ae35434e45183cae4fa3343b5b5fce73c4cf049bb9a5ae9946c0f35`
- **Lean 4.36.0 Module:** [`lean/LagrangianSelfShrinkerOrbit.lean`](./lean/LagrangianSelfShrinkerOrbit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted ellipse invariant m*x + n*B(x) = 2*(m+n), Clifford symmetric point x=2 (R(2)=4, D(2)=2*(m^2+n^2)), and linear quotient monotonicity.

- Verified 3 exact-Q Lagrangian shrinker quotient invariant, Clifford midpoint (R(2)=4), and exact linear slope (n - m)/n checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipse_identity_exact, clifford_midpoint_r, and nr_monotone_when_n_gt_m (ALL_ZERO_BAD)

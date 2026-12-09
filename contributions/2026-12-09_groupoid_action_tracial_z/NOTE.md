# Tracial Z-stability and almost elementariness of groupoids (`arXiv:2612.10141`)

- **Cycle:** `#2678` | **Contrib:** `#21913` | **Sweep:** `#24244`
- **Opportunity ID:** `OPP-2026-12-09-24149`
- **Domain:** `Operator Algebras, Transformation Groupoids & Tracial Z-Stability (math.OA)`
- **Python Verifier (`-W error`):** [`verify_groupoid_action_tracial_z.py`](./verify_groupoid_action_tracial_z.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=16ae50157eacc96439a020f841494e598d0c79be08a4fcefd0f9dea49510eed8`
- **Lean 4.36.0 Module:** [`lean/GroupoidActionTracialZ.lean`](./lean/GroupoidActionTracialZ.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies transformation groupoid source/range/inverse/associativity laws (gamma, y)^{-1}(gamma, y) = (y, y) and isotropy subgroup characterization.

- Verified 3 exact finite transformation groupoid axiom suites (free 3-cycle, fixed-point 4-element, Z/2xZ/2 involutions) and isotropy counts
- Formalized 20 Init-only Lean 4.36.0 theorems including transformation_left_inverse_rng, isotropy_iff_zero_shift, and bisection_inclusion_exclusion_bound (ALL_ZERO_BAD)

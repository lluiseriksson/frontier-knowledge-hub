# Null Controllability and Lack of Controllability for a Two-Dimensional Completely Degenerate Parabolic Equation (`arXiv:2612.09809`)

- **Cycle:** `#2835` | **Contrib:** `#23225` | **Sweep:** `#25736`
- **Opportunity ID:** `OPP-2026-12-10-25641`
- **Domain:** `Partial Differential Equations & Control Theory, Degenerate Parabolic Equations (math.AP, math.OC)`
- **Python Verifier (`-W error`):** [`verify_degenerate_parabolic_control.py`](./verify_degenerate_parabolic_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e55083b551685f049a9ec4db2d8fcede4fc79e2ded831a4bee269e91d6f0cada`
- **Lean 4.36.0 Module:** [`DegenerateParabolicControl.lean`](./DegenerateParabolicControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Hardy constants 4/(alpha-1)^2 ([100,64,16,64/9,400/81]) strictly antitone on (1,2), boundary reflection involution on (0, delta) -> (delta, 2*delta), and weighted H^1 double triangle bound.

- Verified 3 exact-Q suites covering Hardy-type degeneracy weights, reflection map bounds across x2=delta, and weighted H^1 inner products
- Formalized 20 Init-only Lean 4.36.0 theorems including reflection_involutive, l2_double_triangle_ineq, and alpha_critical_interval (ALL_ZERO_BAD)

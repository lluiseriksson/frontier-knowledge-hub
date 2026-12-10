# Stability of Lagrangian shrinking surfaces (`arXiv:2612.09721`)

- **Cycle:** `#2840` | **Contrib:** `#23230` | **Sweep:** `#25741`
- **Opportunity ID:** `OPP-2026-12-10-25646`
- **Domain:** `Differential Geometry & Mean Curvature Flow, Lagrangian Shrinkers (math.DG)`
- **Python Verifier (`-W error`):** [`verify_lagrangian_shrinkers.py`](./verify_lagrangian_shrinkers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f7d000b6ff5b67aa4318aea7290767455e7c0dede30b927a9c285bf8e83ba676`
- **Lean 4.36.0 Module:** [`LagrangianShrinkerStability.lean`](./LagrangianShrinkerStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cylindrical shrinker second-fundamental identity p^2*cosh^2 - q^2*sinh^2 = (p-q)*omega + p*q, exact trace mean curvature tr_g(A) = 1/(2*omega), and F-instability integrand -1 < 0.

- Verified 3 exact-Q suites covering hyperbolic Pythagorean cancellation, mean curvature trace collapse across Mobius shrinker charts, and normal inner product <J nabla f, H>
- Formalized 20 Init-only Lean 4.36.0 theorems including second_ff_cosh_sinh_identity, trace_curvature_numerator_collapse, and omega_pos_when_pq_pos (ALL_ZERO_BAD)

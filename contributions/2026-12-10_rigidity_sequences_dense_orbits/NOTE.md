# Rigidity sequences with dense orbits (`arXiv:2612.15459`)

- **Cycle:** `#3386` | **Contrib:** `#26756` | **Sweep:** `#29847`
- **Opportunity ID:** `OPP-2026-12-10-29752`
- **Domain:** `Dynamical Systems (math.DS)`
- **Python Verifier (`-W error`):** [`verify_rigidity_sequences_dense_orbits.py`](./verify_rigidity_sequences_dense_orbits.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f8773e2c0c168abb2e830781cac197c7f2d6a3976fe80e99cf2e0bf4b07d9be9`
- **Lean 4.36.0 Module:** [`RigiditySequencesDenseOrbits.lean`](./RigiditySequencesDenseOrbits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Stepin partial-mixing convex envelope between mu(A)*mu(B) and mu(A cap B) (0.eq:Stepin), Z/12Z shift simultaneous mixing overlap & rigidity return witnesses, and Z/6Z x Z/6Z Cartesian decoupling (0.lem:Non-whirly).

- Verified 3 exact ergodic-theory suites confirming Stepin mixing convexity bounds, cyclic simultaneous overlap/rigidity witnesses, and factor decoupling
- Formalized 20 Init-only Lean 4.36.0 theorems including stepin_mixing_lower, stepin_mixing_upper, and measure_intersection_bounded (ALL_ZERO_BAD)

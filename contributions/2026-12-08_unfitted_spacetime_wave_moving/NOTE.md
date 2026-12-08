# Unfitted Space-Time Methods for the First-Order Wave System on Moving Domains (`arXiv:2612.11422`)

- **Cycle:** `#1824` | **Contrib:** `#18335` | **Sweep:** `#19831`
- **Opportunity ID:** `OPP-2026-12-08-19861`
- **Domain:** `Numerical PDEs & Space-Time FEM (math.NA)`
- **Python Verifier (`-W error`):** [`verify_unfitted_spacetime_wave_moving.py`](./verify_unfitted_spacetime_wave_moving.py) — `CHECKS=19`, `OVERALL: ALL PASS`, `CERT_SHA256=d2d6df294613c8c97e5ee351fa2b0eb337ec60aecf109cc973c4722288e119e0`
- **Lean 4.36.0 Module:** [`lean/UnfittedSpacetimeWaveMoving.lean`](./lean/UnfittedSpacetimeWaveMoving.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves integration-by-parts skew-symmetry (AU,V) + (U,AV) = boundary flux, inverse space-time trace inequalities ||U_+||^2 + ||U_-||^2 <= 8 dt^{-1} ||U||^2, and ghost-penalty stabilization.

- Verified exact Q polynomial integration-by-parts identities on [0,1], space-time slab endpoint trace bounds <= 8 dt^{-1}, time-derivative inverse estimates <= 12 dt^{-2}, and commutators
- Formalized 20 Init-only Lean 4.36.0 theorems for skew-symmetric flux cancellation, inverse trace vs time-derivative hierarchy (8 <= 12), and ghost-norm monotonicity (ALL_ZERO_BAD)

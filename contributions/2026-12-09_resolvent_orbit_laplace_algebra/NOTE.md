# Nonexistence of periodic orbits of (alpha,beta)-resolvent families (`arXiv:2612.10284`)

- **Cycle:** `#2628` | **Contrib:** `#21863` | **Sweep:** `#24194`
- **Opportunity ID:** `OPP-2026-12-09-24099`
- **Domain:** `Analysis of PDEs, Operator Resolvent Families (math.AP)`
- **Python Verifier (`-W error`):** [`verify_resolvent_orbit_laplace_algebra.py`](./verify_resolvent_orbit_laplace_algebra.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ded938035b720404f68984fbd2f8f2f1829446477ff5f895fc634c3381c7bd77`
- **Lean 4.36.0 Module:** [`lean/ResolventOrbitLaplaceAlgebra.lean`](./lean/ResolventOrbitLaplaceAlgebra.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies operator resolvent split A*(lam I - A)^(-1) = lam*(lam I - A)^(-1) - I, first resolvent identity, and periodic Laplace geometric series.

- Verified 3 exact-Q 2x2 matrix resolvent identity, finite geometric periodic Laplace tail (3/2), and first resolvent duality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including resolvent_split_scalar, first_resolvent_scalar, and geom_series_step (ALL_ZERO_BAD)

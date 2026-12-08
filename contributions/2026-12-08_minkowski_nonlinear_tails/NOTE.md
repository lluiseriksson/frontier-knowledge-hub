# Nonlinear gravitational tails of Minkowski spacetime: mimickers, spacetime formulae, and the curvature origin of second-order black hole tails (`arXiv:2612.11693`)

- **Cycle:** `#2011` | **Contrib:** `#18522` | **Sweep:** `#20018`
- **Opportunity ID:** `OPP-2026-12-08-20048`
- **Domain:** `General Relativity & Gravitational Wave Tails (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_minkowski_nonlinear_tails.py`](./verify_minkowski_nonlinear_tails.py) — `CHECKS=56`, `OVERALL: ALL PASS`, `CERT_SHA256=6e4159fd8b2035f8629a193c44eaf547dd7d2158612584f36d4ecbcfc41332d1`
- **Lean 4.36.0 Module:** [`lean/MinkowskiNonlinearTails.lean`](./lean/MinkowskiNonlinearTails.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Regge-Wheeler centrifugal annihilation l(l+1) - k(k+1) = (l-k)(l+k+1) at k = l and exact null-coordinate retarded tail polynomials F_0, F_1.

- Verified 56 exact rational Regge-Wheeler radial operator actions and light-cone null-coordinate tail polynomials in v=t+r, u=t-r
- Formalized 20 Init-only Lean 4.36.0 theorems including multipoleDiff_factor, multipoleDiff_nonneg, and minkInterval_factored (ALL_ZERO_BAD)

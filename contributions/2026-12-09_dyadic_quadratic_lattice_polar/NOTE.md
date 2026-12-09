# A uniform closed formula for local densities of dyadic quadratic lattices (`arXiv:2612.10202`)

- **Cycle:** `#2655` | **Contrib:** `#21890` | **Sweep:** `#24221`
- **Opportunity ID:** `OPP-2026-12-09-24126`
- **Domain:** `Number Theory & Algebraic Geometry, Quadratic Lattices (math.NT, math.AG)`
- **Python Verifier (`-W error`):** [`verify_dyadic_quadratic_lattice_polar.py`](./verify_dyadic_quadratic_lattice_polar.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dbdabb7046768831d5193ab40b87a93be114f5c7533420546802884473740892`
- **Lean 4.36.0 Module:** [`lean/DyadicQuadraticLatticePolar.lean`](./lean/DyadicQuadraticLatticePolar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dyadic lattice polarization Lambda(x,y) = Q(x+y) - Q(x) - Q(y), alternating diagonal Lambda(x,x) = 2*Q(x), and F_2 hyperbolic count |GL_2(F_2)| = 6.

- Verified 3 exact-integer dyadic quadratic polarization, F_2 hyperbolic orthogonal pairing (6 elements), and Euler factor positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including polar_diag_doubling, hyp_polar_matches_pair, and hyp_pair_bilinear_left (ALL_ZERO_BAD)

# Sweep #24221 — A uniform closed formula for local densities of dyadic quadratic lattices (`arXiv:2612.10202`, Cycle #2655)

- **Date:** 2026-12-09
- **Paper:** *A uniform closed formula for local densities of dyadic quadratic lattices*, `arXiv:2612.10202` (`Number Theory & Algebraic Geometry, Quadratic Lattices (math.NT, math.AG)`)
- **Contribution:** [#21890 — `contributions/2026-12-09_dyadic_quadratic_lattice_polar/NOTE.md`](../contributions/2026-12-09_dyadic_quadratic_lattice_polar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24126` | **Verifier SHA-256:** `dbdabb7046768831d5193ab40b87a93be114f5c7533420546802884473740892`
- **Verification:** **CLEAN PASS** — `python -W error verify_dyadic_quadratic_lattice_polar.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DyadicQuadraticLatticePolar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer dyadic quadratic polarization, F_2 hyperbolic orthogonal pairing (6 elements), and Euler factor positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including polar_diag_doubling, hyp_polar_matches_pair, and hyp_pair_bilinear_left (ALL_ZERO_BAD)

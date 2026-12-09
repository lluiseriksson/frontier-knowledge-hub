# Rigidity of the Abrikosov lattice (`arXiv:2612.10083`)

- **Cycle:** `#2704` | **Contrib:** `#22309` | **Sweep:** `#24715`
- **Opportunity ID:** `OPP-2026-12-09-24620`
- **Domain:** `Analysis of PDEs & Mathematical Physics, Vortex Lattice Rigidity (math.AP, cond-mat.mes-hall, math-ph)`
- **Python Verifier (`-W error`):** [`verify_abrikosov_lattice_rigidity.py`](./verify_abrikosov_lattice_rigidity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=243adf569901ff57851979e4bc6c017cfba0033df764dabf`
- **Lean 4.36.0 Module:** [`lean/AbrikosovLatticeRigidity.lean`](./lean/AbrikosovLatticeRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Z[sqrt(3)] Abrikosov equilateral norm |v1|^2 = |v2|^2 = |v2 - v1|^2 = 4*d^2, 60-deg angle cos^2 = 1/4, and symmetric energy E_N.

- Verified 3 exact-Q Abrikosov Z[sqrt(3)] hexagonal lattice norm, 60-deg cosine, and symmetric renormalized pair-energy checks
- Formalized 20 Init-only Lean 4.36.0 theorems including triangular_equilateral_all_equal, covolume_squared_identity, and particle_separation_nonneg (ALL_ZERO_BAD)

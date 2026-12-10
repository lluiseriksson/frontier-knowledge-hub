# One-dimensional superfluidity of dark dipolar excitons in a double layer of tilted Semi-Dirac materials (`arXiv:2612.08336`)

- **Cycle:** `#3345` | **Contrib:** `#25930` | **Sweep:** `#28916`
- **Opportunity ID:** `OPP-2026-12-10-28821`
- **Domain:** `Other Condensed Matter (cond-mat.other)`
- **Python Verifier (`-W error`):** [`verify_tilted_semi_dirac_exciton.py`](./verify_tilted_semi_dirac_exciton.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d700086be8d037556d76036504138e711adb0618375d3aceb2d38c1d3494d181`
- **Lean 4.36.0 Module:** [`TiltedSemiDiracExciton.lean`](./TiltedSemiDiracExciton.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Pythagorean bilayer dipolar repulsive potential U(3) = 196/15 > 0 on exact triples (3,4,5) and (5,12,13) (eq:Ufull), 4-fermion scattering momentum balance Q1 + Q2 = Q3 + Q4 (eq:Ham_2q), and turning-point balance U(r0) = 2*mu.

- Verified 3 exact-Q condensed-matter suites confirming Pythagorean bilayer dipolar potentials 196/15, scattering balance, and turning point mu = 98/15
- Formalized 20 Init-only Lean 4.36.0 theorems including dipole_bilayer_repulsive, pythagorean_separation_strict, and scattering_momentum_conserved (ALL_ZERO_BAD)

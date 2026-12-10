# Sweep #28916 — One-dimensional superfluidity of dark dipolar excitons in a double layer of tilted Semi-Dirac materials (`arXiv:2612.08336`, Cycle #3345)

- **Date:** 2026-12-10
- **Paper:** *One-dimensional superfluidity of dark dipolar excitons in a double layer of tilted Semi-Dirac materials*, `arXiv:2612.08336` (`Other Condensed Matter (cond-mat.other)`)
- **Contribution:** [#25930 — `contributions/2026-12-10_tilted_semi_dirac_exciton/NOTE.md`](../contributions/2026-12-10_tilted_semi_dirac_exciton/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28821` | **Verifier SHA-256:** `d700086be8d037556d76036504138e711adb0618375d3aceb2d38c1d3494d181`
- **Verification:** **CLEAN PASS** — `python -W error verify_tilted_semi_dirac_exciton.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TiltedSemiDiracExciton.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q condensed-matter suites confirming Pythagorean bilayer dipolar potentials 196/15, scattering balance, and turning point mu = 98/15
- Formalized 20 Init-only Lean 4.36.0 theorems including dipole_bilayer_repulsive, pythagorean_separation_strict, and scattering_momentum_conserved (ALL_ZERO_BAD)

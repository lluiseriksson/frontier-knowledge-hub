# Sweep #24200 — Non-relativistic expansion of the Dirac equation with axially deformed scalar and vector potentials by the reconstituted Foldy-Wouthuysen transformation (`arXiv:2612.10268`, Cycle #2634)

- **Date:** 2026-12-09
- **Paper:** *Non-relativistic expansion of the Dirac equation with axially deformed scalar and vector potentials by the reconstituted Foldy-Wouthuysen transformation*, `arXiv:2612.10268` (`Nuclear & Mathematical Physics, Foldy-Wouthuysen Dirac Expansion (nucl-th, math-ph, quant-ph)`)
- **Contribution:** [#21869 — `contributions/2026-12-09_dirac_foldy_wouthuysen_axial/NOTE.md`](../contributions/2026-12-09_dirac_foldy_wouthuysen_axial/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24105` | **Verifier SHA-256:** `3d344470cc9b3b103339195749fd7f4a844bbfb87280c0881a642e19205f98a5`
- **Verification:** **CLEAN PASS** — `python -W error verify_dirac_foldy_wouthuysen_axial.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiracFoldyWouthuysenAxial.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q reconstituted Foldy-Wouthuysen Sigma.(grad V x grad S) spin-orbit, M* = M + S positivity, and axial cylindrical Wronskian checks
- Formalized 20 Init-only Lean 4.36.0 theorems including fw_spin_orbit_sum_diff_equivalence, dot_cross_orthogonal_left, and axial_cross_z_zero (ALL_ZERO_BAD)

# Non-relativistic expansion of the Dirac equation with axially deformed scalar and vector potentials by the reconstituted Foldy-Wouthuysen transformation (`arXiv:2612.10268`)

- **Cycle:** `#2634` | **Contrib:** `#21869` | **Sweep:** `#24200`
- **Opportunity ID:** `OPP-2026-12-09-24105`
- **Domain:** `Nuclear & Mathematical Physics, Foldy-Wouthuysen Dirac Expansion (nucl-th, math-ph, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_dirac_foldy_wouthuysen_axial.py`](./verify_dirac_foldy_wouthuysen_axial.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3d344470cc9b3b103339195749fd7f4a844bbfb87280c0881a642e19205f98a5`
- **Lean 4.36.0 Module:** [`lean/DiracFoldyWouthuysenAxial.lean`](./lean/DiracFoldyWouthuysenAxial.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FW spin-orbit curl equivalence (grad(V+S) x grad(V-S) = -2(grad V x grad S)), orthogonality, and axial Wronskian invariance.

- Verified 3 exact-Q reconstituted Foldy-Wouthuysen Sigma.(grad V x grad S) spin-orbit, M* = M + S positivity, and axial cylindrical Wronskian checks
- Formalized 20 Init-only Lean 4.36.0 theorems including fw_spin_orbit_sum_diff_equivalence, dot_cross_orthogonal_left, and axial_cross_z_zero (ALL_ZERO_BAD)

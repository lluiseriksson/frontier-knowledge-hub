# Sweep #19864 — Vorticity observations and quantitative rigidity for quasi-Einstein structures with a negative (`arXiv:2612.11314`, Cycle #1857)

- **Date:** 2026-12-08
- **Paper:** *Vorticity observations and quantitative rigidity for quasi-Einstein structures with a negative*, `arXiv:2612.11314` (`Analysis of PDEs & Geometric Flows (math.AP)`)
- **Contribution:** [#18368 — `contributions/2026-12-08_quasi_einstein_vorticity_rigidity/NOTE.md`](../contributions/2026-12-08_quasi_einstein_vorticity_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19894` | **Verifier SHA-256:** `b24ae7a75d7a82b6f12e6d519ff9659c2e7f71d727c463b872962234386c21dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasi_einstein_vorticity_rigidity.py` -> `CHECKS=44`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasiEinsteinVorticityRigidity.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q scalar Bianchi balance m^2 P_m F + m delta eta = (m+2) delta(iota_X Omega), stationary density sum=1, and Q > n Sobolev threshold for n=3,4
- Formalized 20 Init-only Lean 4.36.0 theorems for m-dimensional vorticity Bianchi scaling, zero-residual reduction, and Sobolev gap positivity (ALL_ZERO_BAD)

# Vorticity observations and quantitative rigidity for quasi-Einstein structures with a negative (`arXiv:2612.11314`)

- **Cycle:** `#1857` | **Contrib:** `#18368` | **Sweep:** `#19864`
- **Opportunity ID:** `OPP-2026-12-08-19894`
- **Domain:** `Analysis of PDEs & Geometric Flows (math.AP)`
- **Python Verifier (`-W error`):** [`verify_quasi_einstein_vorticity_rigidity.py`](./verify_quasi_einstein_vorticity_rigidity.py) — `CHECKS=44`, `OVERALL: ALL PASS`, `CERT_SHA256=b24ae7a75d7a82b6f12e6d519ff9659c2e7f71d727c463b872962234386c21dc`
- **Lean 4.36.0 Module:** [`lean/QuasiEinsteinVorticityRigidity.lean`](./lean/QuasiEinsteinVorticityRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes first-order vorticity Bianchi law delta Omega + (1+2/m) iota_X Omega = -m dF + 2 F X^b + eta and stationary Fokker-Planck density normalization.

- Verified exact Q scalar Bianchi balance m^2 P_m F + m delta eta = (m+2) delta(iota_X Omega), stationary density sum=1, and Q > n Sobolev threshold for n=3,4
- Formalized 20 Init-only Lean 4.36.0 theorems for m-dimensional vorticity Bianchi scaling, zero-residual reduction, and Sobolev gap positivity (ALL_ZERO_BAD)

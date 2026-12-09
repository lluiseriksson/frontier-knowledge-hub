# Failure of time almost periodicity for the defocusing cubic NLS with smooth limit-periodic initial data (`arXiv:2612.10534`)

- **Cycle:** `#2546` | **Contrib:** `#21436` | **Sweep:** `#23667`
- **Opportunity ID:** `OPP-2026-12-09-23572`
- **Domain:** `Integrable PDEs, Defocusing Cubic NLS & Birkhoff Coordinates (math.AP)`
- **Python Verifier (`-W error`):** [`verify_defocusing_nls_birkhoff.py`](./verify_defocusing_nls_birkhoff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=821b2acf048ce9518cd2493b8c0c94de32f5e00bc42edc7ab450eb51666b9728`
- **Lean 4.36.0 Module:** [`lean/DefocusingNlsBirkhoff.lean`](./lean/DefocusingNlsBirkhoff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Poisson bracket skew symmetry {F,G} = -{G,F}, Hamiltonian positivity |dq/dx|^2 + |q|^4 >= 0, and Frechet C^k metric tail cap.

- Verified 3 exact-Q Poisson skew symmetry, defocusing NLS Hamiltonian nonnegativity, and Frechet C^k truncation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including poisson_skew_symm, quartic_modulus_nonneg, and frechet_min_cap (ALL_ZERO_BAD)

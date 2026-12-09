# Exploring Exotic UV Completions via TTbar Perturbations (`arXiv:2612.10700`)

- **Cycle:** `#2471` | **Contrib:** `#20976` | **Sweep:** `#23147`
- **Opportunity ID:** `OPP-2026-12-09-22673`
- **Domain:** `TTbar Deformations, Hyperbolic Mass-Shell & Hagedorn Regimes (hep-th, math-ph)`
- **Python Verifier (`-W error`):** [`verify_ttbar_hagedorn_dispersion.py`](./verify_ttbar_hagedorn_dispersion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=809cbaee74a272bb705e232e55175abfddb3c8b3e302a6d05a9d0d96a50aafb6`
- **Lean 4.36.0 Module:** [`lean/TtbarHagedornDispersion.lean`](./lean/TtbarHagedornDispersion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational hyperbolic boost mass-shell e^2 - p^2 = M^2, Casimir free-energy scaling, and difference-of-squares rapidity identity.

- Verified 3 exact-Q rational rapidity mass-shell e^2 - p^2 = M^2, UV Casimir R*E(R) scaling, and hyperbolic boost checks
- Formalized 20 Init-only Lean 4.36.0 theorems including boost_param_identity, mass_shell_nonneg_from_abs, and mass_shell_scale (ALL_ZERO_BAD)

# Evidence for a relativistic dipole in galaxy clustering on linear scales (`arXiv:2612.09545`)

- **Cycle:** `#2913` | **Contrib:** `#23678` | **Sweep:** `#26259`
- **Opportunity ID:** `OPP-2026-12-10-26164`
- **Domain:** `Cosmology & Large-Scale Structure (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_relativistic_dipole.py`](./verify_relativistic_dipole.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0dd45ae7f8c22cd459fff18d1d7178803a0393ba3172d5c7c307cc1e811dffd1`
- **Lean 4.36.0 Module:** [`RelativisticDipoleClustering.lean`](./RelativisticDipoleClustering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies relativistic clustering dipole antisymmetry C_rel(F, B) + C_rel(B, F) = 0 eq:linear-dipole, exact inverse-variance amplitude estimators A_k eq:Ak, RIC perturbation linearity, and linear interpolation convexity.

- Verified 3 exact-Q suites covering tracer-swap dipole antisymmetry, 4-bin estimator unbiasedness A_comb == A_true, and RIC multiplicative perturbation identities
- Formalized 20 Init-only Lean 4.36.0 theorems including c_rel_antisymmetric, linear_interpolation_convex, and ric_linear_perturbation_law (ALL_ZERO_BAD)

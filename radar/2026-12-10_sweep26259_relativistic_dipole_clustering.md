# Sweep #26259 — Evidence for a relativistic dipole in galaxy clustering on linear scales (`arXiv:2612.09545`, Cycle #2913)

- **Date:** 2026-12-10
- **Paper:** *Evidence for a relativistic dipole in galaxy clustering on linear scales*, `arXiv:2612.09545` (`Cosmology & Large-Scale Structure (astro-ph.CO)`)
- **Contribution:** [#23678 — `contributions/2026-12-10_relativistic_dipole_clustering/NOTE.md`](../contributions/2026-12-10_relativistic_dipole_clustering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26164` | **Verifier SHA-256:** `0dd45ae7f8c22cd459fff18d1d7178803a0393ba3172d5c7c307cc1e811dffd1`
- **Verification:** **CLEAN PASS** — `python -W error verify_relativistic_dipole.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RelativisticDipoleClustering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering tracer-swap dipole antisymmetry, 4-bin estimator unbiasedness A_comb == A_true, and RIC multiplicative perturbation identities
- Formalized 20 Init-only Lean 4.36.0 theorems including c_rel_antisymmetric, linear_interpolation_convex, and ric_linear_perturbation_law (ALL_ZERO_BAD)

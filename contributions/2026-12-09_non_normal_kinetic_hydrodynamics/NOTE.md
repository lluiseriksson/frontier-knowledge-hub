# Hydrodynamic Universality Classes in Non-Normal Kinetic Theory (`arXiv:2612.10150`)

- **Cycle:** `#2673` | **Contrib:** `#21908` | **Sweep:** `#24239`
- **Opportunity ID:** `OPP-2026-12-09-24144`
- **Domain:** `High Energy Theory & Statistical Mechanics, Non-Normal Kinetic Theory (hep-th, cond-mat.stat-mech, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_non_normal_kinetic_hydrodynamics.py`](./verify_non_normal_kinetic_hydrodynamics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2cf00918b4d39d03264280c98781b62989362bf140997ed4de1271e048e279a8`
- **Lean 4.36.0 Module:** [`lean/NonNormalKineticHydrodynamics.lean`](./lean/NonNormalKineticHydrodynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hermitian/anti-Hermitian split sigma = sigma_s + sigma_a, free-energy dissipation decoupling (Psi, sigma Psi) = (Psi, sigma_s Psi), and resolvent.

- Verified 3 exact-Q 2x2 non-normal kinetic collision operators, skew quadratic annihilation (Psi, sigma_a Psi) = 0, and diffusion resolvent
- Formalized 20 Init-only Lean 4.36.0 theorems including herm_anti_decomposition, skew_quadratic_form_vanishes, and free_energy_dissipation_nonneg (ALL_ZERO_BAD)

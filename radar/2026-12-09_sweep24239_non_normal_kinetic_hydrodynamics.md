# Sweep #24239 — Hydrodynamic Universality Classes in Non-Normal Kinetic Theory (`arXiv:2612.10150`, Cycle #2673)

- **Date:** 2026-12-09
- **Paper:** *Hydrodynamic Universality Classes in Non-Normal Kinetic Theory*, `arXiv:2612.10150` (`High Energy Theory & Statistical Mechanics, Non-Normal Kinetic Theory (hep-th, cond-mat.stat-mech, nucl-th)`)
- **Contribution:** [#21908 — `contributions/2026-12-09_non_normal_kinetic_hydrodynamics/NOTE.md`](../contributions/2026-12-09_non_normal_kinetic_hydrodynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24144` | **Verifier SHA-256:** `2cf00918b4d39d03264280c98781b62989362bf140997ed4de1271e048e279a8`
- **Verification:** **CLEAN PASS** — `python -W error verify_non_normal_kinetic_hydrodynamics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonNormalKineticHydrodynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2x2 non-normal kinetic collision operators, skew quadratic annihilation (Psi, sigma_a Psi) = 0, and diffusion resolvent
- Formalized 20 Init-only Lean 4.36.0 theorems including herm_anti_decomposition, skew_quadratic_form_vanishes, and free_energy_dissipation_nonneg (ALL_ZERO_BAD)

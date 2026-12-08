# Sweep #20601 — Finite-Temperature Quartic Boson Stars in General Relativity (`arXiv:2612.11411`, Cycle #2149)

- **Date:** 2026-12-08
- **Paper:** *Finite-Temperature Quartic Boson Stars in General Relativity*, `arXiv:2612.11411` (`Relativistic Scalar Boson Stars & Thermal Stress Tensor (gr-qc, hep-ph)`)
- **Contribution:** [#18815 — `contributions/2026-12-08_finite_temp_boson_star_euler_lagrange/NOTE.md`](../contributions/2026-12-08_finite_temp_boson_star_euler_lagrange/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20631` | **Verifier SHA-256:** `de5f40623dca60f99a25fc02a23c582ec59431966be6183bcb0d0cdfd357b1c8`
- **Verification:** **CLEAN PASS** — `python -W error verify_finite_temp_boson_star_euler_lagrange.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiniteTempBosonStarEulerLagrange.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q relativistic scalar stress-energy profiles separating kinetic gradient energy and quartic thermal self-interaction
- Formalized 20 Init-only Lean 4.36.0 theorems including quarticV2_nonneg, energy_minus_press_eq_2v, and energy_plus_press_eq_2kin (ALL_ZERO_BAD)

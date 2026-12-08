# Finite-Temperature Quartic Boson Stars in General Relativity (`arXiv:2612.11411`)

- **Cycle:** `#2149` | **Contrib:** `#18815` | **Sweep:** `#20601`
- **Opportunity ID:** `OPP-2026-12-08-20631`
- **Domain:** `Relativistic Scalar Boson Stars & Thermal Stress Tensor (gr-qc, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_finite_temp_boson_star_euler_lagrange.py`](./verify_finite_temp_boson_star_euler_lagrange.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=de5f40623dca60f99a25fc02a23c582ec59431966be6183bcb0d0cdfd357b1c8`
- **Lean 4.36.0 Module:** [`lean/FiniteTempBosonStarEulerLagrange.lean`](./lean/FiniteTempBosonStarEulerLagrange.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quartic Klein-Gordon scalar potential V_2 >= 0 and exact anisotropic thermal stress-energy identities T^0_0 - T^1_1 = 2V and T^0_0 + T^1_1 = 2K.

- Verified 3 exact-Q relativistic scalar stress-energy profiles separating kinetic gradient energy and quartic thermal self-interaction
- Formalized 20 Init-only Lean 4.36.0 theorems including quarticV2_nonneg, energy_minus_press_eq_2v, and energy_plus_press_eq_2kin (ALL_ZERO_BAD)

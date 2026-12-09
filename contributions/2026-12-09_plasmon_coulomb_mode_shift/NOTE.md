# Anomalous plasmon mode shifts induced by varying nonlocal Coulomb interaction (`arXiv:2612.10762`)

- **Cycle:** `#2438` | **Contrib:** `#20564` | **Sweep:** `#22670`
- **Opportunity ID:** `OPP-2026-12-09-22260`
- **Domain:** `Nonlocal Coulomb Interaction & Plasmon Mode Shift Monotonicity (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_plasmon_coulomb_mode_shift.py`](./verify_plasmon_coulomb_mode_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f99bdbbf206b041fa1f4adbe61afdadbcca665a0e1da7649a3343db4bc265e39`
- **Lean 4.36.0 Module:** [`lean/PlasmonCoulombModeShift.lean`](./lean/PlasmonCoulombModeShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies local Hubbard decomposition <rho|dV/dg|rho> = sum U_i |rho_i|^2 > 0, strict plasmon shift monotonicity, and dielectric kernel duality.

- Verified 3 exact-Q local Rayleigh positivity, dielectric zero-mode residual, and inverse-susceptibility kernel duality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including loc_form_pos_left, total_form_strict_shift, and kernel_mul_chi_eq_dielec (ALL_ZERO_BAD)

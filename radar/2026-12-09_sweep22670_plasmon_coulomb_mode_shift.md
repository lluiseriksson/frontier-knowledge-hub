# Sweep #22670 — Anomalous plasmon mode shifts induced by varying nonlocal Coulomb interaction (`arXiv:2612.10762`, Cycle #2438)

- **Date:** 2026-12-09
- **Paper:** *Anomalous plasmon mode shifts induced by varying nonlocal Coulomb interaction*, `arXiv:2612.10762` (`Nonlocal Coulomb Interaction & Plasmon Mode Shift Monotonicity (cond-mat.mes-hall)`)
- **Contribution:** [#20564 — `contributions/2026-12-09_plasmon_coulomb_mode_shift/NOTE.md`](../contributions/2026-12-09_plasmon_coulomb_mode_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22260` | **Verifier SHA-256:** `f99bdbbf206b041fa1f4adbe61afdadbcca665a0e1da7649a3343db4bc265e39`
- **Verification:** **CLEAN PASS** — `python -W error verify_plasmon_coulomb_mode_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PlasmonCoulombModeShift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q local Rayleigh positivity, dielectric zero-mode residual, and inverse-susceptibility kernel duality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including loc_form_pos_left, total_form_strict_shift, and kernel_mul_chi_eq_dielec (ALL_ZERO_BAD)

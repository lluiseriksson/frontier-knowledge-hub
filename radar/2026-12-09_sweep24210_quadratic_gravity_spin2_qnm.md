# Sweep #24210 — Polar quasinormal modes and quasibound states of black holes in quadratic gravity (`arXiv:2612.10236`, Cycle #2644)

- **Date:** 2026-12-09
- **Paper:** *Polar quasinormal modes and quasibound states of black holes in quadratic gravity*, `arXiv:2612.10236` (`General Relativity and Quantum Cosmology (gr-qc, hep-th)`)
- **Contribution:** [#21879 — `contributions/2026-12-09_quadratic_gravity_spin2_qnm/NOTE.md`](../contributions/2026-12-09_quadratic_gravity_spin2_qnm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24115` | **Verifier SHA-256:** `d228114cbc6ce6eb8cd51231fa20cd64f77eaeb6f624789916a686578a9b6eb2`
- **Verification:** **CLEAN PASS** — `python -W error verify_quadratic_gravity_spin2_qnm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuadraticGravitySpin2Qnm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Jordan-frame mass duality mu^2/m0^2 = 3*beta/alpha, conformal balance mu^2 = m0^2 = 5/6, and Fierz-Pauli traceless potential checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_balance_trace_zero, degenerate_mass_at_conformal, and aux_scalar_pot_strict_pos_excited (ALL_ZERO_BAD)

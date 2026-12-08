# Sweep #19995 — Decay of pressure fluctuations in the hard sphere collision integral (`arXiv:2612.11553`, Cycle #1988)

- **Date:** 2026-12-08
- **Paper:** *Decay of pressure fluctuations in the hard sphere collision integral*, `arXiv:2612.11553` (`Kinetic Theory & Statistical Mechanics (cond-mat.stat-mech)`)
- **Contribution:** [#18499 — `contributions/2026-12-08_hard_sphere_pressure_decay/NOTE.md`](../contributions/2026-12-08_hard_sphere_pressure_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20025` | **Verifier SHA-256:** `08dbe172d88c2c0a05fcd7650d088067147329bfc45b14f8cb67b1c0edb5c9d1`
- **Verification:** **CLEAN PASS** — `python -W error verify_hard_sphere_pressure_decay.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HardSpherePressureDecay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q unit-sphere normal collisions, Boltzmann pairwise mean conservation sum_i C_i[p]=0, and variance damping <= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including collision_momentum_conserved, pairColl_dissipation_form, and kinetic_jump_identity (ALL_ZERO_BAD)

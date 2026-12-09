# Sweep #24201 — Chaotic tumbling of a dielectric spheroid driven by optical radiative forces (`arXiv:2612.10260`, Cycle #2635)

- **Date:** 2026-12-09
- **Paper:** *Chaotic tumbling of a dielectric spheroid driven by optical radiative forces*, `arXiv:2612.10260` (`Optics & Nonlinear Dynamics, Optical Radiative Torque (physics.optics)`)
- **Contribution:** [#21870 — `contributions/2026-12-09_spheroid_optical_tumbling_torque/NOTE.md`](../contributions/2026-12-09_spheroid_optical_tumbling_torque/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24106` | **Verifier SHA-256:** `7ebb6e32fd01d4efc2609f53c256a70bcd8bbbc3ba11a5b97f4064dd24fab589`
- **Verification:** **CLEAN PASS** — `python -W error verify_spheroid_optical_tumbling_torque.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpheroidOpticalTumblingTorque.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q damping discriminant b^2 - 4, modulated radiative torque bounds, and negative energy dissipation power checks
- Formalized 20 Init-only Lean 4.36.0 theorems including power_nonpos, power_strict_neg, and critical_eight_prod (ALL_ZERO_BAD)

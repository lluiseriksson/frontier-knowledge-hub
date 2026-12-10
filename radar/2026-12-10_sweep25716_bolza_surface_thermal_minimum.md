# Sweep #25716 — Is the most symmetric genus-two surface a thermal minimum? A certified answer from the Selberg trace formula (`arXiv:2612.09841`, Cycle #2815)

- **Date:** 2026-12-10
- **Paper:** *Is the most symmetric genus-two surface a thermal minimum? A certified answer from the Selberg trace formula*, `arXiv:2612.09841` (`Spectral Geometry & Thermal QFT, Selberg Trace on Genus-2 Surfaces (hep-th, math-ph, math.SP)`)
- **Contribution:** [#23205 — `contributions/2026-12-10_bolza_surface_thermal_minimum/NOTE.md`](../contributions/2026-12-10_bolza_surface_thermal_minimum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25621` | **Verifier SHA-256:** `d22f782a71c7c312ef26e578a55fec983af06e9d45f4808ca4088c84c3085ac6`
- **Verification:** **CLEAN PASS** — `python -W error verify_bolza_selberg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BolzaThermalSelberg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q(sqrt(2))/Q suites covering Bolza octagon trigonometry, Gauss-Bonnet area 4*pi & R=-2 mass shifts, and thermal free-energy/entropy Hessian signs
- Formalized 20 Init-only Lean 4.36.0 theorems including qsqrt2_mul_comm_a, hessian_free_energy_neg, and thermal_dual_sign_opp (ALL_ZERO_BAD)

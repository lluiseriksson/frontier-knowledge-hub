# Sweep #21142 — Beyond concentration polarization in ultrafiltration: phase separation, hysteresis, and the limiting flux (`arXiv:2612.11189`, Cycle #2245)

- **Date:** 2026-12-08
- **Paper:** *Beyond concentration polarization in ultrafiltration: phase separation, hysteresis, and the limiting flux*, `arXiv:2612.11189` (`Membrane Ultrafiltration & Flory-Huggins Thermodynamics (cond-mat.soft, physics.flu-dyn)`)
- **Contribution:** [#19181 — `contributions/2026-12-08_ultrafiltration_flory_osmotic_pressure/NOTE.md`](../contributions/2026-12-08_ultrafiltration_flory_osmotic_pressure/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21172` | **Verifier SHA-256:** `d809092db05e9b9ec35feef7c4c38c7ba3e5805a1e03947c06d55788384c9c42`
- **Verification:** **CLEAN PASS** — `python -W error verify_ultrafiltration_flory_osmotic_pressure.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UltrafiltrationFloryOsmoticPressure.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Flory-Huggins ultrafiltration regimes confirming quadratic osmotic virial collapse and advection mass conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including fhOsmotic_eq_closed, fhOsmotic_diff_eq, and fhChemPot_antisym_half (ALL_ZERO_BAD)

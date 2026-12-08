# Beyond concentration polarization in ultrafiltration: phase separation, hysteresis, and the limiting flux (`arXiv:2612.11189`)

- **Cycle:** `#2245` | **Contrib:** `#19181` | **Sweep:** `#21142`
- **Opportunity ID:** `OPP-2026-12-08-21172`
- **Domain:** `Membrane Ultrafiltration & Flory-Huggins Thermodynamics (cond-mat.soft, physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_ultrafiltration_flory_osmotic_pressure.py`](./verify_ultrafiltration_flory_osmotic_pressure.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d809092db05e9b9ec35feef7c4c38c7ba3e5805a1e03947c06d55788384c9c42`
- **Lean 4.36.0 Module:** [`lean/UltrafiltrationFloryOsmoticPressure.lean`](./lean/UltrafiltrationFloryOsmoticPressure.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Flory-Huggins interaction osmotic pressure identity Pi_chi = psi f_chi'(psi) - f_chi(psi) = -chi psi^2 and coexistence jump factoring.

- Verified 3 exact-Q Flory-Huggins ultrafiltration regimes confirming quadratic osmotic virial collapse and advection mass conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including fhOsmotic_eq_closed, fhOsmotic_diff_eq, and fhChemPot_antisym_half (ALL_ZERO_BAD)

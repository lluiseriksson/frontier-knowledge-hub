# Sweep #19933 — Thermal Envelopes for Quantum Fisher Information: Static-Correlator Bounds and Thermodynamic Applications (`arXiv:2612.10986`, Cycle #1926)

- **Date:** 2026-12-08
- **Paper:** *Thermal Envelopes for Quantum Fisher Information: Static-Correlator Bounds and Thermodynamic Applications*, `arXiv:2612.10986` (`Quantum Metrology & Statistical Mechanics (quant-ph)`)
- **Contribution:** [#18437 — `contributions/2026-12-08_thermal_qfi_static_correlator_envelopes/NOTE.md`](../contributions/2026-12-08_thermal_qfi_static_correlator_envelopes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19963` | **Verifier SHA-256:** `8d347c4eb737b986675cb0bbb4f951cac42ff9421d86cafd709d3d9c5019f625`
- **Verification:** **CLEAN PASS** — `python -W error verify_thermal_qfi_static_correlator_envelopes.py` -> `CHECKS=58`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThermalQfiStaticCorrelatorEnvelopes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 58 exact-Q static-correlator hyperbolic identities at rational exp(2u) and sharp Taylor-bracketed Falk-Bruch bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for hyperbolic Pythagorean identities, Lambda second-derivative bracket 2880/7, and marginal variance bounds (ALL_ZERO_BAD)

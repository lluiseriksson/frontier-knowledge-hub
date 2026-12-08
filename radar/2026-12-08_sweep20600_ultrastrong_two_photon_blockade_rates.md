# Sweep #20600 — Two-Photon Blockade Beyond the Rotating-Wave Approximation (`arXiv:2612.11423`, Cycle #2148)

- **Date:** 2026-12-08
- **Paper:** *Two-Photon Blockade Beyond the Rotating-Wave Approximation*, `arXiv:2612.11423` (`Cavity QED & Ultrastrong Two-Photon Blockade (quant-ph)`)
- **Contribution:** [#18814 — `contributions/2026-12-08_ultrastrong_two_photon_blockade_rates/NOTE.md`](../contributions/2026-12-08_ultrastrong_two_photon_blockade_rates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20630` | **Verifier SHA-256:** `f751fdc27d654aeba5372461325cbbf822e87236533a9498a8dae3f04e4c265a`
- **Verification:** **CLEAN PASS** — `python -W error verify_ultrastrong_two_photon_blockade_rates.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UltrastrongTwoPhotonBlockadeRates.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q cavity-QED three-level dressed transition models with zero steady-state probability drift
- Formalized 20 Init-only Lean 4.36.0 theorems including rateNum_nonneg, detAbs_symm, and popDrift_trace_zero (ALL_ZERO_BAD)

# Sweep #26781 — PSyncNet-2D: Parameter-Conditioned FNO Experts with Self-Attention Fusion for Two-Dimensional Reservoir Flow Prediction (`arXiv:2612.09346`, Cycle #2990)

- **Date:** 2026-12-10
- **Paper:** *PSyncNet-2D: Parameter-Conditioned FNO Experts with Self-Attention Fusion for Two-Dimensional Reservoir Flow Prediction*, `arXiv:2612.09346` (`Machine Learning & Reservoir Flow Physics (cs.LG)`)
- **Contribution:** [#24135 — `contributions/2026-12-10_psyncnet_2d_flow/NOTE.md`](../contributions/2026-12-10_psyncnet_2d_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26686` | **Verifier SHA-256:** `448ea373597db0b4cf6aed02ff6a668634fcf3bb6140c5c60e95f20e5d29b1d8`
- **Verification:** **CLEAN PASS** — `python -W error verify_psyncnet_2d.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PSyncNetTwoDFlow.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Corey phase mobilities, multi-step rollout L2 error, and exact 4-point Parseval spectral energy conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including corey_water_monotone, corey_oil_antitone, and dft4_parseval_exact (ALL_ZERO_BAD)

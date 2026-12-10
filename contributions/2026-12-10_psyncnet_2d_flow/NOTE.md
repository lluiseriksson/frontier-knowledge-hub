# PSyncNet-2D: Parameter-Conditioned FNO Experts with Self-Attention Fusion for Two-Dimensional Reservoir Flow Prediction (`arXiv:2612.09346`)

- **Cycle:** `#2990` | **Contrib:** `#24135` | **Sweep:** `#26781`
- **Opportunity ID:** `OPP-2026-12-10-26686`
- **Domain:** `Machine Learning & Reservoir Flow Physics (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_psyncnet_2d.py`](./verify_psyncnet_2d.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=448ea373597db0b4cf6aed02ff6a668634fcf3bb6140c5c60e95f20e5d29b1d8`
- **Lean 4.36.0 Module:** [`PSyncNetTwoDFlow.lean`](./PSyncNetTwoDFlow.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-phase Corey relative permeability monotonicity eq:corey, saturation complementarity S_w + S_o = 1, rollout MSE nonnegativity eq:rollout_loss, and exact 4-point DFT Parseval energy conservation.

- Verified 3 exact-Q suites covering Corey phase mobilities, multi-step rollout L2 error, and exact 4-point Parseval spectral energy conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including corey_water_monotone, corey_oil_antitone, and dft4_parseval_exact (ALL_ZERO_BAD)

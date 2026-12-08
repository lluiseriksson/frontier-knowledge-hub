# Two-Photon Blockade Beyond the Rotating-Wave Approximation (`arXiv:2612.11423`)

- **Cycle:** `#2148` | **Contrib:** `#18814` | **Sweep:** `#20600`
- **Opportunity ID:** `OPP-2026-12-08-20630`
- **Domain:** `Cavity QED & Ultrastrong Two-Photon Blockade (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_ultrastrong_two_photon_blockade_rates.py`](./verify_ultrastrong_two_photon_blockade_rates.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=f751fdc27d654aeba5372461325cbbf822e87236533a9498a8dae3f04e4c265a`
- **Lean 4.36.0 Module:** [`lean/UltrastrongTwoPhotonBlockadeRates.lean`](./lean/UltrastrongTwoPhotonBlockadeRates.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies generalized Fermi golden-rule transition rates Gamma_{k->j} >= 0 and exact 3-level master-equation trace conservation sum dP_n/dt = 0.

- Verified 2 exact-Q cavity-QED three-level dressed transition models with zero steady-state probability drift
- Formalized 20 Init-only Lean 4.36.0 theorems including rateNum_nonneg, detAbs_symm, and popDrift_trace_zero (ALL_ZERO_BAD)

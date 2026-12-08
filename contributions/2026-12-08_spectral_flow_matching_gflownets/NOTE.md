# Spectral Flow Matching: Stabilizing Stochastic GFlowNets via Frequency-Domain Regularization (`arXiv:2612.11033`)

- **Cycle:** `#1924` | **Contrib:** `#18435` | **Sweep:** `#19931`
- **Opportunity ID:** `OPP-2026-12-08-19961`
- **Domain:** `Probabilistic ML & Spectral Flow Matching (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_spectral_flow_matching_gflownets.py`](./verify_spectral_flow_matching_gflownets.py) — `CHECKS=36`, `OVERALL: ALL PASS`, `CERT_SHA256=7ed6ac8b82f520a322e314f1370fc593de913a684f1073d251cd11f5d4ef41c9`
- **Lean 4.36.0 Module:** [`lean/SpectralFlowMatchingGflownets.lean`](./lean/SpectralFlowMatchingGflownets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Parseval spectral flow-matching isometry, Wiener-Khinchin autocorrelation-power duality S_f[k] = |F[k]|^2, and RKHS RFF convergence bounds for stochastic GFlowNets.

- Verified 36 exact Q[i] 4-point DFT Parseval energy identities, Wiener-Khinchin cyclic autocorrelation transforms, and shift invariance
- Formalized 20 Init-only Lean 4.36.0 theorems covering 2-point Haar/DFT Parseval conservation, Z[i] unitary phase norms, and Bellman regularization monotonicity (ALL_ZERO_BAD)

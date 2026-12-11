# Coherent-core simulation of out-of-time-order correlators (`arXiv:2612.17283`)

- **Cycle:** `#3500` | **Contrib:** `#27255` | **Sweep:** `#30406`
- **Opportunity ID:** `OPP-2026-12-11-30311`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_coherent_core_otoc_simulation.py`](./verify_coherent_core_otoc_simulation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ca6cee0f9a45832ff1dadd17a334e32144b65f8cb55f6e80e0f70d255c377c9f`
- **Lean 4.36.0 Module:** [`CoherentCoreOtocSimulation.lean`](./CoherentCoreOtocSimulation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coherent-core simulation (CCS) Willow OTOC correlation SNR = 1/sqrt(2(1-rho)) benchmarks (40q 13.93 SNR & 3000x speedup on 4 threads / 1.33 GiB; off-diag 8.20 vs 3.9 Willow / 1.1 prior; 65q 2.24; 95q 11.16 vs 3.5), additive reference MSE, and Sobol [0,1) recycling.

- Verified 3 exact-Q CCS OTOC suites confirming implied correlation identity 2*(1-rho)*SNR^2 = 1, off-diag MSE decomposition, and Sobol conditional integration
- Formalized 20 Init-only Lean 4.36.0 theorems including snr_correlation_clearing, conditional_integration_convex, and reference_mse_additive_bound (ALL_ZERO_BAD)

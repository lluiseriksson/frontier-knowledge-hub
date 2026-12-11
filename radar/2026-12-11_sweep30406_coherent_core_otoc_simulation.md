# Sweep #30406 — Coherent-core simulation of out-of-time-order correlators (`arXiv:2612.17283`, Cycle #3500)

- **Date:** 2026-12-11
- **Paper:** *Coherent-core simulation of out-of-time-order correlators*, `arXiv:2612.17283` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27255 — `contributions/2026-12-11_coherent_core_otoc_simulation/NOTE.md`](../contributions/2026-12-11_coherent_core_otoc_simulation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30311` | **Verifier SHA-256:** `ca6cee0f9a45832ff1dadd17a334e32144b65f8cb55f6e80e0f70d255c377c9f`
- **Verification:** **CLEAN PASS** — `python -W error verify_coherent_core_otoc_simulation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoherentCoreOtocSimulation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CCS OTOC suites confirming implied correlation identity 2*(1-rho)*SNR^2 = 1, off-diag MSE decomposition, and Sobol conditional integration
- Formalized 20 Init-only Lean 4.36.0 theorems including snr_correlation_clearing, conditional_integration_convex, and reference_mse_additive_bound (ALL_ZERO_BAD)

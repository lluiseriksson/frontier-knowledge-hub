# Sweep #22155 — Joint Interpretability-Guided Pruning and Near-Optimal Weight Quantisation for Deep Vehicular Channel Estimators (`arXiv:2612.10893`, Cycle #2368)

- **Date:** 2026-12-09
- **Paper:** *Joint Interpretability-Guided Pruning and Near-Optimal Weight Quantisation for Deep Vehicular Channel Estimators*, `arXiv:2612.10893` (`Channel Estimator Pruning & TurboQuant 4^b Quantisation Bounds (cs.LG, eess.SP)`)
- **Contribution:** [#20104 — `contributions/2026-12-09_turboquant_mse_decay/NOTE.md`](../contributions/2026-12-09_turboquant_mse_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22185` | **Verifier SHA-256:** `f0f9743477faf9ffcd30a9aad2b1e46196911f899b0ef5a9011104eb181c06fe`
- **Verification:** **CLEAN PASS** — `python -W error verify_turboquant_mse_decay.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TurboQuantMseDecay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q TurboQuant 4^-b MSE contraction, layerwise storage budget, and bit-fidelity monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including turboquant_bound_step, pow4_mono, and storageSlack_anti_used (ALL_ZERO_BAD)

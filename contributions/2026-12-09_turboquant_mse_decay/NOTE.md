# Joint Interpretability-Guided Pruning and Near-Optimal Weight Quantisation for Deep Vehicular Channel Estimators (`arXiv:2612.10893`)

- **Cycle:** `#2368` | **Contrib:** `#20104` | **Sweep:** `#22155`
- **Opportunity ID:** `OPP-2026-12-09-22185`
- **Domain:** `Channel Estimator Pruning & TurboQuant 4^b Quantisation Bounds (cs.LG, eess.SP)`
- **Python Verifier (`-W error`):** [`verify_turboquant_mse_decay.py`](./verify_turboquant_mse_decay.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f0f9743477faf9ffcd30a9aad2b1e46196911f899b0ef5a9011104eb181c06fe`
- **Lean 4.36.0 Module:** [`lean/TurboQuantMseDecay.lean`](./lean/TurboQuantMseDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies TurboQuant geometric MSE bound step 4^b D_mse <= C induction step and pruned layer storage budget slack S_max - sum(n_i b_i) >= 0.

- Verified 3 exact-Q TurboQuant 4^-b MSE contraction, layerwise storage budget, and bit-fidelity monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including turboquant_bound_step, pow4_mono, and storageSlack_anti_used (ALL_ZERO_BAD)

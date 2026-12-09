# Prefill Does Not Need the Full FFN (`arXiv:2612.10178`)

- **Cycle:** `#2665` | **Contrib:** `#21900` | **Sweep:** `#24231`
- **Opportunity ID:** `OPP-2026-12-09-24136`
- **Domain:** `Computation and Language & Machine Learning, FFN Sparsity (cs.CL, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_prefill_ffn_flops_savings.py`](./verify_prefill_ffn_flops_savings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c6359c763636a403b56e7e56d595522428e9c06af4e461fac3daf4e51133f4ee`
- **Lean 4.36.0 Module:** [`lean/PrefillFfnFlopsSavings.lean`](./lean/PrefillFfnFlopsSavings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prefill FFN FLOPs savings S_FFN = (1 - omega/P)*(1 - rho_bar), layerwise uniform/adaptive sparsity regularizers, and Jensen bound.

- Verified 3 exact-Q FFN FLOPs savings equations S_FFN = (1 - omega/P)*(1 - rho_bar) and nonnegative layer-adaptive/uniform regularizers
- Formalized 20 Init-only Lean 4.36.0 theorems including cost_identity, slim_le_full, and uniform_ge_half_adaptive_2 (ALL_ZERO_BAD)

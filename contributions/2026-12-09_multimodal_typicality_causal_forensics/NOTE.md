# Beyond One-Sided Likelihoods: Multimodal Conditional Typicality Flows (`arXiv:2612.09929`)

- **Cycle:** `#2774` | **Contrib:** `#22794` | **Sweep:** `#25230`
- **Opportunity ID:** `OPP-2026-12-09-25135`
- **Domain:** `Statistical ML & Conformal Prediction, Multimodal Typicality Flows (cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_multimodal_typicality.py`](./verify_multimodal_typicality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f9a74086f3107f12d1936aa1e6a96af270f8d85a7d28879cadc8fe097c81bac8`
- **Lean 4.36.0 Module:** [`lean/MultimodalTypicalityFlows.lean`](./lean/MultimodalTypicalityFlows.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Rademacher energy decomposition (Delta E = 7/144), finite-sample conformal p-value superuniformity (n=10), and monotone prefix excess ([-1/2..3/4]).

- Verified 3 exact-Q suites covering 3D Rademacher energy gap (7/144), finite-sample localized conformal calibration over 10 quantiles, and anytime prefix excess monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including energyGapCleared_nonneg_over_noise, pLocNum_le_pLocDen, and prefixMax2_monotone (ALL_ZERO_BAD)

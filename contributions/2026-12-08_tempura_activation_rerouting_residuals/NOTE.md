# TEMPURA: TEMPoral Understanding via Rerouting of Activations to Deeper Layers in Video MLLMs (`arXiv:2612.11552`)

- **Cycle:** `#2052` | **Contrib:** `#18563` | **Sweep:** `#20059`
- **Opportunity ID:** `OPP-2026-12-08-20089`
- **Domain:** `Video MLLM Activation Rerouting & Norm Bounds (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_tempura_activation_rerouting_residuals.py`](./verify_tempura_activation_rerouting_residuals.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=92d4c1c5e55dc8d5e38ac7b34515640debb21b22798082a055b45991ddf754e0`
- **Lean 4.36.0 Module:** [`lean/TempuraActivationReroutingResiduals.lean`](./lean/TempuraActivationReroutingResiduals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies activation rerouting skip-connection norms ||H_j + alpha H_11||^2 <= 2(||H_j||^2 + alpha^2 ||H_11||^2) and exact zero-alpha identity preservation.

- Verified 9 exact-Q Cauchy-Schwarz skip displacement bounds, zero-gate preservations, and deeper-layer adapter projections
- Formalized 20 Init-only Lean 4.36.0 theorems including reroute_diff_eq, reroute_diag_scale, and reroute_neg_cancel (ALL_ZERO_BAD)

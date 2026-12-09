# On the Reliability of Neural Surrogates for Control: From Closed-Loop Data (`arXiv:2612.10341`)

- **Cycle:** `#2610` | **Contrib:** `#21500` | **Sweep:** `#23731`
- **Opportunity ID:** `OPP-2026-12-09-23636`
- **Domain:** `Artificial Intelligence & Closed-Loop Control Surrogates (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_neural_surrogate_control_decomp.py`](./verify_neural_surrogate_control_decomp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0421ecffd329d7f335358044ce3b99b7337a74b054079f82dbb56d93dad8556`
- **Lean 4.36.0 Module:** [`lean/NeuralSurrogateControlDecomp.lean`](./lean/NeuralSurrogateControlDecomp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies closed-loop rollout decomposition Delta_hatF - Delta_F, exact residual projection scale c=<hat_s,s>/||s||^2, and off-log non-identifiability.

- Verified 3 exact-Q closed-loop telescoping, orthogonal residual projection (c=10/9), and off-log ambiguity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including action_resp_additive, decomp_step_sum2, and on_graph_ambiguity_gap (ALL_ZERO_BAD)

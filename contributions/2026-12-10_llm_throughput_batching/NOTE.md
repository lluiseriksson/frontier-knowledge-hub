# Throughput optimal batching of tokens for LLM Inference (`arXiv:2612.08824`)

- **Cycle:** `#3190` | **Contrib:** `#25445` | **Sweep:** `#28316`
- **Opportunity ID:** `OPP-2026-12-10-28221`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_llm_throughput_batching.py`](./verify_llm_throughput_batching.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8f351a2f295db4b5d83c16b80f1a64f8babcb69661c5fb2dc67f945c8352c63c`
- **Lean 4.36.0 Module:** [`LlmThroughputBatching.lean`](./LlmThroughputBatching.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies LLM prefill/decode batching LP primal-dual capacity optimality gamma_theta thm:UB, per-iteration token conservation, and negative-binomial prompt prefix moments lem:NumPrompts.

- Verified 3 exact-Q queueing/LP batching suites confirming stationary throughput lambda*=3/4 with dual certificate gamma_theta=1 and NB variance-mean scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including capacity_dual_ratio_clears, unstable_excess_delta_pos, and queueing_drift_negative (ALL_ZERO_BAD)

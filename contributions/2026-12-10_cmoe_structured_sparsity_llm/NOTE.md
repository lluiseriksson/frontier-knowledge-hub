# CMoE: Coarse-Grained Structured Sparsity in LLMs for Efficient Compute and Data Movement (`arXiv:2612.09817`)

- **Cycle:** `#2830` | **Contrib:** `#23220` | **Sweep:** `#25731`
- **Opportunity ID:** `OPP-2026-12-10-25636`
- **Domain:** `Machine Learning & LLM Systems, Coarse-Grained MoE Structured Sparsity (cs.LG, cs.AR)`
- **Python Verifier (`-W error`):** [`verify_cmoe_sparsity.py`](./verify_cmoe_sparsity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cfbc97815f04c48e364a4179be4fe7dc3a2f9151960988d494e0a59c5579ea3e`
- **Lean 4.36.0 Module:** [`CMoEStructuredSparsity.lean`](./CMoEStructuredSparsity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact k/E active compute/movement partitioning (k=4, E=16, d=4096, d_ff=14336 -> 1/4 dense weights), normalized router simplex weights, and logit persistence hysteresis.

- Verified 3 exact-Q suites covering CMoE FFN/MHA parameter conservation, normalized router simplex weights, and logit persistence order flip
- Formalized 20 Init-only Lean 4.36.0 theorems including ffn_partition_parameter_conservation, persist_hysteresis_flip, and three_matrix_ffn_active_le_dense (ALL_ZERO_BAD)

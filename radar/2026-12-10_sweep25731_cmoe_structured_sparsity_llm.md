# Sweep #25731 — CMoE: Coarse-Grained Structured Sparsity in LLMs for Efficient Compute and Data Movement (`arXiv:2612.09817`, Cycle #2830)

- **Date:** 2026-12-10
- **Paper:** *CMoE: Coarse-Grained Structured Sparsity in LLMs for Efficient Compute and Data Movement*, `arXiv:2612.09817` (`Machine Learning & LLM Systems, Coarse-Grained MoE Structured Sparsity (cs.LG, cs.AR)`)
- **Contribution:** [#23220 — `contributions/2026-12-10_cmoe_structured_sparsity_llm/NOTE.md`](../contributions/2026-12-10_cmoe_structured_sparsity_llm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25636` | **Verifier SHA-256:** `cfbc97815f04c48e364a4179be4fe7dc3a2f9151960988d494e0a59c5579ea3e`
- **Verification:** **CLEAN PASS** — `python -W error verify_cmoe_sparsity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CMoEStructuredSparsity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering CMoE FFN/MHA parameter conservation, normalized router simplex weights, and logit persistence order flip
- Formalized 20 Init-only Lean 4.36.0 theorems including ffn_partition_parameter_conservation, persist_hysteresis_flip, and three_matrix_ffn_active_le_dense (ALL_ZERO_BAD)

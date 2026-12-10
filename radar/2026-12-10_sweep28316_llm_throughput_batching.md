# Sweep #28316 — Throughput optimal batching of tokens for LLM Inference (`arXiv:2612.08824`, Cycle #3190)

- **Date:** 2026-12-10
- **Paper:** *Throughput optimal batching of tokens for LLM Inference*, `arXiv:2612.08824` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25445 — `contributions/2026-12-10_llm_throughput_batching/NOTE.md`](../contributions/2026-12-10_llm_throughput_batching/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28221` | **Verifier SHA-256:** `8f351a2f295db4b5d83c16b80f1a64f8babcb69661c5fb2dc67f945c8352c63c`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_throughput_batching.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LlmThroughputBatching.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q queueing/LP batching suites confirming stationary throughput lambda*=3/4 with dual certificate gamma_theta=1 and NB variance-mean scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including capacity_dual_ratio_clears, unstable_excess_delta_pos, and queueing_drift_negative (ALL_ZERO_BAD)

# Sweep #27779 — Not All Tokens Deserve Equal Resolution: Score-Adaptive Indexing for Sparse Attention in Long-Context LLMs (`arXiv:2612.09048`, Cycle #3098)

- **Date:** 2026-12-10
- **Paper:** *Not All Tokens Deserve Equal Resolution: Score-Adaptive Indexing for Sparse Attention in Long-Context LLMs*, `arXiv:2612.09048` (`Machine Learning (cs.LG)`)
- **Contribution:** [#24988 — `contributions/2026-12-10_score_adaptive_indexing/NOTE.md`](../contributions/2026-12-10_score_adaptive_indexing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27684` | **Verifier SHA-256:** `20836497f14f22e78758cf900644b2b5e65ba0c16ef51d56e6952126dfb10c08`
- **Verification:** **CLEAN PASS** — `python -W error verify_score_adaptive_indexing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScoreAdaptiveIndexing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sparse-attention indexing suites confirming sum||k||^2 - |b|||mu||^2 SSE identity, Ward merge gap Delta_K >= 0, and exact split-vs-lambda threshold equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including sse_parallel_norm_identity, split_rule_equiv, and lagrangian_budget_sandwich (ALL_ZERO_BAD)

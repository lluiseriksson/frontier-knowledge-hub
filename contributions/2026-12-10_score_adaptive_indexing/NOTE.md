# Not All Tokens Deserve Equal Resolution: Score-Adaptive Indexing for Sparse Attention in Long-Context LLMs (`arXiv:2612.09048`)

- **Cycle:** `#3098` | **Contrib:** `#24988` | **Sweep:** `#27779`
- **Opportunity ID:** `OPP-2026-12-10-27684`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_score_adaptive_indexing.py`](./verify_score_adaptive_indexing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=20836497f14f22e78758cf900644b2b5e65ba0c16ef51d56e6952126dfb10c08`
- **Lean 4.36.0 Module:** [`ScoreAdaptiveIndexing.lean`](./ScoreAdaptiveIndexing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parallel key-SSE variance decomposition eq:key-sse, exact Ward merge cost identity eq:ward-key, and Lagrangian DP split criterion eq:dp/eq:budget-certificate.

- Verified 3 exact-Q sparse-attention indexing suites confirming sum||k||^2 - |b|||mu||^2 SSE identity, Ward merge gap Delta_K >= 0, and exact split-vs-lambda threshold equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including sse_parallel_norm_identity, split_rule_equiv, and lagrangian_budget_sandwich (ALL_ZERO_BAD)

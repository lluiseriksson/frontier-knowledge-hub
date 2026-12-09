# Optimal Transfer Learning for Human Preference Scores from Heterogeneous Machine Judges with Application to LLM Rankings (`arXiv:2612.10590`)

- **Cycle:** `#2523` | **Contrib:** `#21413` | **Sweep:** `#23644`
- **Opportunity ID:** `OPP-2026-12-09-23549`
- **Domain:** `LLM Ranking Transfer Learning, Heterogeneous Judges & Risk Rates (stat.ML, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_heterogeneous_judge_transfer_risk.py`](./verify_heterogeneous_judge_transfer_risk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=987759fd3a52ae887a7faea6d87edd3030b4ed8d957445d436adf855ca790646`
- **Lean 4.36.0 Module:** [`lean/HeterogeneousJudgeTransferRisk.lean`](./lean/HeterogeneousJudgeTransferRisk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies adaptive transfer min-rate min(M/n, d/n + eps^2 + w0*M/N), Bradley-Terry logit antisymmetry, and centered span norms.

- Verified 3 exact-Q adaptive transfer risk improvements, zero-sum Bradley-Terry antisymmetry, and subspace misspecification checks
- Formalized 20 Init-only Lean 4.36.0 theorems including apte_monotone, bt_diff_antisymm, and span_gap_shift (ALL_ZERO_BAD)

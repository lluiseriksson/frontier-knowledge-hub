# Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models (`arXiv:2612.11105`)

- **Cycle:** `#2283` | **Contrib:** `#19629` | **Sweep:** `#21625`
- **Opportunity ID:** `OPP-2026-12-09-21655`
- **Domain:** `LLM Surface-Form Sensitivity & Evaluation Theory (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_lm_tv_consistency_contradiction.py`](./verify_lm_tv_consistency_contradiction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=21e92d707781ec9ceac38cefc6d00cf76fc1cb441eb1da562bad0a4b152c18b5`
- **Lean 4.36.0 Module:** [`lean/LmTvConsistencyContradiction.lean`](./lean/LmTvConsistencyContradiction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Total Variation paraphrase sensitivity metric laws, overlap-complement duality, and binary contradiction-rate bound CR <= 1.

- Verified 3 exact-Q paraphrase sensitivity clusters confirming SS=0/CR=0/acc=0 failure mode and CR <= 1 bound
- Formalized 20 Init-only Lean 4.36.0 theorems including tvOrdered_probSum, crSlack_double_le_n, and tvOrdered_triangle_eq (ALL_ZERO_BAD)

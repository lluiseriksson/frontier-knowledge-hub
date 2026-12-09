# Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning (`arXiv:2612.10848`)

- **Cycle:** `#2392` | **Contrib:** `#20518` | **Sweep:** `#22624`
- **Opportunity ID:** `OPP-2026-12-09-22214`
- **Domain:** `Multi-Branch LLM Reasoning & Retractable Nogoods (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_folio_shared_lemma_count.py`](./verify_folio_shared_lemma_count.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6122a52fd60f90887477235b788ceaefd312826cb90e38524ebbb7c6fa8bbc5f`
- **Lean 4.36.0 Module:** [`lean/FolioSharedLemmaCount.lean`](./lean/FolioSharedLemmaCount.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shared-lemma verifier call upper bound |distinct (P,o)| <= B*|distinct (P,o)| with call savings (B-1)*k >= 0 and nogood retraction restoration.

- Verified 3 exact shared-lemma call complexity reduction, retractable nogood completeness, and watch violation detection checks
- Formalized 20 Init-only Lean 4.36.0 theorems including callSavings_eq_mul, lemmaCalls_le_reverify, and auditGap_anti_steps (ALL_ZERO_BAD)

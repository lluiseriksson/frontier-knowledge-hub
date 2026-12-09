# Sweep #22624 — Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning (`arXiv:2612.10848`, Cycle #2392)

- **Date:** 2026-12-09
- **Paper:** *Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning*, `arXiv:2612.10848` (`Multi-Branch LLM Reasoning & Retractable Nogoods (cs.CL)`)
- **Contribution:** [#20518 — `contributions/2026-12-09_folio_shared_lemma_count/NOTE.md`](../contributions/2026-12-09_folio_shared_lemma_count/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22214` | **Verifier SHA-256:** `6122a52fd60f90887477235b788ceaefd312826cb90e38524ebbb7c6fa8bbc5f`
- **Verification:** **CLEAN PASS** — `python -W error verify_folio_shared_lemma_count.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FolioSharedLemmaCount.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact shared-lemma call complexity reduction, retractable nogood completeness, and watch violation detection checks
- Formalized 20 Init-only Lean 4.36.0 theorems including callSavings_eq_mul, lemmaCalls_le_reverify, and auditGap_anti_steps (ALL_ZERO_BAD)

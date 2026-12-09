# Sweep #21625 — Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models (`arXiv:2612.11105`, Cycle #2283)

- **Date:** 2026-12-09
- **Paper:** *Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models*, `arXiv:2612.11105` (`LLM Surface-Form Sensitivity & Evaluation Theory (cs.AI)`)
- **Contribution:** [#19629 — `contributions/2026-12-09_lm_tv_consistency_contradiction/NOTE.md`](../contributions/2026-12-09_lm_tv_consistency_contradiction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21655` | **Verifier SHA-256:** `21e92d707781ec9ceac38cefc6d00cf76fc1cb441eb1da562bad0a4b152c18b5`
- **Verification:** **CLEAN PASS** — `python -W error verify_lm_tv_consistency_contradiction.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LmTvConsistencyContradiction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q paraphrase sensitivity clusters confirming SS=0/CR=0/acc=0 failure mode and CR <= 1 bound
- Formalized 20 Init-only Lean 4.36.0 theorems including tvOrdered_probSum, crSlack_double_le_n, and tvOrdered_triangle_eq (ALL_ZERO_BAD)

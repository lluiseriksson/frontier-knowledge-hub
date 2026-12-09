# Sweep #23644 — Optimal Transfer Learning for Human Preference Scores from Heterogeneous Machine Judges with Application to LLM Rankings (`arXiv:2612.10590`, Cycle #2523)

- **Date:** 2026-12-09
- **Paper:** *Optimal Transfer Learning for Human Preference Scores from Heterogeneous Machine Judges with Application to LLM Rankings*, `arXiv:2612.10590` (`LLM Ranking Transfer Learning, Heterogeneous Judges & Risk Rates (stat.ML, cs.LG)`)
- **Contribution:** [#21413 — `contributions/2026-12-09_heterogeneous_judge_transfer_risk/NOTE.md`](../contributions/2026-12-09_heterogeneous_judge_transfer_risk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23549` | **Verifier SHA-256:** `987759fd3a52ae887a7faea6d87edd3030b4ed8d957445d436adf855ca790646`
- **Verification:** **CLEAN PASS** — `python -W error verify_heterogeneous_judge_transfer_risk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeterogeneousJudgeTransferRisk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q adaptive transfer risk improvements, zero-sum Bradley-Terry antisymmetry, and subspace misspecification checks
- Formalized 20 Init-only Lean 4.36.0 theorems including apte_monotone, bt_diff_antisymm, and span_gap_shift (ALL_ZERO_BAD)

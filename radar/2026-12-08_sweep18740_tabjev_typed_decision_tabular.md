# Sweep #18740 — 12-Task Stratified Tabular Audit, Pigeonhole Majority Lower Bounds & GBDT vs Zero-Shot Gap (`arXiv:2612.09765`, Cycle #1623)

- **Date:** 2026-12-08
- **Paper:** *TabJEV: Typed-Decision Models versus Tabular LLMs and Gradient-Boosted Decision Trees*, `arXiv:2612.09765` (`Tabular Machine Learning, Typed-Decision LLMs & Benchmark Evaluation (cs.LG, cs.CL)`)
- **Contribution:** [#17473 — `contributions/2026-12-08_tabjev_typed_decision_tabular/NOTE.md`](../contributions/2026-12-08_tabjev_typed_decision_tabular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18770` | **Lemma ID:** `LEM-2026-12-08-333316982`
- **Verification:** **CLEAN PASS** — python -W error verify_tabjev_typed_decision_tabular.py -> CHECKS=228/228, OVERALL: ALL PASS; lean -DwarningAsError=true TabjevTypedDecisionTabular.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `9af6f1ecc6e74876cd3964a54d61f418081da920ab1556240c78e791374142f1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive 228-check audit of all 12 benchmark datasets (10 binary, 2 multiclass; 686..48,842 records; 4..301 features) verifying exact pigeonhole majority-class bounds K * maj >= 100%
Complete zero-shot vs supervised GBDT Pareto verification across Table 1: CatBoost/XGBoost/LightGBM strictly exceed every zero-shot model on all 6 task-type averages (e.g. +12.84/+16.94 pp binary AUC/AP gap)
Exact StartLux-Decision monotone parameter-scaling verification (0.8B -> 27B binary AUC 0.5730 -> 0.6915) and AutoThink 25-108x latency penalty vs Instant inference

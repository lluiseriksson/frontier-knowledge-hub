# Sweep #22639 — Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain (`arXiv:2612.10817`, Cycle #2407)

- **Date:** 2026-12-09
- **Paper:** *Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain*, `arXiv:2612.10817` (`Uncertain LLM Dependency Verification & Rollback Bounds (cs.CL)`)
- **Contribution:** [#20533 — `contributions/2026-12-09_uncertain_dag_reach_bound/NOTE.md`](../contributions/2026-12-09_uncertain_dag_reach_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22229` | **Verifier SHA-256:** `266c0129bfa6711f0c8eb4baf317336efee016910c0342598fa7013f53faa704`
- **Verification:** **CLEAN PASS** — `python -W error verify_uncertain_dag_reach_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UncertainDagReachBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q noisy-OR DAG reachability propagation, rollback miss union bound, and route submodularity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reachCombine_nonneg, reachCombine_le_sum_bound, and margGain_submodular (ALL_ZERO_BAD)

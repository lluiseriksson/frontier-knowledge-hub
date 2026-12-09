# Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain (`arXiv:2612.10817`)

- **Cycle:** `#2407` | **Contrib:** `#20533` | **Sweep:** `#22639`
- **Opportunity ID:** `OPP-2026-12-09-22229`
- **Domain:** `Uncertain LLM Dependency Verification & Rollback Bounds (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_uncertain_dag_reach_bound.py`](./verify_uncertain_dag_reach_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=266c0129bfa6711f0c8eb4baf317336efee016910c0342598fa7013f53faa704`
- **Lean 4.36.0 Module:** [`lean/UncertainDagReachBound.lean`](./lean/UncertainDagReachBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies noisy-OR DAG reachability upper envelope r_hat in [0,1], union-bound miss risk <= sum r_hat, and submodular coverage gain.

- Verified 3 exact-Q noisy-OR DAG reachability propagation, rollback miss union bound, and route submodularity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reachCombine_nonneg, reachCombine_le_sum_bound, and margGain_submodular (ALL_ZERO_BAD)

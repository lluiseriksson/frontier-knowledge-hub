# Sweep #29857 — Pretraining Generalizable Optimizers for Constrained Multi-Objective Optimization (`arXiv:2612.15448`, Cycle #3396)

- **Date:** 2026-12-10
- **Paper:** *Pretraining Generalizable Optimizers for Constrained Multi-Objective Optimization*, `arXiv:2612.15448` (`Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Neural and Evolutionary Computing (cs.NE)`)
- **Contribution:** [#26766 — `contributions/2026-12-10_unicmo_constrained_multi_obj/NOTE.md`](../contributions/2026-12-10_unicmo_constrained_multi_obj/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29762` | **Verifier SHA-256:** `d0c928a66df3e3a458ffc63d081542c5ead1780bd4eed4317bb9e0ffd595cf6d`
- **Verification:** **CLEAN PASS** — `python -W error verify_unicmo_constrained_multi_obj.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UnicmoConstrainedMultiObj.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q constrained multi-objective optimization suites confirming CV feasibility, simplex routing weights, and affine differential mutation invariants
- Formalized 20 Init-only Lean 4.36.0 theorems including constraint_violation_sum_nonneg, hypervolume_pareto_addition_strict, and differential_mutation_affine_sum (ALL_ZERO_BAD)

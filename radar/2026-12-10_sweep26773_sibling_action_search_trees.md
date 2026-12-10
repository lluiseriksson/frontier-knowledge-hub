# Sweep #26773 — Learning Multi-Turn Search with Sibling Action Values in Partial Trees (`arXiv:2612.09357`, Cycle #2982)

- **Date:** 2026-12-10
- **Paper:** *Learning Multi-Turn Search with Sibling Action Values in Partial Trees*, `arXiv:2612.09357` (`Artificial Intelligence & Tree Search RL (cs.AI)`)
- **Contribution:** [#24127 — `contributions/2026-12-10_sibling_action_search_trees/NOTE.md`](../contributions/2026-12-10_sibling_action_search_trees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26678` | **Verifier SHA-256:** `29dcd7f24918c3d7b1f1fbaf81d1d47a1474937ad3601db31df481471761cfd6`
- **Verification:** **CLEAN PASS** — `python -W error verify_sibling_action_trees.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SiblingActionSearchTrees.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering sibling score differences, tree-average convexity, 4-step 4/5 EMA error contraction, and zero-sum centered advantages
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_error_contraction, centered_sum_zero_three, and clip25_in_bounds (ALL_ZERO_BAD)

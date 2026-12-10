# Learning Multi-Turn Search with Sibling Action Values in Partial Trees (`arXiv:2612.09357`)

- **Cycle:** `#2982` | **Contrib:** `#24127` | **Sweep:** `#26773`
- **Opportunity ID:** `OPP-2026-12-10-26678`
- **Domain:** `Artificial Intelligence & Tree Search RL (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_sibling_action_trees.py`](./verify_sibling_action_trees.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=29dcd7f24918c3d7b1f1fbaf81d1d47a1474937ad3601db31df481471761cfd6`
- **Lean 4.36.0 Module:** [`SiblingActionSearchTrees.lean`](./SiblingActionSearchTrees.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sibling order preservation I_i - I_j = C(s_i) - C(s_j) eq:sibling-order, tree-backup averaging eq:node-val, EMA contraction kappa_{t+1} = 0.8 kappa_t + 0.2 kappa_t^* eq:fit, and zero-sum baseline advantage + [0.8, 1.28] GRPO clipping eq:base-adv.

- Verified 3 exact-Q suites covering sibling score differences, tree-average convexity, 4-step 4/5 EMA error contraction, and zero-sum centered advantages
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_error_contraction, centered_sum_zero_three, and clip25_in_bounds (ALL_ZERO_BAD)

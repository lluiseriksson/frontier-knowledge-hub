# Progressive Feature and Knowledge Evolution for Continuous Understanding of Complex Open Worlds by Autonomous Robots (`arXiv:2612.08528`)

- **Cycle:** `#3285` | **Contrib:** `#25870` | **Sweep:** `#28856`
- **Opportunity ID:** `OPP-2026-12-10-28761`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_open_world_pfke.py`](./verify_open_world_pfke.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=516b03984ab052d39eaba85c492c19bd1c0c258b24fbcdec81f84ef5de72fcc0`
- **Lean 4.36.0 Module:** [`OpenWorldPfke.lean`](./OpenWorldPfke.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Balanced Accuracy BA(k; D) = 17/20 vs trivial majority 1/2 under 9:1 class imbalance (eq:pfke_ba), active-perception budget constraint sum c(a) = 5 <= B_t = 8 (eq:pfke_observation), and ternary feature grounding {0, 1, bot} partition = 7 (eq:pfke_feature).

- Verified 3 exact-Q robot world-understanding suites confirming class-balanced accuracy BA=17/20, constrained action budget 5 <= 8, and ternary feature coverage
- Formalized 20 Init-only Lean 4.36.0 theorems including balanced_accuracy_sum_bounded, observation_budget_slack, and ternary_grounding_partition (ALL_ZERO_BAD)

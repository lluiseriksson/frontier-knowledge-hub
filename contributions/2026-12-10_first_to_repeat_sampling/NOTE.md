# First-to-Repeat Sampling (F2R): Adaptive Majority Voting at a Fraction of the Cost (`arXiv:2612.08857`)

- **Cycle:** `#3178` | **Contrib:** `#25433` | **Sweep:** `#28304`
- **Opportunity ID:** `OPP-2026-12-10-28209`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_first_to_repeat_sampling.py`](./verify_first_to_repeat_sampling.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2a17a427dd47b050df5c9d345067b89c954e4a0adce847fc66452a4bc519c469`
- **Lean 4.36.0 Module:** [`FirstToRepeatSampling.lean`](./FirstToRepeatSampling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact pairwise race polynomial beta(u) = u^2*(3 - 2u) eq:beta, two-candidate exact F2R expected stopping time E[T] = 3 - P_2 <= 2/sqrt(P_2) thm:cost, and agreement union lower bound thm:agree.

- Verified 3 exact-Q adaptive sampling suites confirming beta(u) + beta(1 - u) = 1, cleared (3 - P_2)^2*P_2 <= 4 binary stopping bound, and majority union lower threshold 11/16
- Formalized 20 Init-only Lean 4.36.0 theorems including binomial_three_ge_two_formula, two_cand_expected_stop, and geometric_tail_unit_complement (ALL_ZERO_BAD)

# Tight Lower Bound for Randomized Majority Finding (`arXiv:2612.09448`)

- **Cycle:** `#2951` | **Contrib:** `#24096` | **Sweep:** `#26742`
- **Opportunity ID:** `OPP-2026-12-10-26647`
- **Domain:** `Data Structures & Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_majority_lower_bound.py`](./verify_majority_lower_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e5d626179b984bee83090360f10e2794cda8a1c22c352b64a70f4620a5ca7bb`
- **Lean 4.36.0 Module:** [`RandomizedMajorityLowerBound.lean`](./RandomizedMajorityLowerBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies majority threshold component overlap >= floor(n/2) + 1 lem:output-component, unbiased P_0 coin bias budget eq:bias-budget / eq:predictable-equalities, and (7/6)n asymptotic query complexity vs deterministic 2n - popcount(n) thm:main / cor:tight.

- Verified 3 exact-Q discrete suites covering majority component pigeonhole overlap, coin-bias triangle inequalities, and (7/6)n query comparison bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_overlap_sum_even, majority_overlap_sum_odd, and cleared_rand_below_det_worst (ALL_ZERO_BAD)

# Certifying Interval Graph Recognition: Three LBFS Sweeps Suffice (`arXiv:2612.09676`)

- **Cycle:** `#2858` | **Contrib:** `#23248` | **Sweep:** `#25759`
- **Opportunity ID:** `OPP-2026-12-10-25664`
- **Domain:** `Graph Algorithms & Combinatorics, 3-Sweep LBFS Interval Certification (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_interval_three_lbfs.py`](./verify_interval_three_lbfs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=177f69f2487b59704ec3b2087b27dee2329d6e00b9e73f369bc7b2cc24b87faf`
- **Lean 4.36.0 Module:** [`IntervalGraphThreeLBFS.lean`](./IntervalGraphThreeLBFS.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies constructive 3-sweep LBFS+ stabilization into an exact interval ordering on closed intervals, exhaustive failure across all 24 permutations of C_4, and reversal index duality.

- Verified 3 exact combinatorial suites covering O(n+m) interval-ordering certification, 3-sweep LBFS+ convergence, and exhaustive C_4 obstruction across S_4
- Formalized 20 Init-only Lean 4.36.0 theorems including left_endpoint_ordering_implies_interval_order, intervals_overlap_symm, and order_reversal_sub_flip (ALL_ZERO_BAD)

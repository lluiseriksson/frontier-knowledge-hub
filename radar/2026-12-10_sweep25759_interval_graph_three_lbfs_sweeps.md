# Sweep #25759 — Certifying Interval Graph Recognition: Three LBFS Sweeps Suffice (`arXiv:2612.09676`, Cycle #2858)

- **Date:** 2026-12-10
- **Paper:** *Certifying Interval Graph Recognition: Three LBFS Sweeps Suffice*, `arXiv:2612.09676` (`Graph Algorithms & Combinatorics, 3-Sweep LBFS Interval Certification (cs.DS)`)
- **Contribution:** [#23248 — `contributions/2026-12-10_interval_graph_three_lbfs_sweeps/NOTE.md`](../contributions/2026-12-10_interval_graph_three_lbfs_sweeps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25664` | **Verifier SHA-256:** `177f69f2487b59704ec3b2087b27dee2329d6e00b9e73f369bc7b2cc24b87faf`
- **Verification:** **CLEAN PASS** — `python -W error verify_interval_three_lbfs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntervalGraphThreeLBFS.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites covering O(n+m) interval-ordering certification, 3-sweep LBFS+ convergence, and exhaustive C_4 obstruction across S_4
- Formalized 20 Init-only Lean 4.36.0 theorems including left_endpoint_ordering_implies_interval_order, intervals_overlap_symm, and order_reversal_sub_flip (ALL_ZERO_BAD)

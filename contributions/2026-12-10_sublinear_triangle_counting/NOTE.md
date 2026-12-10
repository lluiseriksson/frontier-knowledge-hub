# Triangle Counting in Sublinear Settings (`arXiv:2612.08636`)

- **Cycle:** `#3254` | **Contrib:** `#25509` | **Sweep:** `#28380`
- **Opportunity ID:** `OPP-2026-12-10-28285`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_sublinear_triangle_counting.py`](./verify_sublinear_triangle_counting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=427fb4b3b1f6e6e954300b4a9be9414149acd35732e026795311f95bff0e9bbd`
- **Lean 4.36.0 Module:** [`SublinearTriangleCounting.lean`](./SublinearTriangleCounting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact incidence conservation sum_v t_v = sum_e t_e = 3*t across K_4 (t=4) and wheel W_5 (t=5) (eq:vertex-triangle-incidences), unbiased closed-wedge sampling expectation = 5 over 15 closed wedges, and light/heavy threshold split |T_1| + |T_2| = 5.

- Verified 3 exact combinatorial graph suites confirming 3t vertex/edge triangle incidence counting, unbiased uniform wedge sampling expectation, and degree-threshold triangle partitioning
- Formalized 20 Init-only Lean 4.36.0 theorems including incidence_sum_triple, wedge_indicator_zero_or_one, and triangle_partition_sum (ALL_ZERO_BAD)

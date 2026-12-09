# Graphical Descent--Maj--Inv Distributions: Classification and q-Hit Polynomials (`arXiv:2612.10295`)

- **Cycle:** `#2621` | **Contrib:** `#21856` | **Sweep:** `#24187`
- **Opportunity ID:** `OPP-2026-12-09-24092`
- **Domain:** `Combinatorics, Permutation Statistics & q-Hit Polynomials (math.CO)`
- **Python Verifier (`-W error`):** [`verify_graphical_descent_maj_inv.py`](./verify_graphical_descent_maj_inv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1e5d061c923f74475ccc463660a2f72b9d2b0b570e6d53068fec79ff6d3ef123`
- **Lean 4.36.0 Module:** [`lean/GraphicalDescentMajInv.lean`](./lean/GraphicalDescentMajInv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies universal graphical inversion complementarity inv_U + inv_{bar U} = C(n,2), Mahonian maj/inv equidistribution, and Carlitz insertion bijection.

- Verified 3 exact exhaustive S_4 upward-closed inversion complementarity, 24-bijection Carlitz insertion, and Eulerian/stat_U sum (144) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including inv_complementarity, pair_count_step, and upward_closed_gap (ALL_ZERO_BAD)

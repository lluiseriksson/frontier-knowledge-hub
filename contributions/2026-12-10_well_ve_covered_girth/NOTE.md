# Girth Bounds for Well-ve-Covered Graphs (`arXiv:2612.08962`)

- **Cycle:** `#3135` | **Contrib:** `#25025` | **Sweep:** `#27816`
- **Opportunity ID:** `OPP-2026-12-10-27721`
- **Domain:** `Combinatorics / Discrete Math (math.CO; cs.DM)`
- **Python Verifier (`-W error`):** [`verify_well_ve_covered_girth.py`](./verify_well_ve_covered_girth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=64a1954b7396981f44c30c4cb12e59e706f5ab8390b2b2beb3301db506fda346`
- **Lean 4.36.0 Module:** [`WellVeCoveredGirth.lean`](./WellVeCoveredGirth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies equal-size efficient dominating degree-sum balance eq:degree-sum, girth >= 8 tree-ball B_3 obstruction lem:layer-obstruction, and girth <= 9 upper bound thm:girth.

- Verified 3 exact graph-domination suites confirming symmetric-difference degree equality, binary B_3 tree edge-count 14 on 15 vertices, and C_9 efficient domination
- Formalized 20 Init-only Lean 4.36.0 theorems including efficient_dom_degree_sum_eq, tree_ball_euler_edges, and girth_upper_bound_nine (ALL_ZERO_BAD)

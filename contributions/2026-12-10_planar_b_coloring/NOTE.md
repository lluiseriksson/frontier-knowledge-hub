# B-colorings of planar graphs with 2Delta+4 colors (`arXiv:2612.08750`)

- **Cycle:** `#3216` | **Contrib:** `#25471` | **Sweep:** `#28342`
- **Opportunity ID:** `OPP-2026-12-10-28247`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_planar_b_coloring.py`](./verify_planar_b_coloring.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=42876eba2aeb384a04cbbb9d5f890f7aa5a77836cb1f4482a7bde1473d036bfb`
- **Lean 4.36.0 Module:** [`PlanarBColoring.lean`](./PlanarBColoring.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies B-coloring palette balance |F_x| + |A_x| = 2*D + 4 lem3/thm:planar-bound, induced subgraph degree surplus q_x identity eq:delta-neighbor-form/eq:delta-degree, and discharging bounds eq:count-two/eq:count-three.

- Verified 3 exact graph-coloring suites confirming 2D+4 palette conservation, dual neighbor degree identities, and planar discharging constraints
- Formalized 20 Init-only Lean 4.36.0 theorems including palette_forbidden_available_sum, available_palette_margin_pos, and two_t_edge_bound (ALL_ZERO_BAD)

# Strong edge coloring of bipartite graphs with restricted Ore-degree (`arXiv:2612.15484`)

- **Cycle:** `#3363` | **Contrib:** `#25948` | **Sweep:** `#28934`
- **Opportunity ID:** `OPP-2026-12-10-28839`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_ore_degree_bipartite_coloring.py`](./verify_ore_degree_bipartite_coloring.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=42194e7690ece249189e59d14632c54e44dd5c5e0a805cd5561e438079b8fd03`
- **Lean 4.36.0 Module:** [`OreDegreeBipartiteColoring.lean`](./OreDegreeBipartiteColoring.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ore-degree neighbor load quadratic identity 4*d*(theta-d) + (theta-2*d)^2 = theta^2 (eq:oreload), sharp K_{3,4} witnessing chi'_s = 12 = floor(49/4) (eq:sharp), and explicit distance-2 3-coloring of S_{1,1,3}-free C_6 <= W_A = 4.

- Verified 3 exact graph-theoretic suites confirming Ore-degree AM-GM quadratic upper bound, explicit 3-coloring on C_6, and K_{3,4} sharpness witness
- Formalized 20 Init-only Lean 4.36.0 theorems including ore_quadratic_amgm_identity, ore_quadratic_bound, and complete_bipartite_odd_sharp (ALL_ZERO_BAD)

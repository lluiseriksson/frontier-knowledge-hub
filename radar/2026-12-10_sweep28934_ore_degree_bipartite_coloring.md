# Sweep #28934 — Strong edge coloring of bipartite graphs with restricted Ore-degree (`arXiv:2612.15484`, Cycle #3363)

- **Date:** 2026-12-10
- **Paper:** *Strong edge coloring of bipartite graphs with restricted Ore-degree*, `arXiv:2612.15484` (`Combinatorics (math.CO)`)
- **Contribution:** [#25948 — `contributions/2026-12-10_ore_degree_bipartite_coloring/NOTE.md`](../contributions/2026-12-10_ore_degree_bipartite_coloring/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28839` | **Verifier SHA-256:** `42194e7690ece249189e59d14632c54e44dd5c5e0a805cd5561e438079b8fd03`
- **Verification:** **CLEAN PASS** — `python -W error verify_ore_degree_bipartite_coloring.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OreDegreeBipartiteColoring.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph-theoretic suites confirming Ore-degree AM-GM quadratic upper bound, explicit 3-coloring on C_6, and K_{3,4} sharpness witness
- Formalized 20 Init-only Lean 4.36.0 theorems including ore_quadratic_amgm_identity, ore_quadratic_bound, and complete_bipartite_odd_sharp (ALL_ZERO_BAD)

# Sweep #19248 — Restless Walks vs Paths, Temporal Menger Failure & Timed Cliquewidth Reductions (`arXiv:2612.11340`, Cycle #1686)

- **Date:** 2026-12-08
- **Paper:** *Techniques for Taming Temporal Graphs*, `arXiv:2612.11340` (`Combinatorics, Temporal Graphs & Parameterized Complexity (math.CO, cs.DM)`)
- **Contribution:** [#17857 — `contributions/2026-12-08_taming_temporal_graphs/NOTE.md`](../contributions/2026-12-08_taming_temporal_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19278` | **Lemma ID:** `LEM-2026-12-08-333317045`
- **Verification:** **CLEAN PASS** — python -W error verify_taming_temporal_graphs.py -> CHECKS=4/4, OVERALL: ALL PASS; lean -DwarningAsError=true TamingTemporalGraphs.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `37018cc07fe675410f4b4e77bdbb653c78c24aab0e558f2a6992bf474bd2f555`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive DFS verification of fig:temp-example snapshots and fig:restless showing zero 2-restless simple paths from a to d alongside an explicit 2-restless walk (revisiting b and c)
Constructive 6-vertex KKK temporal Menger counterexample confirming min vertex cut >= 2 while max vertex-disjoint temporal s-z paths == 1
Verification of Delta-clique static auxiliary graph reduction and 20 Lean 4.36.0 parameter-hierarchy bounds

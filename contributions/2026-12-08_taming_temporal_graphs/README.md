# 2612.11340 — Techniques for Taming Temporal Graphs

- **Paper:** Kitty Meeks, *Techniques for Taming Temporal Graphs*, *Surveys in Combinatorics 2026*, `arXiv:2612.11340`
- **Core Results Formalized & Verified:**
  1. **Temporal Paths vs $\Delta$-Restless Walks (`fig:temp-example`, `fig:restless`, `Sec:TurningTemp`)**: Exact verification of strict/non-strict reachability, non-transitivity of temporal connectivity, and `fig:restless` showing existence of a $2$-restless temporal walk ($a \to b \to c \to f \to e \to b \to c \to d$) while NO $2$-restless temporal path exists from $a$ to $d$.
  2. **Temporal Menger Failure vs Out-Disjoint Menger & Spanner Bounds**: Exact graph checks verifying non-Menger $s$-$z$ counterexample (no $2$ vertex-disjoint temporal paths, yet no single vertex cut destroys all temporal paths) alongside temporal $\Delta$-matching and $\Delta$-clique reductions.
  3. **Temporal Parameter Hierarchy (`timed feedback vertex number`, `temporal cliquewidth`)**: Exact calculation of timed feedback vertex sets, feedback connection vs feedback edge separation, and auxiliary static-clique reduction for `Temporal Delta-Clique`.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_taming_temporal_graphs.py` -> exact BFS/DFS temporal path/walk enumeration on `fig:temp-example`, `fig:restless`, KKK Menger failure, timed FVS, and $\Delta$-clique equivalences (`OVERALL: ALL PASS`).
  - `lean lean/TamingTemporalGraphs.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.

# Cycle 1426 — Connected Ray Graphs for All Ends

- **arXiv ID**: `2612.06618` (`math.CO`)
- **Authors**: Max Pitz, Jan Tietgen
- **Title**: *Connected ray graphs for all ends*

## Key Mathematical Structure
1. **End Equivalence & Ray Graphs (`sec_prelims`)**: Two rays `R_1, R_2` belong to the same end `\varepsilon` iff no finite separator `X` isolates their tails in distinct components `C(X, \varepsilon)`; the ray graph `K(\mathcal{R})` connects rays `R_1 \neq R_2` iff infinitely many disjoint paths join them avoiding `\mathcal{R} \setminus \{R_1, R_2\}`.
2. **Complete Ray Graph Selection Theorem (`MainTheorem`, `KPAll`)**: Every uncountable set `\mathcal{R}` of disjoint rays in an end `\varepsilon` contains a subset `\mathcal{R}'` with `|\mathcal{R}'| = |\mathcal{R}|` whose ray graph `K(\mathcal{R}')` is complete (in particular, every end of uncountable degree admits a degree-witnessing complete ray graph).
3. **Order Trees & Concentration Machinery (`CentreDeletion`, `ConcentratedCriterion`)**: Partition trees built on finite-depth order trees decompose infinite graphs into countable levels and antichains matching down-closures `\lceil t \rceil = \{t' \le t\}`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (finite multi-path separator ray-graph witness & order-tree antichain verification, zero float): [verify_connected_ray_graphs_ends.py](verify_connected_ray_graphs_ends.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [ConnectedRayGraphsEnds.lean](lean/ConnectedRayGraphsEnds.lean)

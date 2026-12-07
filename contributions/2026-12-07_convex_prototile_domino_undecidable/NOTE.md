# arXiv:2612.06357 (`cs.DM`, `cs.CG`, `math.CO`) — Undecidability of Tiling by Convex Prototiles

- **Title:** Undecidability of Tiling by Convex Prototiles
- **Author:** Aleksa Džuklevski (Department of Applied Mathematics, Faculty of Mathematics and Physics, Charles University)
- **arXiv ID:** `2612.06357`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Wang-to-Convex Cluster Theorem (`teoremaTM`):** Any finite Wang tile set $\mathscr{W}_n$ is encoded into a set $\mathscr{C}(\mathscr{W}_n)$ of $6|\mathscr{W}_n|$ convex tiles by replacing top/right colors with asymmetric bumps and bottom/left colors with matching nicks, then dissecting each modified tile into $6$ convex $(5+)$-gons so that any tiling by $\mathscr{C}(\mathscr{W}_n)$ partitions uniquely into 6-tile clusters simulating $\mathscr{W}_n$ edge-to-edge.
2. **Angle and Edge-Length Obstruction Conditions:** Every interior angle exceeds $60^\circ$ (forbidding 3-tile sums equal to $180^\circ$), no pair of interior angles sums to $180^\circ$, and non-shared edges have pairwise distinct lengths, forcing every contact to align matching edges in the exact cluster orientation and ruling out all self-tiling convex pentagon/hexagon families.
3. **Domino Undecidability for Convex Protosets (`glavna`):** Combining the faithful $6$-per-tile reduction with Berger's Halting-to-Domino undecidability proof establishes that deciding whether a finite set of convex prototiles admits a plane tiling is undecidable.

## Verification Artifacts
- Exact Python verifier: `verify_convex_prototile_domino_undecidable.py` (pure stdlib `Fraction` verification of $>60^\circ$ lower angle bounds, non-supplementary angle constraints, unique non-shared edge lengths, $6n$ cluster cardinality, and $2\times 2$ torus Wang-to-cluster bijection).
- Formal Lean 4.36.0 module: `lean/ConvexPrototileDominoUndecidable.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).

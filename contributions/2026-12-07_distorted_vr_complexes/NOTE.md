# Cycle 1406 — Vietoris-Rips Complexes on Distorted Distances

- **arXiv ID**: `2612.07813` (`math.AT`, `math.PR`)
- **Authors**: Mihyun Kang, Michael Kerber, Bria Razanaparany, Ronen Wdowinski
- **Title**: *Vietoris-Rips complexes on distorted distances*

## Key Mathematical Structure
1. **Common-Neighbor Homology Surjection (`lem:alg_subgroup_hom_reduct`)**: If `Y \subseteq K` are clique complexes on the same vertex set such that every edge `(x, y) \in K \setminus Y` has a common neighbor `z` in `Y`, then `[x, y, z]` is a `2`-simplex in `K` with `\partial_2[x, y, z] = [x, y] + [x, z] + [y, z]`, so every `1`-cycle in `K` is homologous modulo boundaries to a `1`-cycle in `Y`, making `H_1(Y) \to H_1(K)` surjective.
2. **Vanishing Threshold Scaling (`thm:nonvanish_to_vanish_upperside`)**: Under coupling `X(m, p) \subseteq VR_1(n, r)` (`p = r / \sqrt{d}`), choosing `c` with `\sqrt{3/2} < c < \epsilon/\sqrt{d}` and `\delta = 1 - c^2 d / \epsilon^2 \in (0, 1)` yields `(\epsilon / \sqrt{d})\sqrt{1 - \delta} = c`, transferring DeMarco-Hamm-Kahn's `H_1(X(m, p)) = 0` regime to `H_1(VR_1(n, r)) = 0` above `\sqrt{3d/2}\sqrt{\log n / n}`.
3. **Maximal-Edge Nonvanishing & Persistence (`lem:det_non_vanish_upper`, `lem:persistent-maximal-edge`)**: If `K_1 \subseteq K_2` share `m` vertices and `K_1` holds `\ge m` edges that remain maximal (outside every triangle) in `K_2`, that `m`-edge subgraph cannot be a forest and therefore supports a `1`-cycle with a maximal edge, forcing a nonzero map `H_1(K_1) \to H_1(K_2)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, zero float): [verify_distorted_vr_complexes.py](verify_distorted_vr_complexes.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [DistortedVRComplexes.lean](lean/DistortedVRComplexes.lean)

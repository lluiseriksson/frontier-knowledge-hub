# Cycle 1407 — Geometric Cochains and Cubical Cochains (FMMS Conjecture)

- **arXiv ID**: `2612.07649` (`math.GT`, `math.AT`)
- **Author**: Hao Yu
- **Title**: *Geometric cochains and cubical cochains: on a conjecture of Friedman, Medina-Mardones and Sinha*

## Key Mathematical Structure
1. **Dyadic Subdivision Chain Map (`sd : K_*(X_n) \to K_*(X_{n+1})`)**: Mapping `[0, 1] \mapsto [0, 1/2] + [1/2, 1]` commutes with boundary `\partial \circ \sd = \sd \circ \partial`, extends functorially by `\sd^{\otimes d}` with unit `+1` coefficients over all `2^d` `d`-subcubes of each `d`-cube, and admits a free complementary basis of size `2^d - 1` per `d`-cube.
2. **Colimit & Strict Mayer-Vietoris Sequence (`lem:free`, `lem:strictMV`)**: On any open `U \subset M`, `\CK_*(U) = \colim_n K_*(X_n(U))` is degreewise free abelian with `H_*(\CK_*(U)) \cong H_*(U; \mathbb{Z})`, and dyadic mesh decay (`\diam \mathrm{st}_n(x) \to 0`) splits `0 \to \CK(U \cap V) \to \CK(U) \oplus \CK(V) \to \CK(U \cup V) \to 0` strictly, dually yielding exact `0 \to D(U \cup V) \xrightarrow{i_D} D(U) \oplus D(V) \xrightarrow{j_D} D(U \cap V) \to 0` with `j_D \circ i_D = 0`.
3. **Resolving the FMMS Conjecture (`thm:transverse-qi`, `thm:allopen`)**: Every open set and manifold without boundary exhibits an isomorphism between geometric cochains and the subdivision colimit-dual cochains `k^*(U)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, zero float): [verify_cubical_geometric_cochains.py](verify_cubical_geometric_cochains.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [CubicalGeometricCochains.lean](lean/CubicalGeometricCochains.lean)

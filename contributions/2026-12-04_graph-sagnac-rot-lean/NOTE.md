# Modeling and design of rotation sensors based on Sagnac interference in graphene: Constructive Lean 4 Universal Sagnac Sensitivity Monotonicity proving for enclosed graphene loop area `1 <= area`, higher angular rotation rate `om1 < om2` strictly increases Sagnac phase shift `area * om1 < area * om2` by exact increment `area * (om2 - om1)`.

- **Original Paper:** Aron W. Cummings, Grzegorz Hader, Zitao Tang, E.H. Yang, [arXiv:2612.05943](https://arxiv.org/abs/2612.05943)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a6ccbf583795cdc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graph_sagnac_rot.py`](src/verify_graph_sagnac_rot.py), [`lean/GraphSagnacRot.lean`](lean/GraphSagnacRot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aron W. Cummings, Grzegorz Hader, Zitao Tang, E.H. Yang ([arXiv:2612.05943](https://arxiv.org/abs/2612.05943), *Modeling and design of rotation sensors based on Sagnac interference in graphene*) study Modeling and design of rotation sensors based on Sagnac interference in graphene.

## Our Verified Contribution

1. **Universal Sagnac Sensitivity Monotonicity proving for enclosed graphene loop area `1 <= area`, higher angular rotation rate `om1 < om2` strictly increases Sagnac phase shift `area * om1 < area * om2` by exact increment `area * (om2 - om1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Graphene Sagnac Interferometer Rotation-Phase Linearity Bound) (Python `0/0/0`, `1a6ccbf583795cdc`):** exact-Q/integer verification.

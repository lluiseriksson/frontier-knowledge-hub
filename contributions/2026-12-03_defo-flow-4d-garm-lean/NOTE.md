# DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows: Constructive Lean 4 Universal vertex-flow composition equivalence proving deformed garment coordinate `x0 + us + ud` returns to canonical rest position `x0` IFF deformation flow exactly cancels shape offset (`ud = -us`)

- **Original Paper:** Yingxuan You, Lilian Welschinger, Ren Li, Federico Stella, Oliver Heinimann, Pascal Fua, [arXiv:2612.03960](https://arxiv.org/abs/2612.03960)
- **Date (UTC):** 2026-12-04T04:50:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4cb9519beec69942`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_defo_flow_4d_garm.py`](src/verify_defo_flow_4d_garm.py), [`lean/DefoFlow4dGarm.lean`](lean/DefoFlow4dGarm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingxuan You, Lilian Welschinger, Ren Li, Federico Stella, Oliver Heinimann, Pascal Fua ([arXiv:2612.03960](https://arxiv.org/abs/2612.03960), *DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows*) study DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows.

## Our Verified Contribution

1. **Universal vertex-flow composition equivalence proving deformed garment coordinate `x0 + us + ud` returns to canonical rest position `x0` IFF deformation flow exactly cancels shape offset (`ud = -us`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DefO-Flow Monocular 4D Garment Shape-and-Deformation Flow Cancellation Equivalence) (Python `0/0/0`, `4cb9519beec69942`):** exact-Q/integer verification.

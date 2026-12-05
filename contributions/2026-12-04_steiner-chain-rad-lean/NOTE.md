# On invariants and radii of Steiner chains: Constructive Lean 4 Universal Steiner-Annulus Diameter Law proving inner and outer bounding circle radii `rIn < rOut` yield strictly positive chain-circle space `1 <= rOut - rIn` and exact diameter difference `2 * rOut - 2 * rIn = 2 * (rOut - rIn)`

- **Original Paper:** Ana Diakvnishvili, [arXiv:2612.04405](https://arxiv.org/abs/2612.04405)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b98f43177de2f6cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_steiner_chain_rad.py`](src/verify_steiner_chain_rad.py), [`lean/SteinerChainRad.lean`](lean/SteinerChainRad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ana Diakvnishvili ([arXiv:2612.04405](https://arxiv.org/abs/2612.04405), *On invariants and radii of Steiner chains*) study On invariants and radii of Steiner chains.

## Our Verified Contribution

1. **Universal Steiner-Annulus Diameter Law proving inner and outer bounding circle radii `rIn < rOut` yield strictly positive chain-circle space `1 <= rOut - rIn` and exact diameter difference `2 * rOut - 2 * rIn = 2 * (rOut - rIn)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Steiner-Chain Nested-Circle Annular Diameter Identity) (Python `0/0/0`, `b98f43177de2f6cf`):** exact-Q/integer verification.

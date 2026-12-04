# Mathematical Analysis of Tourist Circulation and Souvenir Purchasing: A Network Formulation of the Hughes Model Applied to Central Matsuyama: Constructive Lean 4 Universal pedestrian-network node conservation proving that splitting arriving tourist flux `F` into souvenir-purchasing stops `B` and pass-through flow `P` (`B + P = F`) guarantees both streams are bounded by `F` with exact return balance `F - B = P`

- **Original Paper:** Hono Shimizu, Yuya Dan, [arXiv:2612.03387](https://arxiv.org/abs/2612.03387)
- **Date (UTC):** 2026-12-04T02:34:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7607ba8630032dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hughes_tourist_flow.py`](src/verify_hughes_tourist_flow.py), [`lean/HughesTouristFlow.lean`](lean/HughesTouristFlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hono Shimizu, Yuya Dan ([arXiv:2612.03387](https://arxiv.org/abs/2612.03387), *Mathematical Analysis of Tourist Circulation and Souvenir Purchasing: A Network Formulation of the Hughes Model Applied to Central Matsuyama*) study Mathematical Analysis of Tourist Circulation and Souvenir Purchasing: A Network Formulation of the Hughes Model Applied to Central Matsuyama.

## Our Verified Contribution

1. **Universal pedestrian-network node conservation proving that splitting arriving tourist flux `F` into souvenir-purchasing stops `B` and pass-through flow `P` (`B + P = F`) guarantees both streams are bounded by `F` with exact return balance `F - B = P` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hughes Network Tourist Circulation Node Flow Conservation) (Python `0/0/0`, `d7607ba8630032dc`):** exact-Q/integer verification.

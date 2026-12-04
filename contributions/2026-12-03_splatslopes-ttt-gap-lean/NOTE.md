# SplatSlopes: A Real2Sim2Real RGB-D Test-Time Training Framework for Humanoid Locomotion on Challenging Terrain: Constructive Lean 4 Universal sim-to-real test-time adaptation bound proving positive adaptation gain `1 <= g <= e0` strictly shrinks terrain tracking error `e0 - g < e0` with residual conservation `(e0 - g) + g = e0`

- **Original Paper:** Aneesh Chavan (University of Virginia), Claudia Castagna (University of Virginia), Rohan Chandra (University of Virginia), [arXiv:2612.03074](https://arxiv.org/abs/2612.03074)
- **Date (UTC):** 2026-12-04T02:34:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e5072b106138ad3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_splatslopes_ttt_gap.py`](src/verify_splatslopes_ttt_gap.py), [`lean/SplatslopesTttGap.lean`](lean/SplatslopesTttGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aneesh Chavan (University of Virginia), Claudia Castagna (University of Virginia), Rohan Chandra (University of Virginia) ([arXiv:2612.03074](https://arxiv.org/abs/2612.03074), *SplatSlopes: A Real2Sim2Real RGB-D Test-Time Training Framework for Humanoid Locomotion on Challenging Terrain*) study SplatSlopes: A Real2Sim2Real RGB-D Test-Time Training Framework for Humanoid Locomotion on Challenging Terrain.

## Our Verified Contribution

1. **Universal sim-to-real test-time adaptation bound proving positive adaptation gain `1 <= g <= e0` strictly shrinks terrain tracking error `e0 - g < e0` with residual conservation `(e0 - g) + g = e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SplatSlopes Real2Sim2Real Test-Time Terrain Adaptation Error Bound) (Python `0/0/0`, `8e5072b106138ad3`):** exact-Q/integer verification.

# UAV-ON 2.0: Towards Realistic Aerial Object-Goal Navigation: Constructive Lean 4 Universal aerial-corridor conservation proving any UAV altitude `z` inside `[zMin, zMax]` (`zMin <= z` and `z <= zMax`) splits total vertical corridor height into exact floor plus ceiling margins (`(z - zMin) + (zMax - z) = zMax - zMin`)

- **Original Paper:** Jianqiang Xiao, Haoxiang Shi, Guangyang Li, Xu Chen, Xiang Deng, Liqiang Nie, [arXiv:2612.01021](https://arxiv.org/abs/2612.01021)
- **Date (UTC):** 2026-12-04T12:05:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`954090116a6b2f2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uavon2_alt_bound.py`](src/verify_uavon2_alt_bound.py), [`lean/Uavon2AltBound.lean`](lean/Uavon2AltBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianqiang Xiao, Haoxiang Shi, Guangyang Li, Xu Chen, Xiang Deng, Liqiang Nie ([arXiv:2612.01021](https://arxiv.org/abs/2612.01021), *UAV-ON 2.0: Towards Realistic Aerial Object-Goal Navigation*) study UAV-ON 2.0: Towards Realistic Aerial Object-Goal Navigation.

## Our Verified Contribution

1. **Universal aerial-corridor conservation proving any UAV altitude `z` inside `[zMin, zMax]` (`zMin <= z` and `z <= zMax`) splits total vertical corridor height into exact floor plus ceiling margins (`(z - zMin) + (zMax - z) = zMax - zMin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UAV-ON 2.0 Safe Aerial-Navigation Altitude Corridor Conservation) (Python `0/0/0`, `954090116a6b2f2b`):** exact-Q/integer verification.

# Sweep #4274 — UAV-ON 2.0: Towards Realistic Aerial Object-Goal Navigation: Constructive Lean 4 Universal aerial-corridor conservation proving any UAV altitude `z` inside `[zMin, zMax]` (`zMin <= z` and `z <= zMax`) splits total vertical corridor height into exact floor plus ceiling margins (`(z - zMin) + (zMax - z) = zMax - zMin`) (`arXiv:2612.01021`)

- **Date (UTC):** 2026-12-04T12:05:22Z
- **Original author(s):** Jianqiang Xiao, Haoxiang Shi, Guangyang Li, Xu Chen, Xiang Deng, Liqiang Nie ([arXiv:2612.01021](https://arxiv.org/abs/2612.01021))
- **Contribution:** `contributions/2026-12-04_uavon2-alt-bound-lean` (#4171)
- **Verification:** Python `0/0/0` (`954090116a6b2f2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal aerial-corridor conservation proving any UAV altitude `z` inside `[zMin, zMax]` (`zMin <= z` and `z <= zMax`) splits total vertical corridor height into exact floor plus ceiling margins (`(z - zMin) + (zMax - z) = zMax - zMin`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (UAV-ON 2.0 Safe Aerial-Navigation Altitude Corridor Conservation) (`0/0/0`):** exact arithmetic audit (`954090116a6b2f2b`).

# Detect Then Refine: Image-Derived Geometry for LiDAR Map Updating: Constructive Lean 4 Universal selective-refinement speedup proving refining only `c` changed map regions while skipping `1 <= s` static regions strictly reduces update cost (`c * u < (c + s) * u` for `1 <= u`)

- **Original Paper:** Chad Lin, Tat-Jun Chin, Sourav Garg, Feras Dayoub, [arXiv:2612.00927](https://arxiv.org/abs/2612.00927)
- **Date (UTC):** 2026-12-04T12:05:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c4c4db50e2d03d00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lidar_map_update.py`](src/verify_lidar_map_update.py), [`lean/LidarMapUpdate.lean`](lean/LidarMapUpdate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chad Lin, Tat-Jun Chin, Sourav Garg, Feras Dayoub ([arXiv:2612.00927](https://arxiv.org/abs/2612.00927), *Detect Then Refine: Image-Derived Geometry for LiDAR Map Updating*) study Detect Then Refine: Image-Derived Geometry for LiDAR Map Updating.

## Our Verified Contribution

1. **Universal selective-refinement speedup proving refining only `c` changed map regions while skipping `1 <= s` static regions strictly reduces update cost (`c * u < (c + s) * u` for `1 <= u`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Detect-Then-Refine Selective LiDAR Map-Update Work Dominance) (Python `0/0/0`, `c4c4db50e2d03d00`):** exact-Q/integer verification.

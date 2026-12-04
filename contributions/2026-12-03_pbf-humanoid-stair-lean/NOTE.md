# Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain: Constructive Lean 4 Universal structured-terrain elevation induction proving recursive staircase belief tracking `climb h k` matches exact linear elevation `k * h` for all riser heights `h` and step counts `k`

- **Original Paper:** Seokju Lee, Jeonghyeok Lim, Jeongtae Lee, Byungwook Lee, Dongil Park, Kyung-Soo Kim, [arXiv:2612.02168](https://arxiv.org/abs/2612.02168)
- **Date (UTC):** 2026-12-04T04:50:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19d059132f313e59`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pbf_humanoid_stair.py`](src/verify_pbf_humanoid_stair.py), [`lean/PbfHumanoidStair.lean`](lean/PbfHumanoidStair.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seokju Lee, Jeonghyeok Lim, Jeongtae Lee, Byungwook Lee, Dongil Park, Kyung-Soo Kim ([arXiv:2612.02168](https://arxiv.org/abs/2612.02168), *Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain*) study Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain.

## Our Verified Contribution

1. **Universal structured-terrain elevation induction proving recursive staircase belief tracking `climb h k` matches exact linear elevation `k * h` for all riser heights `h` and step counts `k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Persistent Belief Filtering Regular-Staircase Proprioceptive Elevation Recursion) (Python `0/0/0`, `19d059132f313e59`):** exact-Q/integer verification.

# DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory: Constructive Lean 4 Universal deterministic ego-rollout composition proving advancing `k1` steps then `k2` steps at velocity `v` equals a direct `k1 + k2` step (`(x0 + k1*v) + k2*v = x0 + (k1 + k2)*v`)

- **Original Paper:** Min-Seop Kwak, Hyelin Nam, Yunhao Luo, Praveen Abbaraju, Subrata Kumar Kundu, Seungryong Kim, [arXiv:2612.04169](https://arxiv.org/abs/2612.04169)
- **Date (UTC):** 2026-12-04T02:34:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f45d75707d198848`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_driveblox_ego_det.py`](src/verify_driveblox_ego_det.py), [`lean/DrivebloxEgoDet.lean`](lean/DrivebloxEgoDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Min-Seop Kwak, Hyelin Nam, Yunhao Luo, Praveen Abbaraju, Subrata Kumar Kundu, Seungryong Kim ([arXiv:2612.04169](https://arxiv.org/abs/2612.04169), *DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory*) study DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory.

## Our Verified Contribution

1. **Universal deterministic ego-rollout composition proving advancing `k1` steps then `k2` steps at velocity `v` equals a direct `k1 + k2` step (`(x0 + k1*v) + k2*v = x0 + (k1 + k2)*v`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DriveBlox Code-Defined Ego-Motion Deterministic Trajectory Composition) (Python `0/0/0`, `f45d75707d198848`):** exact-Q/integer verification.

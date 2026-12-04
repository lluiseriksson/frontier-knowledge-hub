# Trustworthy and Efficient Map-Free LiDAR Localization via Scan-Pose Alignment and Flow-Matching: Constructive Lean 4 Universal Scan-Pose Flow Contraction proving positive iterative alignment gain `gain >= 1` (`eFlow + gain = eInit`) strictly decreases both translational error `eFlow < eInit` and squared pose error `eFlow * eFlow < eInit * eInit`

- **Original Paper:** Haoze Chang, Dunqiang Liu, Minghang Zhu, Wen Li, Sheng Ao, Siqi Shen, Chenglu Wen, Cheng Wang, [arXiv:2612.05240](https://arxiv.org/abs/2612.05240)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`762fd5c2b6cd68df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mapfree_lidar_fm.py`](src/verify_mapfree_lidar_fm.py), [`lean/MapfreeLidarFm.lean`](lean/MapfreeLidarFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoze Chang, Dunqiang Liu, Minghang Zhu, Wen Li, Sheng Ao, Siqi Shen, Chenglu Wen, Cheng Wang ([arXiv:2612.05240](https://arxiv.org/abs/2612.05240), *Trustworthy and Efficient Map-Free LiDAR Localization via Scan-Pose Alignment and Flow-Matching*) study Trustworthy and Efficient Map-Free LiDAR Localization via Scan-Pose Alignment and Flow-Matching.

## Our Verified Contribution

1. **Universal Scan-Pose Flow Contraction proving positive iterative alignment gain `gain >= 1` (`eFlow + gain = eInit`) strictly decreases both translational error `eFlow < eInit` and squared pose error `eFlow * eFlow < eInit * eInit` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Map-Free LiDAR Flow-Matching Pose-Alignment Error Contraction) (Python `0/0/0`, `762fd5c2b6cd68df`):** exact-Q/integer verification.

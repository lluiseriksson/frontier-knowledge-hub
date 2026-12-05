# Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes: Constructive Lean 4 Universal Sensor-Fusion Information Dominance proving fusing positive RGB (`1 <= iRgb`) and depth (`1 <= iDep`) cluster-robust Fisher traces strictly dominates either individual sensor `max iRgb iDep < iRgb + iDep`

- **Original Paper:** Gaia Borghi, João Carlos Virgolino Soares, Claudio Semini, [arXiv:2612.06255](https://arxiv.org/abs/2612.06255)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f5e63ac7999b3f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clust_rgbd_gs.py`](src/verify_clust_rgbd_gs.py), [`lean/ClustRgbdGs.lean`](lean/ClustRgbdGs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gaia Borghi, João Carlos Virgolino Soares, Claudio Semini ([arXiv:2612.06255](https://arxiv.org/abs/2612.06255), *Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes*) study Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes.

## Our Verified Contribution

1. **Universal Sensor-Fusion Information Dominance proving fusing positive RGB (`1 <= iRgb`) and depth (`1 <= iDep`) cluster-robust Fisher traces strictly dominates either individual sensor `max iRgb iDep < iRgb + iDep` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cluster-Robust RGB-D 3DGS SLAM Additive Information-Fusion Gain) (Python `0/0/0`, `5f5e63ac7999b3f9`):** exact-Q/integer verification.

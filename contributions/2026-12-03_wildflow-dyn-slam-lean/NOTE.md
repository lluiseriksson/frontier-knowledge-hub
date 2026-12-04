# WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning: Constructive Lean 4 Universal dynamic-masking conservation proving downweighting `d <= T` moving-object pixels isolates exact `T - d` static background pixels for camera pose tracking, equaling full-frame static SLAM IFF `d = 0`

- **Original Paper:** Namtae Kim, Haebeom Jung, Jaesik Park, [arXiv:2612.03881](https://arxiv.org/abs/2612.03881)
- **Date (UTC):** 2026-12-04T04:50:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db5a9a2e35f39944`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wildflow_dyn_slam.py`](src/verify_wildflow_dyn_slam.py), [`lean/WildflowDynSlam.lean`](lean/WildflowDynSlam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Namtae Kim, Haebeom Jung, Jaesik Park ([arXiv:2612.03881](https://arxiv.org/abs/2612.03881), *WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning*) study WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning.

## Our Verified Contribution

1. **Universal dynamic-masking conservation proving downweighting `d <= T` moving-object pixels isolates exact `T - d` static background pixels for camera pose tracking, equaling full-frame static SLAM IFF `d = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WildFlow Dynamic SLAM Static-vs-Dynamic Pixel Partition Conservation) (Python `0/0/0`, `db5a9a2e35f39944`):** exact-Q/integer verification.

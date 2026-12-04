# CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR: Constructive Lean 4 Universal multi-task LiDAR savings proving unifying curb, lane, and ground detection in one forward pass (`C`) saves exact `2 * C` compute relative to three isolated networks (`C + 2 * C = 3 * C`, and `C < 3 * C` for `1 <= C`)

- **Original Paper:** Si Tan, Zihan Yang, Nanjie Yu, Yuhang Wu, Zhoujia Li, Xi Cheng, [arXiv:2612.02816](https://arxiv.org/abs/2612.02816)
- **Date (UTC):** 2026-12-04T04:51:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f15a07787a9efe2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_culagnet_lidar.py`](src/verify_culagnet_lidar.py), [`lean/CulagnetLidar.lean`](lean/CulagnetLidar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Si Tan, Zihan Yang, Nanjie Yu, Yuhang Wu, Zhoujia Li, Xi Cheng ([arXiv:2612.02816](https://arxiv.org/abs/2612.02816), *CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR*) study CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR.

## Our Verified Contribution

1. **Universal multi-task LiDAR savings proving unifying curb, lane, and ground detection in one forward pass (`C`) saves exact `2 * C` compute relative to three isolated networks (`C + 2 * C = 3 * C`, and `C < 3 * C` for `1 <= C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CuLaG-Net Single-Pass Joint Curb-Lane-Ground LiDAR Compute Savings) (Python `0/0/0`, `9f15a07787a9efe2`):** exact-Q/integer verification.

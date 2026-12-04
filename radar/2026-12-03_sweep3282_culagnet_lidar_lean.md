# Sweep #3282 — CuLaG-Net: An Ultra Fast, Physically Grounded Network for Joint Curb, Lane, and Ground Detection from LiDAR: Constructive Lean 4 Universal multi-task LiDAR savings proving unifying curb, lane, and ground detection in one forward pass (`C`) saves exact `2 * C` compute relative to three isolated networks (`C + 2 * C = 3 * C`, and `C < 3 * C` for `1 <= C`) (`arXiv:2612.02816`)

- **Date (UTC):** 2026-12-04T04:51:36Z
- **Original author(s):** Si Tan, Zihan Yang, Nanjie Yu, Yuhang Wu, Zhoujia Li, Xi Cheng ([arXiv:2612.02816](https://arxiv.org/abs/2612.02816))
- **Contribution:** `contributions/2026-12-03_culagnet-lidar-lean` (#3191)
- **Verification:** Python `0/0/0` (`9f15a07787a9efe2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal multi-task LiDAR savings proving unifying curb, lane, and ground detection in one forward pass (`C`) saves exact `2 * C` compute relative to three isolated networks (`C + 2 * C = 3 * C`, and `C < 3 * C` for `1 <= C`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CuLaG-Net Single-Pass Joint Curb-Lane-Ground LiDAR Compute Savings) (`0/0/0`):** exact arithmetic audit (`9f15a07787a9efe2`).

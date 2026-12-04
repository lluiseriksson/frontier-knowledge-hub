# Sweep #5241 — Trustworthy and Efficient Map-Free LiDAR Localization via Scan-Pose Alignment and Flow-Matching: Constructive Lean 4 Universal Scan-Pose Flow Contraction proving positive iterative alignment gain `gain >= 1` (`eFlow + gain = eInit`) strictly decreases both translational error `eFlow < eInit` and squared pose error `eFlow * eFlow < eInit * eInit` (`arXiv:2612.05240`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Haoze Chang, Dunqiang Liu, Minghang Zhu, Wen Li, Sheng Ao, Siqi Shen, Chenglu Wen, Cheng Wang ([arXiv:2612.05240](https://arxiv.org/abs/2612.05240))
- **Contribution:** `contributions/2026-12-04_mapfree-lidar-fm-lean` (#5077)
- **Verification:** Python `0/0/0` (`762fd5c2b6cd68df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Scan-Pose Flow Contraction proving positive iterative alignment gain `gain >= 1` (`eFlow + gain = eInit`) strictly decreases both translational error `eFlow < eInit` and squared pose error `eFlow * eFlow < eInit * eInit` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Map-Free LiDAR Flow-Matching Pose-Alignment Error Contraction) (`0/0/0`):** exact arithmetic audit (`762fd5c2b6cd68df`).

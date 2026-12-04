# Sweep #3311 — CoLSI: A benchmark for cooperative UAV landing perception and surface tilt estimation: Constructive Lean 4 Universal safe-touchdown margin conservation proving whenever estimated landing-surface tilt respects overturn threshold `tilt <= tiltMax`, actual tilt plus safety margin sums identically to `tiltMax` (`arXiv:2612.02653`)

- **Date (UTC):** 2026-12-04T04:51:41Z
- **Original author(s):** Zhongtian Wang, Yiquan Wu, Shipeng Zhou ([arXiv:2612.02653](https://arxiv.org/abs/2612.02653))
- **Contribution:** `contributions/2026-12-03_colsi-uav-tilt-lean` (#3220)
- **Verification:** Python `0/0/0` (`02e79c4b6e5c9a71`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal safe-touchdown margin conservation proving whenever estimated landing-surface tilt respects overturn threshold `tilt <= tiltMax`, actual tilt plus safety margin sums identically to `tiltMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoLSI Cooperative UAV Landing Safe Surface-Tilt Margin Conservation) (`0/0/0`):** exact arithmetic audit (`02e79c4b6e5c9a71`).

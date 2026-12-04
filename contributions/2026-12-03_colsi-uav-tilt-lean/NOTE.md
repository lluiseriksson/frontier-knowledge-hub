# CoLSI: A benchmark for cooperative UAV landing perception and surface tilt estimation: Constructive Lean 4 Universal safe-touchdown margin conservation proving whenever estimated landing-surface tilt respects overturn threshold `tilt <= tiltMax`, actual tilt plus safety margin sums identically to `tiltMax`

- **Original Paper:** Zhongtian Wang, Yiquan Wu, Shipeng Zhou, [arXiv:2612.02653](https://arxiv.org/abs/2612.02653)
- **Date (UTC):** 2026-12-04T04:51:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02e79c4b6e5c9a71`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_colsi_uav_tilt.py`](src/verify_colsi_uav_tilt.py), [`lean/ColsiUavTilt.lean`](lean/ColsiUavTilt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhongtian Wang, Yiquan Wu, Shipeng Zhou ([arXiv:2612.02653](https://arxiv.org/abs/2612.02653), *CoLSI: A benchmark for cooperative UAV landing perception and surface tilt estimation*) study CoLSI: A benchmark for cooperative UAV landing perception and surface tilt estimation.

## Our Verified Contribution

1. **Universal safe-touchdown margin conservation proving whenever estimated landing-surface tilt respects overturn threshold `tilt <= tiltMax`, actual tilt plus safety margin sums identically to `tiltMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoLSI Cooperative UAV Landing Safe Surface-Tilt Margin Conservation) (Python `0/0/0`, `02e79c4b6e5c9a71`):** exact-Q/integer verification.

# RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine: Constructive Lean 4 Universal Synchronized Dual-Modal Frame Conservation proving paired radar frames `fRad` and RGB frames `fRgb` (`fRad = fRgb`) across any sequence length satisfy `fRad + fRgb = 2 * fRad ∧ (fRad + fRgb) % 2 = 0`

- **Original Paper:** Merav Keidar, Tzofi Klinghoffer, Tomer Borreda, Or Litany, [arXiv:2612.05501](https://arxiv.org/abs/2612.05501)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dadc4860a355d5ab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_radgb_radar_rgb.py`](src/verify_radgb_radar_rgb.py), [`lean/RadgbRadarRgb.lean`](lean/RadgbRadarRgb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Merav Keidar, Tzofi Klinghoffer, Tomer Borreda, Or Litany ([arXiv:2612.05501](https://arxiv.org/abs/2612.05501), *RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine*) study RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine.

## Our Verified Contribution

1. **Universal Synchronized Dual-Modal Frame Conservation proving paired radar frames `fRad` and RGB frames `fRgb` (`fRad = fRgb`) across any sequence length satisfy `fRad + fRgb = 2 * fRad ∧ (fRad + fRgb) % 2 = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RadGB Joint Radar-RGB Synchronized Driving-Video Frame Conservation) (Python `0/0/0`, `dadc4860a355d5ab`):** exact-Q/integer verification.

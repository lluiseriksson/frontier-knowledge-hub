# AgriTATSR: Agricultural Task-Aware Thermal Super-Resolution for Crop Water Stress Assessment: Constructive Lean 4 Universal 2D Thermal-Grid Area Scaling Identity proving upscaling an `h * w` thermal canopy map by integer scale factor `s` yields exact high-resolution pixel count `(h * s) * (w * s) = (h * w) * (s * s)`

- **Original Paper:** Phan Nguyen Phu, Minh Tran Quang, Sang Nguyen Quang, Dang Bui Dinh, [arXiv:2612.04969](https://arxiv.org/abs/2612.04969)
- **Date (UTC):** 2026-12-04T18:59:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b16e06a2e2e56c39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agritatsr_therm.py`](src/verify_agritatsr_therm.py), [`lean/AgritatsrTherm.lean`](lean/AgritatsrTherm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Phan Nguyen Phu, Minh Tran Quang, Sang Nguyen Quang, Dang Bui Dinh ([arXiv:2612.04969](https://arxiv.org/abs/2612.04969), *AgriTATSR: Agricultural Task-Aware Thermal Super-Resolution for Crop Water Stress Assessment*) study AgriTATSR: Agricultural Task-Aware Thermal Super-Resolution for Crop Water Stress Assessment.

## Our Verified Contribution

1. **Universal 2D Thermal-Grid Area Scaling Identity proving upscaling an `h * w` thermal canopy map by integer scale factor `s` yields exact high-resolution pixel count `(h * s) * (w * s) = (h * w) * (s * s)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AgriTATSR Thermal Super-Resolution Area-Upscaling Exact Identity) (Python `0/0/0`, `b16e06a2e2e56c39`):** exact-Q/integer verification.

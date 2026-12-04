# Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas: Constructive Lean 4 Universal Panorama-FoV Conservation proving photograph horizontal FoV `fov` plus uncaptured panorama arc `rem` summing to full 360 degrees (`fov + rem = 360`) enforce `fov <= 360 ∧ 360 - fov = rem`

- **Original Paper:** Martin Kubicka, Martin Cadik, Tomas Polasek, [arXiv:2612.05452](https://arxiv.org/abs/2612.05452)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b5cacd7f4f2c910`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_photo2pano_fov.py`](src/verify_photo2pano_fov.py), [`lean/Photo2panoFov.lean`](lean/Photo2panoFov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin Kubicka, Martin Cadik, Tomas Polasek ([arXiv:2612.05452](https://arxiv.org/abs/2612.05452), *Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas*) study Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas.

## Our Verified Contribution

1. **Universal Panorama-FoV Conservation proving photograph horizontal FoV `fov` plus uncaptured panorama arc `rem` summing to full 360 degrees (`fov + rem = 360`) enforce `fov <= 360 ∧ 360 - fov = rem` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photo2Pano Cross-Modal Panorama Field-of-View Angular Containment Bound) (Python `0/0/0`, `8b5cacd7f4f2c910`):** exact-Q/integer verification.

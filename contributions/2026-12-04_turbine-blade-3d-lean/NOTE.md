# Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images: Constructive Lean 4 Universal stereo-overlap coverage proving capturing `1 <= N` overlapping high-resolution blade segments of step `s = span - ov` (`ov < span`) strictly increases total reconstructed leading-edge span as `N` grows (`N * (span - ov) < (N + 1) * (span - ov)`)

- **Original Paper:** Jonathan Sterckx, Michiel Vlaminck, Koenraad De Bauw, Hiep Luong, [arXiv:2612.01372](https://arxiv.org/abs/2612.01372)
- **Date (UTC):** 2026-12-04T09:45:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`15c327f51e2d07af`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_turbine_blade_3d.py`](src/verify_turbine_blade_3d.py), [`lean/TurbineBlade3d.lean`](lean/TurbineBlade3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan Sterckx, Michiel Vlaminck, Koenraad De Bauw, Hiep Luong ([arXiv:2612.01372](https://arxiv.org/abs/2612.01372), *Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images*) study Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images.

## Our Verified Contribution

1. **Universal stereo-overlap coverage proving capturing `1 <= N` overlapping high-resolution blade segments of step `s = span - ov` (`ov < span`) strictly increases total reconstructed leading-edge span as `N` grows (`N * (span - ov) < (N + 1) * (span - ov)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Wind-Turbine Leading-Edge Multi-View Overlap Span Bound) (Python `0/0/0`, `15c327f51e2d07af`):** exact-Q/integer verification.

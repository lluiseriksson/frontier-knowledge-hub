# Sweep #4131 — Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images: Constructive Lean 4 Universal stereo-overlap coverage proving capturing `1 <= N` overlapping high-resolution blade segments of step `s = span - ov` (`ov < span`) strictly increases total reconstructed leading-edge span as `N` grows (`N * (span - ov) < (N + 1) * (span - ov)`) (`arXiv:2612.01372`)

- **Date (UTC):** 2026-12-04T09:45:20Z
- **Original author(s):** Jonathan Sterckx, Michiel Vlaminck, Koenraad De Bauw, Hiep Luong ([arXiv:2612.01372](https://arxiv.org/abs/2612.01372))
- **Contribution:** `contributions/2026-12-04_turbine-blade-3d-lean` (#4031)
- **Verification:** Python `0/0/0` (`15c327f51e2d07af`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal stereo-overlap coverage proving capturing `1 <= N` overlapping high-resolution blade segments of step `s = span - ov` (`ov < span`) strictly increases total reconstructed leading-edge span as `N` grows (`N * (span - ov) < (N + 1) * (span - ov)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Wind-Turbine Leading-Edge Multi-View Overlap Span Bound) (`0/0/0`):** exact arithmetic audit (`15c327f51e2d07af`).

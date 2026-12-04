# Sweep #3968 — Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM: Constructive Lean 4 Universal metric-scale bias law proving an overestimated depth-scale factor (`sTrue <= sEst`) induces exact linear metric drift `(sEst - sTrue) * z = sEst * z - sTrue * z` along any visual ray depth `z` (`arXiv:2612.01853`)

- **Date (UTC):** 2026-12-04T09:44:45Z
- **Original author(s):** Marco Giberna, Miguel Fernandez-Cortizas, Jose Luis Sanchez-Lopez, Holger Voos ([arXiv:2612.01853](https://arxiv.org/abs/2612.01853))
- **Contribution:** `contributions/2026-12-04_slam-depth-bias-lean` (#3868)
- **Verification:** Python `0/0/0` (`7375bafdb298aca2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal metric-scale bias law proving an overestimated depth-scale factor (`sTrue <= sEst`) induces exact linear metric drift `(sEst - sTrue) * z = sEst * z - sTrue * z` along any visual ray depth `z` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Monocular-Inertial SLAM Depth-Lifted Scale-Bias Identity) (`0/0/0`):** exact arithmetic audit (`7375bafdb298aca2`).

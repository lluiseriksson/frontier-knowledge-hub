# Sweep #4102 — Redraft, Don't Resample: When Test-Time Compute Scales in Generative 3D Reconstruction: Constructive Lean 4 Universal test-time redraft dominance proving running one initial 3D pass `cInit` plus `1 <= K` cheaper redrafts (`cRed < cInit`) strictly beats `K + 1` full resamplings (`cInit + K * cRed < (K + 1) * cInit`) (`arXiv:2612.01457`)

- **Date (UTC):** 2026-12-04T09:45:14Z
- **Original author(s):** Xinrun Li, Jianyun Xu, Xingliang Liu, Xianming Zeng, Su Wang, Varun Ojha ([arXiv:2612.01457](https://arxiv.org/abs/2612.01457))
- **Contribution:** `contributions/2026-12-04_redraft-3d-tt-scale-lean` (#4002)
- **Verification:** Python `0/0/0` (`87eed3b05ab45b86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal test-time redraft dominance proving running one initial 3D pass `cInit` plus `1 <= K` cheaper redrafts (`cRed < cInit`) strictly beats `K + 1` full resamplings (`cInit + K * cRed < (K + 1) * cInit`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Generative 3D Test-Time Redrafting vs Full-Resampling Dominance) (`0/0/0`):** exact arithmetic audit (`87eed3b05ab45b86`).

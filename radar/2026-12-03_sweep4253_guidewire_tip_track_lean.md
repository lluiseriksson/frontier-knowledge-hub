# Sweep #4253 — A Vision Model for Localisation and Motion Prediction in Autonomous Guidewire Navigation: Constructive Lean 4 Universal endovascular clearance safety proving keeping predicted guidewire tip offset strictly inside vessel lumen radius (`dTip < rVes`) guarantees strictly positive wall clearance (`1 <= rVes - dTip` and `dTip + (rVes - dTip) = rVes`) (`arXiv:2612.01074`)

- **Date (UTC):** 2026-12-04T12:05:18Z
- **Original author(s):** Phurin Rintanalert, Weiyuan Deng, Harry Robertshaw, Thomas Booth, Alejandro Granados ([arXiv:2612.01074](https://arxiv.org/abs/2612.01074))
- **Contribution:** `contributions/2026-12-04_guidewire-tip-track-lean` (#4150)
- **Verification:** Python `0/0/0` (`c48f985b7a1ce3cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal endovascular clearance safety proving keeping predicted guidewire tip offset strictly inside vessel lumen radius (`dTip < rVes`) guarantees strictly positive wall clearance (`1 <= rVes - dTip` and `dTip + (rVes - dTip) = rVes`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Autonomous Guidewire Navigation Vessel-Wall Clearance Invariant) (`0/0/0`):** exact arithmetic audit (`c48f985b7a1ce3cd`).

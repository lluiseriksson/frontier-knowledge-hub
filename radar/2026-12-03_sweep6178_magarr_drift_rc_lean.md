# Sweep #6178 — Physics-Informed Adaptive Weighted Reconstruction for Drift Error Correction of Magnetic-Array Current Sensors: Constructive Lean 4 Universal Array-Wide Drift Reduction proving adaptive weighted correction lowering per-sensor drift error `eCorr < eRaw` across `1 <= nSen` Hall/TMR probes strictly decreases cumulative array error `nSen * eCorr < nSen * eRaw` by exact `nSen * (eRaw - eCorr)`. (`arXiv:2612.05514`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Keyu Hou, Zhengwei Qu, Xiaohu Liu, Shisong Li ([arXiv:2612.05514](https://arxiv.org/abs/2612.05514))
- **Contribution:** `contributions/2026-12-04_magarr-drift-rc-lean` (#5965)
- **Verification:** Python `0/0/0` (`c869000b34aaffee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Array-Wide Drift Reduction proving adaptive weighted correction lowering per-sensor drift error `eCorr < eRaw` across `1 <= nSen` Hall/TMR probes strictly decreases cumulative array error `nSen * eCorr < nSen * eRaw` by exact `nSen * (eRaw - eCorr)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Magnetic-Array Current Sensor Adaptive Drift-Error Reduction) (`0/0/0`):** exact arithmetic audit (`c869000b34aaffee`).

# Sweep #2844 — RACE: Real-Time Adaptive Camera Calibration via Control Theory: Constructive Lean 4 Universal intrinsic-drift compensation identity proving `(f0 + d) - d_hat = f0 + (d - d_hat)`, so exact focal-length calibration recovery holds IFF estimator tracks thermal drift (`d_hat = d`) (`arXiv:2612.02807`)

- **Date (UTC):** 2026-12-04T02:34:57Z
- **Original author(s):** Hemant Kumar, Kaustubh Joshi, Nikhil Chopra ([arXiv:2612.02807](https://arxiv.org/abs/2612.02807))
- **Contribution:** `contributions/2026-12-03_race-adapt-cam-cal-lean` (#2769)
- **Verification:** Python `0/0/0` (`f96e47600adfb3f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal intrinsic-drift compensation identity proving `(f0 + d) - d_hat = f0 + (d - d_hat)`, so exact focal-length calibration recovery holds IFF estimator tracks thermal drift (`d_hat = d`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RACE Real-Time Adaptive Camera Calibration Drift-Cancellation Identity) (`0/0/0`):** exact arithmetic audit (`f96e47600adfb3f5`).

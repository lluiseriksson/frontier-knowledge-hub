# RACE: Real-Time Adaptive Camera Calibration via Control Theory: Constructive Lean 4 Universal intrinsic-drift compensation identity proving `(f0 + d) - d_hat = f0 + (d - d_hat)`, so exact focal-length calibration recovery holds IFF estimator tracks thermal drift (`d_hat = d`)

- **Original Paper:** Hemant Kumar, Kaustubh Joshi, Nikhil Chopra, [arXiv:2612.02807](https://arxiv.org/abs/2612.02807)
- **Date (UTC):** 2026-12-04T02:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f96e47600adfb3f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_race_adapt_cam_cal.py`](src/verify_race_adapt_cam_cal.py), [`lean/RaceAdaptCamCal.lean`](lean/RaceAdaptCamCal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hemant Kumar, Kaustubh Joshi, Nikhil Chopra ([arXiv:2612.02807](https://arxiv.org/abs/2612.02807), *RACE: Real-Time Adaptive Camera Calibration via Control Theory*) study RACE: Real-Time Adaptive Camera Calibration via Control Theory.

## Our Verified Contribution

1. **Universal intrinsic-drift compensation identity proving `(f0 + d) - d_hat = f0 + (d - d_hat)`, so exact focal-length calibration recovery holds IFF estimator tracks thermal drift (`d_hat = d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RACE Real-Time Adaptive Camera Calibration Drift-Cancellation Identity) (Python `0/0/0`, `f96e47600adfb3f5`):** exact-Q/integer verification.

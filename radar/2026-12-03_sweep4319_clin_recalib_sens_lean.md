# Sweep #4319 — Sensitivity of Clinical Release Decisions to Scarce-Label Recalibration: Constructive Lean 4 Universal recalibration-flip witness proving whenever a clinical model's score clears the old release gate (`tOld <= s`) yet fails the recalibrated gate (`s < tNew`), threshold shift `tNew - tOld` is strictly positive (`1 <= tNew - tOld` and `tNew - tOld = (tNew - s) + (s - tOld)`) (`arXiv:2612.00918`)

- **Date (UTC):** 2026-12-04T12:05:32Z
- **Original author(s):** Yaser Kord, Vida Jaberi, Moritz Hess, Jens Timmer ([arXiv:2612.00918](https://arxiv.org/abs/2612.00918))
- **Contribution:** `contributions/2026-12-04_clin-recalib-sens-lean` (#4216)
- **Verification:** Python `0/0/0` (`f1d411e001f0a37a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal recalibration-flip witness proving whenever a clinical model's score clears the old release gate (`tOld <= s`) yet fails the recalibrated gate (`s < tNew`), threshold shift `tNew - tOld` is strictly positive (`1 <= tNew - tOld` and `tNew - tOld = (tNew - s) + (s - tOld)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Scarce-Label Clinical-Release Threshold-Flip Sensitivity Bound) (`0/0/0`):** exact arithmetic audit (`f1d411e001f0a37a`).

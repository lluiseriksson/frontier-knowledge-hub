# Sweep #5876 — Projection compensates for an overestimated Polyak target: Constructive Lean 4 Universal Polyak Overestimation Gap proving an overestimated optimum `fStar < fHat` produces strictly positive target error `1 <= fHat - fStar` with exact target identity `fStar + (fHat - fStar) = fHat` (`arXiv:2612.04757`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Jon Lee ([arXiv:2612.04757](https://arxiv.org/abs/2612.04757))
- **Contribution:** `contributions/2026-12-04_polyak-overest-p-lean` (#5700)
- **Verification:** Python `0/0/0` (`e92790511fd7ad47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Polyak Overestimation Gap proving an overestimated optimum `fStar < fHat` produces strictly positive target error `1 <= fHat - fStar` with exact target identity `fStar + (fHat - fStar) = fHat` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Projected Polyak-Stepsize Overestimated-Target Margin Law) (`0/0/0`):** exact arithmetic audit (`e92790511fd7ad47`).

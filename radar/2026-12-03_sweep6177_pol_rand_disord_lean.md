# Sweep #6177 — Light polarization randomization in disordered systems: Constructive Lean 4 Universal Physical Stokes-Vector Bound proving partially polarized Stokes components `s1^2 + s2^2 + s3^2 <= s0^2` decompose total squared intensity exactly into polarized squared norm plus unpolarized deficit `(s1^2 + s2^2 + s3^2) + (s0^2 - (s1^2 + s2^2 + s3^2)) = s0^2`. (`arXiv:2612.05504`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Roman S. Puzko, Anton I. Ignatov, Alexander M. Merzlikin ([arXiv:2612.05504](https://arxiv.org/abs/2612.05504))
- **Contribution:** `contributions/2026-12-04_pol-rand-disord-lean` (#5964)
- **Verification:** Python `0/0/0` (`258ee3962b7a9fd2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Physical Stokes-Vector Bound proving partially polarized Stokes components `s1^2 + s2^2 + s3^2 <= s0^2` decompose total squared intensity exactly into polarized squared norm plus unpolarized deficit `(s1^2 + s2^2 + s3^2) + (s0^2 - (s1^2 + s2^2 + s3^2)) = s0^2`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Stokes-Mueller Polarization Randomization Depolarization Deficit) (`0/0/0`):** exact arithmetic audit (`258ee3962b7a9fd2`).

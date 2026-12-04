# Sweep #2571 — SteerSlider: Continuous Appearance Editing of 3D Assets: Constructive Lean 4 Universal semantic-slider trajectory additivity (`z(t1 + t2) = z(t1) + t2 * v`) and quadratic displacement proportionality `(z(t2) - z(t1))^2 = (t2 - t1)^2 * v^2` (`arXiv:2612.01602`)

- **Date (UTC):** 2026-12-04T02:34:13Z
- **Original author(s):** Yiping Han, Andrea Rigo, Tao Wu, Serkan Sulun, Muhammad Atif Butt, Luca Stornaiuolo ([arXiv:2612.01602](https://arxiv.org/abs/2612.01602))
- **Contribution:** `contributions/2026-12-03_steerslider-3d-path-lean` (#2496)
- **Verification:** Python `0/0/0` (`6123837c1c69dd71`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal semantic-slider trajectory additivity (`z(t1 + t2) = z(t1) + t2 * v`) and quadratic displacement proportionality `(z(t2) - z(t1))^2 = (t2 - t1)^2 * v^2` (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SteerSlider Continuous 3D Appearance Path Additivity and Step Scaling) (`0/0/0`):** exact arithmetic audit (`6123837c1c69dd71`).

# Sweep #2569 — Evaluating Super-Resolution Models for Real-World Sentinel-2 Applications: A Case Study: Constructive Lean 4 Universal constant-reflectance downsampling conservation (`(k * k * c) / (k * k) = c` for `0 < k`) and strict quadratic pixel-density growth (`k1 < k2 => k1^2 < k2^2`) (`arXiv:2612.01662`)

- **Date (UTC):** 2026-12-04T02:34:13Z
- **Original author(s):** Ron Mühlhaus, Sandeep Kumar Jangir, Cecilia Curreli, Paul Karlshöfer, Daniel Cremers ([arXiv:2612.01662](https://arxiv.org/abs/2612.01662))
- **Contribution:** `contributions/2026-12-03_sentinel2-sr-gsd-lean` (#2494)
- **Verification:** Python `0/0/0` (`0cb829b09e549677`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal constant-reflectance downsampling conservation (`(k * k * c) / (k * k) = c` for `0 < k`) and strict quadratic pixel-density growth (`k1 < k2 => k1^2 < k2^2`) (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sentinel-2 Super-Resolution Quadratic Pixel-Density and Reflectance Conservation) (`0/0/0`):** exact arithmetic audit (`0cb829b09e549677`).

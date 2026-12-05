# Sweep #6850 — Optimizing the performances of quantum sensing foils based on boron vacancy centers in hexagonal boron nitride: Constructive Lean 4 Universal hBN-Foil Thickness Trimming proving thinning a sensing foil from `tRaw` to optimal depth `1 <= tOpt` (`tOpt < tRaw`) removes `tRaw - tOpt` excess stand-off layers with `1 ≤ tRaw - tOpt`, `tRaw - tOpt < tRaw`, and `(tRaw - tOpt) + tOpt = tRaw`. (`arXiv:2611.41751`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** J. Lacaze, T. Clua-Provost, T. Poirier et al. ([arXiv:2611.41751](https://arxiv.org/abs/2611.41751))
- **Contribution:** `contributions/2026-12-04_hbn-vb-foil-lean` (#6589)
- **Verification:** Python `0/0/0` (`a87b6ea628264c66`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal hBN-Foil Thickness Trimming proving thinning a sensing foil from `tRaw` to optimal depth `1 <= tOpt` (`tOpt < tRaw`) removes `tRaw - tOpt` excess stand-off layers with `1 ≤ tRaw - tOpt`, `tRaw - tOpt < tRaw`, and `(tRaw - tOpt) + tOpt = tRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hexagonal-BN Boron-Vacancy Sensing-Foil Optimal-Thickness Stand-Off Bound) (`0/0/0`):** exact arithmetic audit (`a87b6ea628264c66`).

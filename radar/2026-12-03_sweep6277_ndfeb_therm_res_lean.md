# Sweep #6277 — Micromechanical Modeling of Thermally Induced Residual Stresses in Sintered Nd-Fe-B Magnets: Constructive Lean 4 Universal Cooling-Delta Residual Stress proving cooling a sintered magnet from `tAmb < tSint` with positive anisotropic thermoelastic stiffness `1 <= kTh` generates strictly positive grain-boundary residual stress `1 <= kTh * (tSint - tAmb)` and exact thermal excursion `tAmb + (tSint - tAmb) = tSint`. (`arXiv:2612.05273`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Oleksandr Hrushko, Inna Kyrytsya, Serhii Sukhorukov, Wilfried Hortschitz, Thomas Schrefl ([arXiv:2612.05273](https://arxiv.org/abs/2612.05273))
- **Contribution:** `contributions/2026-12-04_ndfeb-therm-res-lean` (#6064)
- **Verification:** Python `0/0/0` (`affd8c2f12c5c143`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Cooling-Delta Residual Stress proving cooling a sintered magnet from `tAmb < tSint` with positive anisotropic thermoelastic stiffness `1 <= kTh` generates strictly positive grain-boundary residual stress `1 <= kTh * (tSint - tAmb)` and exact thermal excursion `tAmb + (tSint - tAmb) = tSint`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sintered Nd-Fe-B Magnet Thermal-Mismatch Residual Stress Positivity) (`0/0/0`):** exact arithmetic audit (`affd8c2f12c5c143`).

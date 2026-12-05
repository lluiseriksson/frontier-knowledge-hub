# Sweep #6168 — Closures for drag, lift, and torque for dynamic arrays of spherocylinders using an Immersed Boundary Method: Constructive Lean 4 Universal Spherocylinder Total-Length Decomposition proving a cylinder shaft `lCyl` capped by two hemispheres of radius `1 <= rCap` has total tip-to-tip length `lCyl + 2 * rCap > lCyl` with exact hemispherical cap contribution `(lCyl + 2 * rCap) - lCyl = 2 * rCap`. (`arXiv:2612.05258`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** R. Panjabi, A.H. Huijgen, M.W. Baltussen ([arXiv:2612.05258](https://arxiv.org/abs/2612.05258))
- **Contribution:** `contributions/2026-12-04_spherocyl-ibm-cl-lean` (#5955)
- **Verification:** Python `0/0/0` (`20d795c2a2188f6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spherocylinder Total-Length Decomposition proving a cylinder shaft `lCyl` capped by two hemispheres of radius `1 <= rCap` has total tip-to-tip length `lCyl + 2 * rCap > lCyl` with exact hemispherical cap contribution `(lCyl + 2 * rCap) - lCyl = 2 * rCap`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Spherocylinder Aspect-Length Geometry Identity for IBM Closures) (`0/0/0`):** exact arithmetic audit (`20d795c2a2188f6a`).

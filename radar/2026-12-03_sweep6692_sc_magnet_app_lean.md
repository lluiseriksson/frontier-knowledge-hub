# Sweep #6692 — Special Applications of Superconducting Magnets: Constructive Lean 4 Universal Quench-Safety Current Margin proving operating a superconducting coil at `1 <= iOp` below critical current `iCrit` (`iOp < iCrit`) guarantees positive margin `1 ≤ iCrit - iOp`, `iCrit - iOp < iCrit`, and `(iCrit - iOp) + iOp = iCrit`. (`arXiv:2611.41369`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Enrico Felcini ([arXiv:2611.41369](https://arxiv.org/abs/2611.41369))
- **Contribution:** `contributions/2026-12-04_sc-magnet-app-lean` (#6431)
- **Verification:** Python `0/0/0` (`f94b5a9683c234ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quench-Safety Current Margin proving operating a superconducting coil at `1 <= iOp` below critical current `iCrit` (`iOp < iCrit`) guarantees positive margin `1 ≤ iCrit - iOp`, `iCrit - iOp < iCrit`, and `(iCrit - iOp) + iOp = iCrit`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Superconducting-Magnet Critical-Current Load-Line Safety Margin) (`0/0/0`):** exact arithmetic audit (`f94b5a9683c234ef`).

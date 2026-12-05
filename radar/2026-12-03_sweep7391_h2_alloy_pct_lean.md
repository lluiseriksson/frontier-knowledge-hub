# Sweep #7391 — Efficient First-Principles Thermodynamic Modeling of Pressure-Composition-Temperature Diagrams in Multicomponent Alloys for Hydrogen Storage: Constructive Lean 4 Universal Interstitial H-Site Conservation proving total alloy interstitial capacity `sMax` split into absorbed hydrogen sites `sOcc` and remaining unoccupied capacity `1 <= sEmp` (`sOcc + sEmp = sMax`) satisfies `sOcc < sMax` and `sMax - sOcc = sEmp`. (`arXiv:2611.35318`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Anderson Silva Chaves, Walter José Botta, Guilherme Zepon ([arXiv:2611.35318](https://arxiv.org/abs/2611.35318))
- **Contribution:** `contributions/2026-12-04_h2-alloy-pct-lean` (#7129)
- **Verification:** Python `0/0/0` (`74b46f1a067daf7f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Interstitial H-Site Conservation proving total alloy interstitial capacity `sMax` split into absorbed hydrogen sites `sOcc` and remaining unoccupied capacity `1 <= sEmp` (`sOcc + sEmp = sMax`) satisfies `sOcc < sMax` and `sMax - sOcc = sEmp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multicomponent Hydrogen-Storage Alloy Interstitial-Site Occupation Conservation) (`0/0/0`):** exact arithmetic audit (`74b46f1a067daf7f`).

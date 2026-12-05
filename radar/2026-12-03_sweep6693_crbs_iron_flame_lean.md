# Sweep #6693 — Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame: Constructive Lean 4 Universal Flame Temperature-Rise Conservation proving when combustion temperature `tFlame` exceeds ambient temperature `1 <= tAmb` (`tAmb < tFlame`), the temperature rise `tFlame - tAmb` satisfies `1 ≤ tFlame - tAmb`, `tFlame - tAmb < tFlame`, and `(tFlame - tAmb) + tAmb = tFlame`. (`arXiv:2611.41354`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Giliam G. W. van der Wielen, Yingjie Zhao, Conrad J. M. Hessels et al. ([arXiv:2611.41354](https://arxiv.org/abs/2611.41354))
- **Contribution:** `contributions/2026-12-04_crbs-iron-flame-lean` (#6432)
- **Verification:** Python `0/0/0` (`df3df801e8dacc8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Flame Temperature-Rise Conservation proving when combustion temperature `tFlame` exceeds ambient temperature `1 <= tAmb` (`tAmb < tFlame`), the temperature rise `tFlame - tAmb` satisfies `1 ≤ tFlame - tAmb`, `tFlame - tAmb < tFlame`, and `(tFlame - tAmb) + tAmb = tFlame`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Iron-Powder Flame CRBS Thermometry Temperature-Elevation Identity) (`0/0/0`):** exact arithmetic audit (`df3df801e8dacc8b`).

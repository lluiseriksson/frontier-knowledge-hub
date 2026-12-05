# Sweep #6287 — Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires: Constructive Lean 4 Universal Surface-Photovoltage Contrast proving dark and illuminated Kelvin-probe surface potentials `(vDark, vIllum)` satisfy `min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum`, vanishing iff `vDark = vIllum`. (`arXiv:2612.05423`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Carlo Höhmann, Moritz Wehrmeister, Daniel Lengle, Christian Strelow, Alf Mews, Tobias Kipp ([arXiv:2612.05423](https://arxiv.org/abs/2612.05423))
- **Contribution:** `contributions/2026-12-04_cds-nw-photoc-lean` (#6074)
- **Verification:** Python `0/0/0` (`0ac6b3eb91f7182e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Surface-Photovoltage Contrast proving dark and illuminated Kelvin-probe surface potentials `(vDark, vIllum)` satisfy `min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum`, vanishing iff `vDark = vIllum`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CdS Nanowire Surface-Photovoltage Dark-vs-Illuminated Shift Identity) (`0/0/0`):** exact arithmetic audit (`0ac6b3eb91f7182e`).

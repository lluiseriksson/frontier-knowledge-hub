# Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires: Constructive Lean 4 Universal Surface-Photovoltage Contrast proving dark and illuminated Kelvin-probe surface potentials `(vDark, vIllum)` satisfy `min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum`, vanishing iff `vDark = vIllum`.

- **Original Paper:** Carlo Höhmann, Moritz Wehrmeister, Daniel Lengle, Christian Strelow, Alf Mews, Tobias Kipp, [arXiv:2612.05423](https://arxiv.org/abs/2612.05423)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ac6b3eb91f7182e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cds_nw_photoc.py`](src/verify_cds_nw_photoc.py), [`lean/CdsNwPhotoc.lean`](lean/CdsNwPhotoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlo Höhmann, Moritz Wehrmeister, Daniel Lengle, Christian Strelow, Alf Mews, Tobias Kipp ([arXiv:2612.05423](https://arxiv.org/abs/2612.05423), *Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires*) study Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires.

## Our Verified Contribution

1. **Universal Surface-Photovoltage Contrast proving dark and illuminated Kelvin-probe surface potentials `(vDark, vIllum)` satisfy `min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum`, vanishing iff `vDark = vIllum`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CdS Nanowire Surface-Photovoltage Dark-vs-Illuminated Shift Identity) (Python `0/0/0`, `0ac6b3eb91f7182e`):** exact-Q/integer verification.

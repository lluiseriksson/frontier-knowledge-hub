# Sweep #6822 — Tissue-Aware Digital Twins for Fluence and Skin Tone Modeling in Photoacoustic Imaging: Constructive Lean 4 Universal Optical-Fluence Attenuation Balance proving incident laser fluence `fInc = fMel + fDeep` split between epidermal melanin absorption `fMel` and transmitted deep-tissue fluence `1 <= fDeep` satisfies `fMel < fInc` and `fInc - fMel = fDeep`. (`arXiv:2611.37650`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Moritz Schillinger, Maja Schlereth, Felix Wachter et al. ([arXiv:2611.37650](https://arxiv.org/abs/2611.37650))
- **Contribution:** `contributions/2026-12-04_pa-skin-twin-lean` (#6561)
- **Verification:** Python `0/0/0` (`19b2b9a2790ce840`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Optical-Fluence Attenuation Balance proving incident laser fluence `fInc = fMel + fDeep` split between epidermal melanin absorption `fMel` and transmitted deep-tissue fluence `1 <= fDeep` satisfies `fMel < fInc` and `fInc - fMel = fDeep`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Photoacoustic Skin-Tone Digital-Twin Epidermal-vs-Deep Fluence Conservation) (`0/0/0`):** exact arithmetic audit (`19b2b9a2790ce840`).

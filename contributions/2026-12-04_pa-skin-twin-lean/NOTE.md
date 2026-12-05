# Tissue-Aware Digital Twins for Fluence and Skin Tone Modeling in Photoacoustic Imaging: Constructive Lean 4 Universal Optical-Fluence Attenuation Balance proving incident laser fluence `fInc = fMel + fDeep` split between epidermal melanin absorption `fMel` and transmitted deep-tissue fluence `1 <= fDeep` satisfies `fMel < fInc` and `fInc - fMel = fDeep`.

- **Original Paper:** Moritz Schillinger, Maja Schlereth, Felix Wachter et al., [arXiv:2611.37650](https://arxiv.org/abs/2611.37650)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19b2b9a2790ce840`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pa_skin_twin.py`](src/verify_pa_skin_twin.py), [`lean/PaSkinTwin.lean`](lean/PaSkinTwin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moritz Schillinger, Maja Schlereth, Felix Wachter et al. ([arXiv:2611.37650](https://arxiv.org/abs/2611.37650), *Tissue-Aware Digital Twins for Fluence and Skin Tone Modeling in Photoacoustic Imaging*) study Tissue-Aware Digital Twins for Fluence and Skin Tone Modeling in Photoacoustic Imaging.

## Our Verified Contribution

1. **Universal Optical-Fluence Attenuation Balance proving incident laser fluence `fInc = fMel + fDeep` split between epidermal melanin absorption `fMel` and transmitted deep-tissue fluence `1 <= fDeep` satisfies `fMel < fInc` and `fInc - fMel = fDeep`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photoacoustic Skin-Tone Digital-Twin Epidermal-vs-Deep Fluence Conservation) (Python `0/0/0`, `19b2b9a2790ce840`):** exact-Q/integer verification.

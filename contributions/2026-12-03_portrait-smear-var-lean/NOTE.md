# Closer from Afar: Tackling Texture Smearing in Realistic Portrait Restoration: Constructive Lean 4 Universal 2-pixel texture-smearing theorem proving averaging distinct intensities (`a != b`) preserves luminance sum while strictly annihilating local contrast energy `0 < (a - b)^2`

- **Original Paper:** Jue Gong, Zihan Zhou, Kaidi Chen, Jingkai Wang, Zheng Chen, Yulun Zhang, [arXiv:2612.04102](https://arxiv.org/abs/2612.04102)
- **Date (UTC):** 2026-12-04T02:34:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c8cbc1db98db9f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_portrait_smear_var.py`](src/verify_portrait_smear_var.py), [`lean/PortraitSmearVar.lean`](lean/PortraitSmearVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jue Gong, Zihan Zhou, Kaidi Chen, Jingkai Wang, Zheng Chen, Yulun Zhang ([arXiv:2612.04102](https://arxiv.org/abs/2612.04102), *Closer from Afar: Tackling Texture Smearing in Realistic Portrait Restoration*) study Closer from Afar: Tackling Texture Smearing in Realistic Portrait Restoration.

## Our Verified Contribution

1. **Universal 2-pixel texture-smearing theorem proving averaging distinct intensities (`a != b`) preserves luminance sum while strictly annihilating local contrast energy `0 < (a - b)^2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Portrait Restoration Texture-Smearing Contrast Variance Annihilation) (Python `0/0/0`, `4c8cbc1db98db9f0`):** exact-Q/integer verification.

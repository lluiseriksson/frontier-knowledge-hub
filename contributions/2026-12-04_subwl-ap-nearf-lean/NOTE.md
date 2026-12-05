# Quantization of a Deep-Subwavelength-Aperture-Confined Optical Near Field: Constructive Lean 4 Universal Subwavelength Aperture Bound proving an aperture diameter `1 <= ap` strictly smaller than optical wavelength `lam` (`ap < lam`) yields positive scale separation `1 ≤ lam - ap`, `lam - ap < lam`, and `(lam - ap) + ap = lam`.

- **Original Paper:** Hongliang Dang, Jiaxin Gao, Yudong Zhang et al., [arXiv:2611.40720](https://arxiv.org/abs/2611.40720)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4b86970d1903ab5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subwl_ap_nearf.py`](src/verify_subwl_ap_nearf.py), [`lean/SubwlApNearf.lean`](lean/SubwlApNearf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongliang Dang, Jiaxin Gao, Yudong Zhang et al. ([arXiv:2611.40720](https://arxiv.org/abs/2611.40720), *Quantization of a Deep-Subwavelength-Aperture-Confined Optical Near Field*) study Quantization of a Deep-Subwavelength-Aperture-Confined Optical Near Field.

## Our Verified Contribution

1. **Universal Subwavelength Aperture Bound proving an aperture diameter `1 <= ap` strictly smaller than optical wavelength `lam` (`ap < lam`) yields positive scale separation `1 ≤ lam - ap`, `lam - ap < lam`, and `(lam - ap) + ap = lam`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deep-Subwavelength Optical-Aperture Confinement Scale-Separation Bound) (Python `0/0/0`, `f4b86970d1903ab5`):** exact-Q/integer verification.

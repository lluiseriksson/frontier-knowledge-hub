# Lyman-alpha and Lyman continuum emission of extremely metal-poor star-forming galaxies: Constructive Lean 4 Universal Ionizing-Photon Escape Conservation proving total intrinsic Lyman-continuum production `tot = esc + absIsm` with neutral-HI ISM absorption `1 <= absIsm` strictly bounds escaping LyC photons `esc < tot` with `tot - esc = absIsm`.

- **Original Paper:** Y. I. Izotov, D. Schaerer, G. Worseck et al., [arXiv:2611.38567](https://arxiv.org/abs/2611.38567)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3a874a10f500899`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_emp_lya_lyc.py`](src/verify_emp_lya_lyc.py), [`lean/EmpLyaLyc.lean`](lean/EmpLyaLyc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Y. I. Izotov, D. Schaerer, G. Worseck et al. ([arXiv:2611.38567](https://arxiv.org/abs/2611.38567), *Lyman-alpha and Lyman continuum emission of extremely metal-poor star-forming galaxies*) study Lyman-alpha and Lyman continuum emission of extremely metal-poor star-forming galaxies.

## Our Verified Contribution

1. **Universal Ionizing-Photon Escape Conservation proving total intrinsic Lyman-continuum production `tot = esc + absIsm` with neutral-HI ISM absorption `1 <= absIsm` strictly bounds escaping LyC photons `esc < tot` with `tot - esc = absIsm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Extremely Metal-Poor Galaxy Lyman-Continuum Escape vs ISM-Absorption Conservation) (Python `0/0/0`, `b3a874a10f500899`):** exact-Q/integer verification.

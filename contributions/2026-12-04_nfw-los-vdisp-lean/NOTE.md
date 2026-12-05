# Closed forms for the line-of-sight and aperture velocity dispersions of the isotropic NFW halo: Constructive Lean 4 Universal Isotropic Equipartition Scaling proving for positive 1D velocity variance `1 <= s1`, the isotropic 3D variance `3 * s1` strictly exceeds `s1 < 3 * s1` with exact divisibility `(3 * s1) % 3 = 0`.

- **Original Paper:** Artem Andrianov, Maarten Baes, [arXiv:2611.40990](https://arxiv.org/abs/2611.40990)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eff5e68c263cf81a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nfw_los_vdisp.py`](src/verify_nfw_los_vdisp.py), [`lean/NfwLosVdisp.lean`](lean/NfwLosVdisp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Artem Andrianov, Maarten Baes ([arXiv:2611.40990](https://arxiv.org/abs/2611.40990), *Closed forms for the line-of-sight and aperture velocity dispersions of the isotropic NFW halo*) study Closed forms for the line-of-sight and aperture velocity dispersions of the isotropic NFW halo.

## Our Verified Contribution

1. **Universal Isotropic Equipartition Scaling proving for positive 1D velocity variance `1 <= s1`, the isotropic 3D variance `3 * s1` strictly exceeds `s1 < 3 * s1` with exact divisibility `(3 * s1) % 3 = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Isotropic NFW-Halo 3D-to-Line-of-Sight Velocity-Dispersion Equipartition) (Python `0/0/0`, `eff5e68c263cf81a`):** exact-Q/integer verification.

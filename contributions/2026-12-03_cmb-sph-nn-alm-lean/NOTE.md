# Benchmarking spherical neural networks for CMB non-Gaussianity: Constructive Lean 4 Universal multipole shell-addition recurrence proving adding degree `L + 1` (`2 * (L + 1) + 1` azimuthal `m`-modes) advances total spherical harmonic capacity from `(L + 1)^2` to `(L + 2)^2`

- **Original Paper:** Suro Kim, Jinn-Ouk Gong, Sungwook E. Hong, Chunglee Kim, [arXiv:2612.01157](https://arxiv.org/abs/2612.01157)
- **Date (UTC):** 2026-12-04T07:17:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5caae5efada5f11c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cmb_sph_nn_alm.py`](src/verify_cmb_sph_nn_alm.py), [`lean/CmbSphNnAlm.lean`](lean/CmbSphNnAlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Suro Kim, Jinn-Ouk Gong, Sungwook E. Hong, Chunglee Kim ([arXiv:2612.01157](https://arxiv.org/abs/2612.01157), *Benchmarking spherical neural networks for CMB non-Gaussianity*) study Benchmarking spherical neural networks for CMB non-Gaussianity.

## Our Verified Contribution

1. **Universal multipole shell-addition recurrence proving adding degree `L + 1` (`2 * (L + 1) + 1` azimuthal `m`-modes) advances total spherical harmonic capacity from `(L + 1)^2` to `(L + 2)^2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CMB Spherical-Harmonic Multipole Mode-Count Identity) (Python `0/0/0`, `5caae5efada5f11c`):** exact-Q/integer verification.

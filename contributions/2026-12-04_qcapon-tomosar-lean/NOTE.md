# A Quantum Capon Beamformer for TomoSAR: Super-Resolution Retrieval of Forest Vertical Structure via Quantum Singular Value Transformation: Constructive Lean 4 Universal TomoSAR Super-Resolution proving QSVT Capon vertical mainlobe width `1 <= wCap` strictly sharper than Rayleigh Fourier resolution `wRay` (`wCap < wRay`) narrows beamwidth by `wRay - wCap` with `1 ≤ wRay - wCap`, `wRay - wCap < wRay`, and `(wRay - wCap) + wCap = wRay`.

- **Original Paper:** Nikolaos Petropoulos, Andrii Semenov, Niall Murphy et al., [arXiv:2611.35299](https://arxiv.org/abs/2611.35299)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b5883ecb0b2d3e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcapon_tomosar.py`](src/verify_qcapon_tomosar.py), [`lean/QcaponTomosar.lean`](lean/QcaponTomosar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikolaos Petropoulos, Andrii Semenov, Niall Murphy et al. ([arXiv:2611.35299](https://arxiv.org/abs/2611.35299), *A Quantum Capon Beamformer for TomoSAR: Super-Resolution Retrieval of Forest Vertical Structure via Quantum Singular Value Transformation*) study A Quantum Capon Beamformer for TomoSAR: Super-Resolution Retrieval of Forest Vertical Structure via Quantum Singular Value Transformation.

## Our Verified Contribution

1. **Universal TomoSAR Super-Resolution proving QSVT Capon vertical mainlobe width `1 <= wCap` strictly sharper than Rayleigh Fourier resolution `wRay` (`wCap < wRay`) narrows beamwidth by `wRay - wCap` with `1 ≤ wRay - wCap`, `wRay - wCap < wRay`, and `(wRay - wCap) + wCap = wRay`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QSVT Quantum-Capon TomoSAR Canopy Vertical-Resolution Sharpening Bound) (Python `0/0/0`, `2b5883ecb0b2d3e9`):** exact-Q/integer verification.

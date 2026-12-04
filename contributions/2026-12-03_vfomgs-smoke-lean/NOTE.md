# VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction: Constructive Lean 4 Universal self-shadowing optical-depth bound proving accounting for positive light-side attenuation (`1 <= tauLight`) alongside camera-side transmittance (`tauCam`) strictly increases total optical depth (`tauCam < tauCam + tauLight`)

- **Original Paper:** Youchen Xie, Yuefan Shen, Kui Wu, Chen Li, Chenhui Li, Changbo Wang, [arXiv:2612.03104](https://arxiv.org/abs/2612.03104)
- **Date (UTC):** 2026-12-04T04:51:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23cd21bf9bacb1ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vfomgs_smoke.py`](src/verify_vfomgs_smoke.py), [`lean/VfomgsSmoke.lean`](lean/VfomgsSmoke.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Youchen Xie, Yuefan Shen, Kui Wu, Chen Li, Chenhui Li, Changbo Wang ([arXiv:2612.03104](https://arxiv.org/abs/2612.03104), *VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction*) study VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction.

## Our Verified Contribution

1. **Universal self-shadowing optical-depth bound proving accounting for positive light-side attenuation (`1 <= tauLight`) alongside camera-side transmittance (`tauCam`) strictly increases total optical depth (`tauCam < tauCam + tauLight`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VFOM-GS Two-Way Camera-and-Light Smoke Optical-Depth Additivity) (Python `0/0/0`, `23cd21bf9bacb1ad`):** exact-Q/integer verification.

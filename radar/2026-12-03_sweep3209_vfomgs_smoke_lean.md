# Sweep #3209 — VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction: Constructive Lean 4 Universal self-shadowing optical-depth bound proving accounting for positive light-side attenuation (`1 <= tauLight`) alongside camera-side transmittance (`tauCam`) strictly increases total optical depth (`tauCam < tauCam + tauLight`) (`arXiv:2612.03104`)

- **Date (UTC):** 2026-12-04T04:51:23Z
- **Original author(s):** Youchen Xie, Yuefan Shen, Kui Wu, Chen Li, Chenhui Li, Changbo Wang ([arXiv:2612.03104](https://arxiv.org/abs/2612.03104))
- **Contribution:** `contributions/2026-12-03_vfomgs-smoke-lean` (#3118)
- **Verification:** Python `0/0/0` (`23cd21bf9bacb1ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal self-shadowing optical-depth bound proving accounting for positive light-side attenuation (`1 <= tauLight`) alongside camera-side transmittance (`tauCam`) strictly increases total optical depth (`tauCam < tauCam + tauLight`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VFOM-GS Two-Way Camera-and-Light Smoke Optical-Depth Additivity) (`0/0/0`):** exact arithmetic audit (`23cd21bf9bacb1ad`).

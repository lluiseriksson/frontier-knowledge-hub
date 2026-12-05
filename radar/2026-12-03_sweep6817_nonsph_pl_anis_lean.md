# Sweep #6817 — Origins of Optical Anisotropy in Nonspherical Plasmonic Particles: The Role of Surface Electron Scattering: Constructive Lean 4 Universal Drude-Surface Damping Addition proving adding anisotropic surface-scattering damping `1 <= gSurf` to bulk Drude damping `gBulk` (`gBulk + gSurf = gTot`) strictly broadens plasmon linewidth `gBulk < gTot` with `gTot - gBulk = gSurf`. (`arXiv:2611.37718`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Nikolai G. Khlebtsov, Sergey V. Zarkov ([arXiv:2611.37718](https://arxiv.org/abs/2611.37718))
- **Contribution:** `contributions/2026-12-04_nonsph-pl-anis-lean` (#6556)
- **Verification:** Python `0/0/0` (`a8e37d7019d6db90`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Drude-Surface Damping Addition proving adding anisotropic surface-scattering damping `1 <= gSurf` to bulk Drude damping `gBulk` (`gBulk + gSurf = gTot`) strictly broadens plasmon linewidth `gBulk < gTot` with `gTot - gBulk = gSurf`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Nonspherical Plasmonic Nanoparticle Bulk-Plus-Surface Electron-Damping Sum) (`0/0/0`):** exact arithmetic audit (`a8e37d7019d6db90`).

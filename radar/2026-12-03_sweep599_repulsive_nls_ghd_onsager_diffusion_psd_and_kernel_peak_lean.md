# Sweep #599 — Integrable Repulsive 1D NLS Hydrodynamic Diffusive Correlations: Constructive Lean 4 Scattering Kernel Peak, GHD Onsager Diffusion PSD/Charge Conservation & Euler-Diffusive Separation (`arXiv:2612.02278`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Maciej Lebek, Milosz Panfil & Alvise Bastianello ([arXiv:2612.02278](https://arxiv.org/abs/2612.02278))
- **Contribution:** `contributions/2026-12-03_repulsive-nls-ghd-onsager-diffusion-psd-and-kernel-peak-lean` (#583)
- **Verification:** Python `0/0/0` (`f07d5261a160f523`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Repulsive NLS Kernel Peak & GHD Onsager Diffusion PSD/Conservation (Lean 4 `4/4`, `0 Classical.choice`):** proves `c*phi(Delta) <= 2` (iff `Delta=0`), unconditional Onsager entropy production `Q(u) >= 0`, charge conservation `D*1 = 0`, ballistic limit `D = 0`, and Euler-diffusive scale separation.
  - **Exact `5x5` GHD Onsager Matrix Audit (`0/0/0`):** verifies exact matrix symmetry, zero row/column sums, quadratic-form identity, and ballistic limit across couplings `c in {1/2, 1, 3}`.

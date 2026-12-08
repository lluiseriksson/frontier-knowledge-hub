# Cycle #2174 — Fluid Antenna Maritime Spatial Bounds & Steering Unit Norm (`arXiv:2612.11347`)

- **Paper:** Yanfei Su, Yifei Sun, Bojie Lv, Tong Zhang, Wanli Ni, Shuai Wang, *Fluid Antenna-Enhanced Maritime D2D Network for Ocean IoT*, [`arXiv:2612.11347`](https://arxiv.org/abs/2612.11347) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_fluid_antenna_ocean_steer_norm.py`](./verify_fluid_antenna_ocean_steer_norm.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FluidAntennaOceanSteerNorm.lean`](./lean/FluidAntennaOceanSteerNorm.lean)

## Verified Core Results
1. **3D Elevation-Azimuth Steering Unit Norm (`eq:r`):** Exact Pythagorean rational checks confirming $\|\mathbf{e}\|_2^2 = \cos^2\xi(\cos^2\psi + \sin^2\psi) + \sin^2\xi = 1$ across arbitrary discrete marine AoD/AoA tuples.
2. **Fluid Antenna Aperture Box Domain & Pairwise Displacement Bounds (`u_k, v_k`):** Exact coordinate box invariant checks $|x_i - x_j| \le W_x$ inside planar TX/RX reconfigurable regions.

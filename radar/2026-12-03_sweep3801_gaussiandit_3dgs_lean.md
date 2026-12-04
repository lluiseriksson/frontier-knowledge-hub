# Sweep #3801 — GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion: Constructive Lean 4 Universal 3DGS latent-attribute accounting proving `G` Gaussian splats each carrying 3 position, 3 scale, 4 quaternion, 1 opacity, and 3 SH-0 color channels sum to exact `14 * G` scalars (`3*G + 3*G + 4*G + G + 3*G = 14*G`) (`arXiv:2612.02454`)

- **Date (UTC):** 2026-12-04T09:44:07Z
- **Original author(s):** Runyi Yang, Mengjiao Ma, Letian Shi, Deheng Zhang, Kanzhi Wu, Lei Sun ([arXiv:2612.02454](https://arxiv.org/abs/2612.02454))
- **Contribution:** `contributions/2026-12-04_gaussiandit-3dgs-lean` (#3701)
- **Verification:** Python `0/0/0` (`ce130de3f9bc37d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3DGS latent-attribute accounting proving `G` Gaussian splats each carrying 3 position, 3 scale, 4 quaternion, 1 opacity, and 3 SH-0 color channels sum to exact `14 * G` scalars (`3*G + 3*G + 4*G + G + 3*G = 14*G`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GaussianDiT 3D-Gaussian Primitive 14-Scalar Parameter-Count Identity) (`0/0/0`):** exact arithmetic audit (`ce130de3f9bc37d2`).

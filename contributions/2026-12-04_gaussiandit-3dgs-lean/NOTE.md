# GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion: Constructive Lean 4 Universal 3DGS latent-attribute accounting proving `G` Gaussian splats each carrying 3 position, 3 scale, 4 quaternion, 1 opacity, and 3 SH-0 color channels sum to exact `14 * G` scalars (`3*G + 3*G + 4*G + G + 3*G = 14*G`)

- **Original Paper:** Runyi Yang, Mengjiao Ma, Letian Shi, Deheng Zhang, Kanzhi Wu, Lei Sun, [arXiv:2612.02454](https://arxiv.org/abs/2612.02454)
- **Date (UTC):** 2026-12-04T09:44:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce130de3f9bc37d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaussiandit_3dgs.py`](src/verify_gaussiandit_3dgs.py), [`lean/Gaussiandit3dgs.lean`](lean/Gaussiandit3dgs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Runyi Yang, Mengjiao Ma, Letian Shi, Deheng Zhang, Kanzhi Wu, Lei Sun ([arXiv:2612.02454](https://arxiv.org/abs/2612.02454), *GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion*) study GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion.

## Our Verified Contribution

1. **Universal 3DGS latent-attribute accounting proving `G` Gaussian splats each carrying 3 position, 3 scale, 4 quaternion, 1 opacity, and 3 SH-0 color channels sum to exact `14 * G` scalars (`3*G + 3*G + 4*G + G + 3*G = 14*G`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GaussianDiT 3D-Gaussian Primitive 14-Scalar Parameter-Count Identity) (Python `0/0/0`, `ce130de3f9bc37d2`):** exact-Q/integer verification.

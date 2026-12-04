/-!
# GaussianDiT 3D-Gaussian Primitive 14-Scalar Parameter-Count Identity (arXiv:2612.02454)
Original paper: Runyi Yang, Mengjiao Ma, Letian Shi, Deheng Zhang, Kanzhi Wu, Lei Sun,
*GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3DGS latent-attribute accounting proving `G` Gaussian splats each carrying 3 position, 3 scale, 4 quaternion, 1 opacity, and 3 SH-0 color channels sum to exact `14 * G` scalars (`3*G + 3*G + 4*G + G + 3*G = 14*G`):
2. Zero-axiom `[]` `G = 1024` (`14336` scalars) GaussianDiT kernel.
-/

theorem gaussiandit_prim_dof (G : Nat) :
    3 * G + 3 * G + 4 * G + G + 3 * G = 14 * G := by
  omega

theorem gaussiandit_kernel : 14 * 1024 = 14336 := by
  rfl

#print axioms gaussiandit_prim_dof
#print axioms gaussiandit_kernel

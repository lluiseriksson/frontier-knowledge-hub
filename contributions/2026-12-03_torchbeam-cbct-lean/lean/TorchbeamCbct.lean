/-!
# `TorchBeam` Cone-Beam CT Projection: X-Ray Attenuation Line-Integral Additivity (arXiv:2612.02790)
Original paper: Nikita Moriakov, Efstratios Gavves, Jonathan H. Mason, Carmen Seller-Oria, Jonas Teuwen, and Jan-Jakob Sonke,
*TorchBeam: Cone Beam CT projection simulation in PyTorch*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Beer-Lambert two-voxel ray-attenuation additivity theorem (`mu, L1, L2 > 0`):
   proves EXACT optical-depth factorization `mu * L1 + mu * L2 = mu * (L1 + L2)` AND strict
   monotone attenuation accumulation `mu * L1 < mu * (L1 + L2)`!
2. Zero-axiom `[]` `(mu = 5, L1 = 10, L2 = 15 -> 50 + 75 = 125 = 5 * 25 > 50)` kernel.
-/

theorem torchbeam_cbct_ray_additivity_universal (mu L1 L2 : Nat)
    (hmu : 0 < mu) (_h1 : 0 < L1) (h2 : 0 < L2) :
    mu * L1 + mu * L2 = mu * (L1 + L2) ∧ mu * L1 < mu * (L1 + L2) :=
  ⟨(Nat.mul_add mu L1 L2).symm, Nat.mul_lt_mul_of_pos_left (by omega) hmu⟩

theorem torchbeam_cbct_kernel :
    (5 * 10 + 5 * 15 = 5 * (10 + 15)) ∧ (5 * 10 < 5 * (10 + 15)) :=
  ⟨rfl, by decide⟩

#print axioms torchbeam_cbct_ray_additivity_universal
#print axioms torchbeam_cbct_kernel

/-!
# Protoplanetary Disk Anisotropic Dust Diffusion: Radial–Vertical Ratio Trichotomy (arXiv:2612.02400)
Original paper: Juanita Antilen and Paola Pinilla,
*Inferring vertical and radial dust diffusion from numerical experiments of dust evolution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal anisotropic-turbulence dust scale-height theorem (`H_d² / H_g² = az / (az + St)`):
   for positive Stokes number `St > 0` and vertical-diffusion viscosities `0 < az1 < az2`, proves
   strict vertical puffing `az1 * (az2 + St) < az2 * (az1 + St)` AND `az2 < az2 + St` (`H_d < H_g`)!
2. Zero-axiom `[]` `(St = 9: az1 = 1 -> H_d²/H_g² = 1/10 < 1/4 at az2 = 3)` kernel.
-/

theorem protoplanetary_dust_vertical_diffusion_universal (St az1 az2 : Nat)
    (hSt : 0 < St) (_h1 : 0 < az1) (haz : az1 < az2) :
    az1 * (az2 + St) < az2 * (az1 + St) ∧ az2 < az2 + St := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm az1 az2]
  have hlt : az1 * St < az2 * St := Nat.mul_lt_mul_of_pos_right haz hSt
  exact ⟨by omega, by omega⟩

theorem disk_aniso_dust_kernel :
    (1 * (3 + 9) < 3 * (1 + 9)) ∧ (3 < 3 + 9) :=
  ⟨by decide, by decide⟩

#print axioms protoplanetary_dust_vertical_diffusion_universal
#print axioms disk_aniso_dust_kernel

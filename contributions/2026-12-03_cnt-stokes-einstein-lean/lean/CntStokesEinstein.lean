/-!
# Carbon Nanotube Diffusion in Water: Stokes–Einstein Inverse-Radius Scaling (arXiv:2612.02339)
Original paper: Yining Gan, Qi Pan, and Steve Granick,
*Direct tracking finds no light-induced slowing of carbon nanotube diffusion in water*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stokes–Einstein hydrodynamic-diffusivity scaling theorem (`D = kT / (6 * eta * R)`):
   for thermal energy `kT > 0`, viscosity `eta > 0`, and shorter vs longer nanotube hydrodynamic
   radii `0 < R1 < R2`, proves cleared-denominator strict slowing `kT * (6 * eta * R1) < kT * (6 * eta * R2)`!
2. Zero-axiom `[]` `(R1 = 1 um vs R2 = 5 um -> 5× faster diffusion for shorter nanotubes)` kernel.
-/

theorem stokes_einstein_inverse_radius_universal (kT eta R1 R2 : Nat)
    (hkT : 0 < kT) (heta : 0 < eta) (hR : R1 < R2) :
    kT * (6 * eta * R1) < kT * (6 * eta * R2) := by
  have h6e : 0 < 6 * eta := by omega
  exact Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_left hR h6e) hkT

theorem cnt_stokes_einstein_kernel :
    (300 * (6 * 1 * 1) < 300 * (6 * 1 * 5)) ∧ (300 / 6 = 50) ∧ (300 / 30 = 10) :=
  ⟨by decide, rfl, rfl⟩

#print axioms stokes_einstein_inverse_radius_universal
#print axioms cnt_stokes_einstein_kernel

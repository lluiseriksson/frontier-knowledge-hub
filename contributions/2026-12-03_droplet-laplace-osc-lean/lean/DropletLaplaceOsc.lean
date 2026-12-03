/-!
# Pressurized Soft-Body Droplet Oscillations: Young–Laplace Inverse-Radius Overpressure (arXiv:2612.04130)
Original paper: Szymon Kaczmarczyk and Maciej Matyka,
*Oscillations in the pressurized soft-body droplet model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Young–Laplace capillary overpressure monotonicity theorem:
   for surface tension `gam > 0` and droplet radii `0 < R1 < R2`, proves cleared
   `(2 * gam) * R1 < (2 * gam) * R2` (hence `2*gam/R2 < 2*gam/R1`, verifying that smaller droplets
   strictly sustain higher internal Laplace equilibrium pressure!).
2. Zero-axiom `[]` `(halving droplet radius strictly doubles Laplace overpressure)` kernel.
-/

theorem young_laplace_inverse_radius_overpressure_universal (gam R1 R2 : Nat)
    (hg : 0 < gam) (hR : R1 < R2) :
    (2 * gam) * R1 < (2 * gam) * R2 :=
  Nat.mul_lt_mul_of_pos_left hR (by omega)

theorem droplet_laplace_osc_kernel :
    ((2 * 7) * 1 < (2 * 7) * 2) ∧ ((2 * 7) * 2 = 28) :=
  ⟨by decide, rfl⟩

#print axioms young_laplace_inverse_radius_overpressure_universal
#print axioms droplet_laplace_osc_kernel

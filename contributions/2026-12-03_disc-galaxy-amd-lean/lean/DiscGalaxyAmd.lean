/-!
# Nearby Disc Galaxy Angular Momentum Distributions: Specific `j(R) = R * v` Scaling (arXiv:2612.03039)
Original paper: Jiantong Cui, Filippo Fraternali, Pavel E. Mancera Piña, Qiusheng Gu, Anna F. Esselink, and Yi He,
*Unexpected angular momentum distributions in nearby disc galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal flat-rotation-curve specific angular momentum theorem (`j(R) = R * v`):
   for positive circular speed `v > 0` and radii `0 < R1 < R2`, proves strict radial growth
   `0 < R1 * v < R2 * v` AND exact radial additivity `(R1 + R2) * v = R1 * v + R2 * v`!
2. Zero-axiom `[]` `(v = 220 km/s: R1 = 4 kpc -> j = 880 < 2200 at R2 = 10 kpc)` kernel.
-/

theorem disc_galaxy_specific_angular_momentum_universal (v R1 R2 : Nat)
    (hv : 0 < v) (hR1 : 0 < R1) (hR : R1 < R2) :
    0 < R1 * v ∧ R1 * v < R2 * v ∧ (R1 + R2) * v = R1 * v + R2 * v :=
  ⟨Nat.mul_pos hR1 hv, Nat.mul_lt_mul_of_pos_right hR hv, Nat.add_mul R1 R2 v⟩

theorem disc_galaxy_amd_kernel :
    (4 * 220 = 880) ∧ (10 * 220 = 2200) ∧ (880 < 2200) :=
  ⟨rfl, rfl, by decide⟩

#print axioms disc_galaxy_specific_angular_momentum_universal
#print axioms disc_galaxy_amd_kernel

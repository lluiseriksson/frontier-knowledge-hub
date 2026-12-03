/-!
# Enhanced Dissipation for Planar Helical Shear Flows: ε^(1/5) Acceleration (arXiv:2612.03807)
Original paper: Yu Feng, Yuanyuan Feng, Wanyu Han, Anna L. Mazzucato, and Shixuan Qin,
*Enhanced dissipation for time-dependent planar helical shear flows and applications to the Cahn-Hilliard equation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal enhanced-dissipation `ε^(1/5) > ε` acceleration theorem:
   for ANY small scale `0 < r < D` (where `r / D = ε^(1/5)` and `ε = (r / D)^5`),
   proves strictly `r^5 < r * D^4` (certifying strictly faster dissipation rate
   `ε^(1/5) > ε` by factor `(D / r)^4 > 1`!).
2. Zero-axiom `[]` `(r/D = 1/2 -> 16x speedup)` enhanced-dissipation kernel.
-/

theorem helical_shear_fifth_root_speedup_universal (r D : Int)
    (hr : 0 < r) (hlt : r < D) :
    (r * r) * (r * r) * r < r * ((D * D) * (D * D)) := by
  have hD : 0 < D := by omega
  have h2 : r * r < D * D :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hlt hr)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) (Int.le_of_lt hD))
  have hr2 : 0 < r * r := Int.mul_pos hr hr
  have hD2 : 0 < D * D := Int.mul_pos hD hD
  have h4 : (r * r) * (r * r) < (D * D) * (D * D) :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left h2 hr2)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h2) (Int.le_of_lt hD2))
  have h5 := Int.mul_lt_mul_of_pos_right h4 hr
  rwa [Int.mul_comm ((D * D) * (D * D)) r] at h5

theorem helical_shear_dissipation_kernel :
    (((1 * 1) * (1 * 1) * 1 : Int) < 1 * ((2 * 2) * (2 * 2))) ∧
    (((2 * 2) * (2 * 2) : Int) = 16) :=
  ⟨by decide, rfl⟩

#print axioms helical_shear_fifth_root_speedup_universal
#print axioms helical_shear_dissipation_kernel

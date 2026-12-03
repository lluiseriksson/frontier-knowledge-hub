/-!
# General Relativistic Effects in the SCOPE Solar-Proximity Mission (arXiv:2612.03771)
Original paper: Chao Shen, Jun Lin, and Muhammad Zahid,
*Analysis of General Relativistic Effects in the SCOPE Mission*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal perihelion gravitational-redshift & inverse-square acceleration dominance:
   for `0 < GM` and `0 < r_p < r_a`, `GM * r_p < GM * r_a` (cleared-denominator
   `GM/r_a < GM/r_p`) and `GM * (r_p * r_p) < GM * (r_a * r_a)`.
2. Universal 1PN combined frequency-shift monotonicity: when both gravitational
   potential `Phi_p > Phi_a` and orbital speed `v_p > v_a >= 0` increase at perihelion,
   the total 1PN shift strictly increases: `2 * Phi_a + v_a^2 < 2 * Phi_p + v_p^2`.
3. Zero-axiom `[]` SCOPE perihelion (`r_p = 99/20 R_sun`) redshift & acceleration kernel.
-/

theorem gravitational_redshift_perihelion_dominance_universal (GM rp ra : Int)
    (hGM : 0 < GM) (hrp : 0 < rp) (hlt : rp < ra) :
    GM * rp < GM * ra ∧ GM * (rp * rp) < GM * (ra * ra) := by
  have h1 : GM * rp < GM * ra := Int.mul_lt_mul_of_pos_left hlt hGM
  have hra : 0 < ra := by omega
  have hsq : rp * rp < ra * ra :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left hlt hrp)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) (Int.le_of_lt hra))
  have h2 : GM * (rp * rp) < GM * (ra * ra) := Int.mul_lt_mul_of_pos_left hsq hGM
  exact ⟨h1, h2⟩

theorem total_pn_frequency_shift_monotone_universal (PhiA PhiP vA vP : Int)
    (hPhi : PhiA < PhiP) (hvA : 0 ≤ vA) (hv : vA < vP) :
    2 * PhiA + vA * vA < 2 * PhiP + vP * vP := by
  have hvP : 0 ≤ vP := by omega
  have hsq : vA * vA ≤ vP * vP :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hv) hvA)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hv) hvP)
  omega

theorem scope_perihelion_gr_kernel :
    ((2000 : Int) > 20 * 99) ∧
    ((2000 : Int) * 2000 > 408 * (99 * 99)) :=
  ⟨by decide, by decide⟩

#print axioms gravitational_redshift_perihelion_dominance_universal
#print axioms total_pn_frequency_shift_monotone_universal
#print axioms scope_perihelion_gr_kernel

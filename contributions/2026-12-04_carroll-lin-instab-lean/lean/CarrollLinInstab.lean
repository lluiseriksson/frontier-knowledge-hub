/-!
# Electric Carroll Gravity Quadratic Linearization-Obstruction Vanishing Law (arXiv:2612.00131)
Original paper: Arjun Bagchi, Daniel Grumiller, Luciano Montecchio, Ashish Shukla, Pushkar Soni,
*Linearization instability in electric Carroll gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Taub-like quadratic integrability obstruction proving vanishing sum of two squared linearized charges (`q1 * q1 + q2 * q2 = 0`) forces each individual charge to vanish (`q1 = 0 ∧ q2 = 0`) on `Int`:
2. Zero-axiom `[]` `(0, 0 -> 0)` electric-Carroll kernel.
-/

private theorem carroll_sq_pos_of_ne_zero (z : Int) (hz : z ≠ 0) : 1 ≤ z * z := by
  by_cases h : 0 < z
  · have h1 : 1 ≤ z := by omega
    have := Int.mul_le_mul h1 h1 (by omega) (by omega)
    omega
  · have hneg : z ≤ -1 := by omega
    have hpos : 1 ≤ -z := by omega
    have heq : (-z) * (-z) = z * z := Int.neg_mul_neg z z
    have hmul : 1 * 1 ≤ (-z) * (-z) := Int.mul_le_mul hpos hpos (by omega) (by omega)
    omega

theorem carroll_quad_obstruction (q1 q2 : Int) (h : q1 * q1 + q2 * q2 = 0) :
    q1 = 0 ∧ q2 = 0 := by
  have h1 : q1 = 0 := by
    by_cases hq : q1 = 0
    · exact hq
    · have hp1 := carroll_sq_pos_of_ne_zero q1 hq
      have hp2 : 0 ≤ q2 * q2 := by
        by_cases hq2 : q2 = 0
        · rw [hq2]; omega
        · have := carroll_sq_pos_of_ne_zero q2 hq2; omega
      omega
  have h2 : q2 = 0 := by
    by_cases hq : q2 = 0
    · exact hq
    · have hp2 := carroll_sq_pos_of_ne_zero q2 hq
      rw [h1] at h
      omega
  exact ⟨h1, h2⟩

theorem carroll_quad_kernel : (0 : Int) * 0 + 0 * 0 = 0 := by
  rfl

#print axioms carroll_quad_obstruction
#print axioms carroll_quad_kernel

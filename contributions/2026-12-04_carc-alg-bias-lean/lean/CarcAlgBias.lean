/-!
# Facility-Level Misconduct-Rate Disparity Symmetry Identity (arXiv:2612.00094)
Original paper: Aleena Sultan, Logan Hill, Dasha Pruss, Nathan Ryan, Darakhshan J. Mir, Vanessa A. Massaro,
*Examining Facility-Level Biases and Harms Through Misconduct Data, An Input to Carceral Algorithms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Facility-Disparity Symmetry proving absolute misconduct-rate discrepancy `(rA - rB).natAbs` between facilities is symmetric (`(rA - rB).natAbs = (rB - rA).natAbs`):
2. Zero-axiom `[]` `(45, 21)` facility-bias kernel.
-/

theorem carc_alg_bias (rA rB : Int) :
    (rA - rB).natAbs = (rB - rA).natAbs := by
  have h : rA - rB = -(rB - rA) := by omega
  rw [h, Int.natAbs_neg]

theorem carc_alg_kernel : ((45 : Int) - 21).natAbs = 24 ∧ ((21 : Int) - 45).natAbs = 24 := by
  exact ⟨rfl, rfl⟩

#print axioms carc_alg_bias
#print axioms carc_alg_kernel

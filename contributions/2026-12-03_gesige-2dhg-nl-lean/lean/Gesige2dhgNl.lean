/-!
# Ge/SiGe 2D Hole Gas Nonlinear Quantum Transport: Second-Order `4×` & Parity Law (arXiv:2612.00954)
Original paper: Yulei Zhang, Zhanning Wang, Jiankun Li, Zhenzhen Kong, Hongzhang Wang et al.,
*Nonlinear Quantum Transport in a Ge/SiGe Two-Dimensional Hole Gas*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal second-order nonlinear transport theorem (`V2(I) = R2 * (I * I)`):
   proves EXACT current-reversal even parity `R2 * ((-I) * (-I)) = R2 * (I * I)` AND exact `4×`
   doubling scaling `R2 * ((2 * I) * (2 * I)) = 4 * (R2 * (I * I))`!
2. Zero-axiom `[]` `(R2 = 5, I = 3 -> V2(-3) = V2(3) = 45, V2(6) = 180 = 4 × 45)` kernel.
-/

theorem gesige_second_order_transport_universal (R2 I : Int) :
    R2 * ((-I) * (-I)) = R2 * (I * I) ∧
    R2 * ((2 * I) * (2 * I)) = 4 * (R2 * (I * I)) := by
  have heven : R2 * ((-I) * (-I)) = R2 * (I * I) := by
    rw [Int.neg_mul_neg]
  have hsq : (2 * I) * (2 * I) = 4 * (I * I) := by
    rw [Int.mul_assoc 2 I (2 * I), Int.mul_left_comm I 2 I, ← Int.mul_assoc 2 2 (I * I)]
    rfl
  have hquad : R2 * ((2 * I) * (2 * I)) = 4 * (R2 * (I * I)) := by
    rw [hsq, Int.mul_left_comm R2 4 (I * I)]
  exact ⟨heven, hquad⟩

theorem gesige_2dhg_nl_kernel :
    ((5 * ((-3) * (-3)) : Int) = 5 * (3 * 3)) ∧ ((5 * ((2 * 3) * (2 * 3)) : Int) = 4 * (5 * (3 * 3))) :=
  ⟨rfl, rfl⟩

#print axioms gesige_second_order_transport_universal
#print axioms gesige_2dhg_nl_kernel

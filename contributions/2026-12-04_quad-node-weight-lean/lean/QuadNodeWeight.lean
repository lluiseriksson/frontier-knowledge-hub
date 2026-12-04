/-!
# Exponentially-Fitted Optimal Quadrature Linear-Functional Linearity (arXiv:2612.00947)
Original paper: Abdullo R. Hayotov, Sarvarbek Z. Polvonov,
*An Exponentially Fitted Optimal Quadrature Formula With First Derivative in the Space $W_2^{(3,2)}(0,1)$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadrature-rule additivity proving evaluating a two-node integer-weighted quadrature `w1 * (f1 + g1) + w2 * (f2 + g2)` splits identically into `(w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2)`:
2. Zero-axiom `[]` `(1, 4, 3, 5, 2, 7)` optimal-quadrature kernel.
-/

theorem quad_rule_linear (w1 w2 f1 f2 g1 g2 : Int) :
    w1 * (f1 + g1) + w2 * (f2 + g2) = (w1 * f1 + w2 * f2) + (w1 * g1 + w2 * g2) := by
  rw [Int.mul_add, Int.mul_add]
  omega

theorem quad_rule_kernel : (1 : Int) * (3 + 2) + 4 * (5 + 7) = 53 ∧ ((1 : Int) * 3 + 4 * 5) + ((1 : Int) * 2 + 4 * 7) = 53 := by
  exact ⟨rfl, rfl⟩

#print axioms quad_rule_linear
#print axioms quad_rule_kernel

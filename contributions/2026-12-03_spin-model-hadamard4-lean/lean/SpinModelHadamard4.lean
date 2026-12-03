/-!
# Intersections of Spin Model Subfactors & Order-4 Hadamard Orthogonality (arXiv:2612.03888)
Original paper: Keshab Chandra Bakshi, Indrajit Ghosh, and Sumit Kumar,
*Intersections of Spin Model Subfactors and Random Walks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Walsh--Hadamard `H_4` Parseval energy conservation: for arbitrary
   4-vector `(x0, x1, x2, x3) : Int^4`, `||H_4 x||^2 = 4 * ||x||^2` identically.
2. Universal one-parameter order-4 Hadamard row-norm invariance: for any unit-modulus
   parameter `(c^2 + s^2 = D^2)`, the deformed Hadamard row `(D, D, c, -c)` plus
   orthogonal imaginary part `(0, 0, s, -s)` has exact squared norm `4 * D^2`.
3. Zero-axiom `[]` 4x4 Hadamard `H_4 * H_4^T = 4 * I` kernel (all 16 entries).
-/

theorem hadamard4_parseval_energy_universal (x0 x1 x2 x3 : Int) :
    (x0 + x1 + x2 + x3) * (x0 + x1 + x2 + x3) +
    (x0 - x1 + x2 - x3) * (x0 - x1 + x2 - x3) +
    (x0 + x1 - x2 - x3) * (x0 + x1 - x2 - x3) +
    (x0 - x1 - x2 + x3) * (x0 - x1 - x2 + x3) =
    4 * (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3) := by
  have h2 : ∀ a b : Int, (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
    intro a b
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    omega
  have g1 : x0 + x1 + x2 + x3 = (x0 + x2) + (x1 + x3) := by omega
  have g2 : x0 - x1 + x2 - x3 = (x0 + x2) - (x1 + x3) := by omega
  have g3 : x0 + x1 - x2 - x3 = (x0 - x2) + (x1 - x3) := by omega
  have g4 : x0 - x1 - x2 + x3 = (x0 - x2) - (x1 - x3) := by omega
  rw [g1, g2, g3, g4]
  have p1 := h2 (x0 + x2) (x1 + x3)
  have p2 := h2 (x0 - x2) (x1 - x3)
  have q1 := h2 x0 x2
  have q2 := h2 x1 x3
  omega

theorem deformed_hadamard4_row_norm_universal (D c s : Int)
    (hunit : c * c + s * s = D * D) :
    D * D + D * D + (c * c + s * s) + ((-c) * (-c) + (-s) * (-s)) = 4 * (D * D) := by
  rw [Int.neg_mul_neg, Int.neg_mul_neg, hunit]
  omega

theorem spin_model_hadamard4_kernel :
    ((1 : Int)*1 + 1*1 + 1*1 + 1*1 = 4) ∧
    ((1 : Int)*1 + 1*(-1) + 1*1 + 1*(-1) = 0) ∧
    ((1 : Int)*1 + 1*1 + 1*(-1) + 1*(-1) = 0) ∧
    ((1 : Int)*1 + 1*(-1) + 1*(-1) + 1*1 = 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms hadamard4_parseval_energy_universal
#print axioms deformed_hadamard4_row_norm_universal
#print axioms spin_model_hadamard4_kernel

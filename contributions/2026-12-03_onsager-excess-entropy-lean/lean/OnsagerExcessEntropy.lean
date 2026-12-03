/-!
# Coupled Multi-Domain Onsager Entropy Production: 2nd-Law Positive Semidefiniteness (arXiv:2612.03459)
Original paper: Sagi Senderovich, Anna Zigelman, and Amir Gat,
*Multi-domain Local Learning in Physical Networks from Excess Entropy Production*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-domain coupled Onsager 2nd-Law theorem (`σ = L11*X1² + 2*L12*X1*X2 + L22*X2²`):
   proves the exact Sylvester square-completion identity
   `L11 * (L11*X1² + 2*L12*(X1*X2) + L22*X2²) = (L11*X1 + L12*X2)² + (L11*L22 - L12²) * X2²`,
   certifying `0 <= L11 * σ` whenever `L12² <= L11 * L22`!
2. Zero-axiom `[]` `(L11 = 4, L12 = 3, L22 = 5, X = (2, -3) -> σ = 25, 4*25 = 100 = (-1)² + 11*9)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem onsager_coupled_2domain_2nd_law_universal (L11 L12 L22 X1 X2 : Int)
    (hdet : L12 * L12 ≤ L11 * L22) :
    L11 * (L11 * (X1 * X1) + 2 * (L12 * (X1 * X2)) + L22 * (X2 * X2)) =
    (L11 * X1 + L12 * X2) * (L11 * X1 + L12 * X2) + (L11 * L22 - L12 * L12) * (X2 * X2) ∧
    0 ≤ L11 * (L11 * (X1 * X1) + 2 * (L12 * (X1 * X2)) + L22 * (X2 * X2)) := by
  have hid : L11 * (L11 * (X1 * X1) + 2 * (L12 * (X1 * X2)) + L22 * (X2 * X2)) =
      (L11 * X1 + L12 * X2) * (L11 * X1 + L12 * X2) + (L11 * L22 - L12 * L12) * (X2 * X2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul]
    have f : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
      rw [Int.mul_assoc a b (c * d), Int.mul_left_comm b c d, ← Int.mul_assoc a c (b * d)]
    rw [f L11 X1 L11 X1, f L11 X1 L12 X2, f L12 X2 L11 X1, f L12 X2 L12 X2,
        Int.mul_comm L12 L11, Int.mul_comm X2 X1,
        ← Int.mul_assoc L11 L11 (X1 * X1), ← Int.mul_assoc L11 L22 (X2 * X2),
        Int.mul_left_comm L11 2 (L12 * (X1 * X2)), ← Int.mul_assoc L11 L12 (X1 * X2)]
    omega
  have h1 := sq_nonneg (L11 * X1 + L12 * X2)
  have h2 : 0 ≤ (L11 * L22 - L12 * L12) * (X2 * X2) := Int.mul_nonneg (by omega) (sq_nonneg X2)
  exact ⟨hid, by omega⟩

theorem onsager_excess_entropy_kernel :
    ((4 * (4 * (2 * 2) + 2 * (3 * (2 * (-3))) + 5 * ((-3) * (-3))) : Int) = 100) ∧
    (((-1) * (-1) + (4 * 5 - 3 * 3) * ((-3) * (-3)) : Int) = 100) :=
  ⟨rfl, rfl⟩

#print axioms onsager_coupled_2domain_2nd_law_universal
#print axioms onsager_excess_entropy_kernel

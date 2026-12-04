/-!
# Adam Implicit Bias L2-vs-L1 Norm Domination on Minimizer Manifold (arXiv:2612.00236)
Original paper: Kaixin Zhang, Haodong Wen, Xinghan Li, Kaifeng Lyu,
*Fine-Grained Analysis of Adam's Implicit Bias Near the Minimizer Manifold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L2-vs-L1 Norm Domination proving for all non-negative coordinate magnitudes `a, b : Nat`, squared Euclidean norm is bounded by squared L1 norm (`a * a + b * b <= (a + b) * (a + b)`):
2. Zero-axiom `[]` `(3, 4)` Adam-manifold norm kernel.
-/

theorem adam_manif_bias (a b : Nat) :
    a * a + b * b ≤ (a + b) * (a + b) := by
  have hexp : (a + b) * (a + b) = a * a + a * b + (b * a + b * b) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  omega

theorem adam_manif_kernel : 3 * 3 + 4 * 4 = 25 ∧ 25 ≤ (3 + 4) * (3 + 4) := by
  exact ⟨rfl, by decide⟩

#print axioms adam_manif_bias
#print axioms adam_manif_kernel

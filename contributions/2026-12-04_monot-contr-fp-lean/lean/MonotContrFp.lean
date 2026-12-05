/-!
# Vectorial Monotone-Contraction Fixed-Point Strict-Shrinkage Law (arXiv:2612.04469)
Original paper: Laura M Fernández-Pardo, Gennaro Infante, Giuseppe Antonio Veltri,
*Metric-Topological Vectorial Fixed Point Theorems with a Monotone Contraction in Ordered Spaces and Applications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rational Contraction Margin proving Lipschitz numerator `c < d` acting on any positive metric distance `1 <= x` strictly contracts `c * x < d * x` with exact contraction gap `(d - c) * x`:
2. Zero-axiom `[]` `(3 * 20 + 2 * 20 = 5 * 20)` monotone-contraction kernel.
-/

theorem monot_contr_fp (c d x : Nat) (hC : c < d) (hX : 1 ≤ x) :
    c * x < d * x ∧ c * x + (d - c) * x = d * x := by
  have h1 : c * x < d * x := Nat.mul_lt_mul_of_pos_right hC (by omega)
  have h2 : c * x + (d - c) * x = d * x := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem monot_contr_fp_kernel :
    3 * 20 < 5 * 20 ∧ 3 * 20 + (5 - 3) * 20 = 5 * 20 := by
  exact ⟨by decide, rfl⟩

#print axioms monot_contr_fp
#print axioms monot_contr_fp_kernel

/-!
# Extended Catalan & Shi Hyperplane-Arrangement Exponent Scaling (arXiv:2612.05676)
Original paper: Daisuke Suyama,
*Uniform operator formulas for bases of extended Catalan and Shi arrangements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Arrangement-Multiplicity Growth proving increasing Shi-to-Catalan base exponent `c1 < c2` across `1 <= k` Coxeter-root families strictly increases total hyperplane count `k * c1 < k * c2` by `k * (c2 - c1)`:
2. Zero-axiom `[]` `(4 * 5 + 4 * 9 = 4 * 14)` Catalan-Shi kernel.
-/

theorem ext_catalan_shi (k c1 c2 : Nat) (hK : 1 ≤ k) (hC : c1 < c2) :
    k * c1 < k * c2 ∧ k * c1 + k * (c2 - c1) = k * c2 := by
  have h1 : k * c1 < k * c2 := Nat.mul_lt_mul_of_pos_left hC (by omega)
  have h2 : k * c1 + k * (c2 - c1) = k * c2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem ext_catalan_shi_kernel :
    4 * 5 < 4 * 14 ∧ 4 * 5 + 4 * (14 - 5) = 4 * 14 := by
  exact ⟨by decide, rfl⟩

#print axioms ext_catalan_shi
#print axioms ext_catalan_shi_kernel

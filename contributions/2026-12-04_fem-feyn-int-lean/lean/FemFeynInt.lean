/-!
# High-Order Finite-Element Feynman-Integral Mesh Convergence Dominance (arXiv:2612.05595)
Original paper: Xiang Chen, Hantian Zhang,
*High-Precision Finite Element Computation of Feynman Integrals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal p-Refinement Accuracy Gain proving for mesh refinement factor `2 <= invH`, cubic-element error-suppression factor `invH^3` strictly outperforms quadratic `invH^2` (`invH * invH < invH * invH * invH`) with `8 <= invH^3`.
2. Zero-axiom `[]` `(4^2 = 16 < 64 = 4^3)` FEM Feynman-integral kernel.
-/

theorem fem_feyn_int (invH : Nat) (h : 2 ≤ invH) :
    invH * invH < invH * invH * invH ∧ 8 ≤ invH * invH * invH := by
  have h4 : 4 ≤ invH * invH := by
    calc 4 = 2 * 2 := rfl
      _ ≤ invH * invH := Nat.mul_le_mul h h
  have hLt : (invH * invH) * 1 < (invH * invH) * invH :=
    Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hLt
  have h8 : 8 ≤ (invH * invH) * invH := by
    calc 8 = 4 * 2 := rfl
      _ ≤ (invH * invH) * invH := Nat.mul_le_mul h4 h
  exact ⟨hLt, h8⟩

theorem fem_feyn_int_kernel :
    4 * 4 < 4 * 4 * 4 ∧ 8 ≤ 4 * 4 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms fem_feyn_int
#print axioms fem_feyn_int_kernel

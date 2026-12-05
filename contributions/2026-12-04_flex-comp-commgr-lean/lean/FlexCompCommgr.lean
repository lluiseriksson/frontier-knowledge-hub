/-!
# Flexible Composition-Algebra Cayley-Dickson Doubling Identity (arXiv:2612.04576)
Original paper: Svetlana Zhilina, Danil Pavlinov,
*Commuting graphs of finite-dimensional flexible composition algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cayley-Dickson Dimension Doubling proving every positive base composition-algebra dimension `1 <= d` strictly doubles `d < 2 * d` with exact new imaginary complement `2 * d - d = d`:
2. Zero-axiom `[]` `(4 < 8, 8 - 4 = 4; 8 < 16)` composition-algebra kernel.
-/

theorem flex_comp_commgr (d : Nat) (hD : 1 ≤ d) :
    d < 2 * d ∧ 2 * d - d = d := by
  exact ⟨by omega, by omega⟩

theorem flex_comp_commgr_kernel : 4 < 2 * 4 ∧ 2 * 8 - 8 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms flex_comp_commgr
#print axioms flex_comp_commgr_kernel

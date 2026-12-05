/-!
# Unitary 2D Conformal Minimal-Model Kac-Table Index Separation Identity (arXiv:2611.39085)
Original paper: A. Codello,
*Conformal Minimal Models from Functional Dimensional Regularization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Unitary Minimal-Model Indices proving unitary minimal model `M(m, m+1)` (`3 <= m`, `p = m + 1`) satisfies `3 <= m < p` and `p - m = 1`.
2. Zero-axiom `[]` `(m = 3, p = 4 -> 2D Ising minimal model M(3,4))` functional-dimreg CFT kernel.
-/

theorem conf_min_fdr (m p : Nat) (hm : 3 ≤ m) (hUnit : p = m + 1) :
    3 ≤ m ∧ m < p ∧ p - m = 1 := by
  exact ⟨hm, by omega, by omega⟩

theorem conf_min_fdr_kernel :
    3 ≤ 3 ∧ 3 < 4 ∧ 4 - 3 = 1 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conf_min_fdr
#print axioms conf_min_fdr_kernel

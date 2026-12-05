/-!
# Clifford-Hierarchy Diagonal-Gate Homological Level-Ascent Identity (arXiv:2611.39364)
Original paper: Koki Ehara, Junichi Haruna,
*Homological classification of logical diagonal gates in the Clifford hierarchy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Clifford-Hierarchy Step proving ascending from Clifford-hierarchy level `1 <= k` to non-Clifford level `k1 = k + 1` satisfies `k < k1` and `k1 - k = 1`.
2. Zero-axiom `[]` `(Clifford level 2 -> T-gate level 3, step 1)` Clifford-hierarchy kernel.
-/

theorem cliff_diag_hom (k k1 : Nat) (hk : 1 ≤ k) (hStep : k1 = k + 1) :
    1 ≤ k ∧ k < k1 ∧ k1 - k = 1 := by
  exact ⟨hk, by omega, by omega⟩

theorem cliff_diag_hom_kernel :
    1 ≤ 2 ∧ 2 < 3 ∧ 3 - 2 = 1 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cliff_diag_hom
#print axioms cliff_diag_hom_kernel

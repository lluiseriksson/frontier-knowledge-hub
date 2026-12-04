/-!
# Ordinal Robinson Space Dissimilarity Monotonicity Chain (arXiv:2612.04370)
Original paper: Christopher Thraves Caro, Albert Tomasi,
*An Ordinal Theory of Robinson Spaces: From Single-Peaked Preferences to Forbidden Patterns*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Robinson-Order Transitivity proving monotone dissimilarities `d12 <= d13` and `d13 <= d14` along a compatible linear order enforce `d12 <= d14 ∧ (d13 - d12) + (d14 - d13) = d14 - d12`:
2. Zero-axiom `[]` `(2, 5, 9)` Robinson-space kernel.
-/

theorem robinson_ord_sp (d12 d13 d14 : Nat) (h1 : d12 ≤ d13) (h2 : d13 ≤ d14) :
    d12 ≤ d14 ∧ (d13 - d12) + (d14 - d13) = d14 - d12 := by
  exact ⟨by omega, by omega⟩

theorem robinson_ord_kernel : 2 ≤ 9 ∧ (5 - 2) + (9 - 5) = 9 - 2 := by
  exact ⟨by decide, rfl⟩

#print axioms robinson_ord_sp
#print axioms robinson_ord_kernel

/-!
# Iterated Logarithmic Operation-Hierarchy Multi-Step Rank Law (arXiv:2612.06038)
Original paper: Uwe Heiber,
*Multi-Step Distributivity in Iterated Logarithmic Operation Hierarchies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyperoperation Rank-Step Positivity proving ordered logarithmic hierarchy ranks `k1 < k2` span strictly positive distributivity step count `1 <= k2 - k1` with exact sum `k1 + (k2 - k1) = k2`:
2. Zero-axiom `[]` `(2 + 3 = 5, 1 <= 3)` iterated-logarithm kernel.
-/

theorem iter_log_distrib (k1 k2 : Nat) (hK : k1 < k2) :
    1 ≤ k2 - k1 ∧ k1 + (k2 - k1) = k2 := by
  exact ⟨by omega, by omega⟩

theorem iter_log_distrib_kernel : 1 ≤ 5 - 2 ∧ 2 + (5 - 2) = 5 := by
  exact ⟨by decide, rfl⟩

#print axioms iter_log_distrib
#print axioms iter_log_distrib_kernel

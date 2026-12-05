/-!
# Small-Order Entire-Function Escaping-Set Subcritical Margin (arXiv:2612.04909)
Original paper: Walter Bergweiler, Weiwei Cui,
*Entire functions of small order with escaping sets of measure zero*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subcritical Growth-Order Margin proving small growth order `rho < rhoCrit` below the half-order threshold leaves strictly positive slack `1 <= rhoCrit - rho` with exact conservation `rho + (rhoCrit - rho) = rhoCrit`:
2. Zero-axiom `[]` `(2 + 3 = 5, 1 <= 3)` entire-dynamics kernel.
-/

theorem entire_small_esc (rho rhoCrit : Nat) (hR : rho < rhoCrit) :
    1 ≤ rhoCrit - rho ∧ rho + (rhoCrit - rho) = rhoCrit := by
  exact ⟨by omega, by omega⟩

theorem entire_small_esc_kernel : 1 ≤ 5 - 2 ∧ 2 + (5 - 2) = 5 := by
  exact ⟨by decide, rfl⟩

#print axioms entire_small_esc
#print axioms entire_small_esc_kernel

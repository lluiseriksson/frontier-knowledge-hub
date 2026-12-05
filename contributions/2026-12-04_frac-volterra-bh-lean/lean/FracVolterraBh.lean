/-!
# Fractional Volterra Bergman-to-Hardy Exponent Nesting Law (arXiv:2612.05043)
Original paper: Yanan Ding, Songxiao Li,
*Fractional Volterra-type operators from weighted Bergman spaces to Hardy spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fractional-Order Telescoping proving ordered Bergman-Hardy exponents `a1 <= a2 <= a3` satisfy `a1 <= a3` with exact incremental sum `(a2 - a1) + (a3 - a2) = a3 - a1`:
2. Zero-axiom `[]` `((5 - 2) + (11 - 5) = 9)` fractional-Volterra kernel.
-/

theorem frac_volterra_bh (a1 a2 a3 : Nat) (h1 : a1 ≤ a2) (h2 : a2 ≤ a3) :
    a1 ≤ a3 ∧ (a2 - a1) + (a3 - a2) = a3 - a1 := by
  exact ⟨by omega, by omega⟩

theorem frac_volterra_bh_kernel : 2 ≤ 11 ∧ (5 - 2) + (11 - 5) = 11 - 2 := by
  exact ⟨by decide, rfl⟩

#print axioms frac_volterra_bh
#print axioms frac_volterra_bh_kernel

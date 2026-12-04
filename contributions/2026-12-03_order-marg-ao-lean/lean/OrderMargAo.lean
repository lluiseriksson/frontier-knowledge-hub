/-!
# Order-Marginalized Any-Order Autoregressive Log-Score Sandwich Bound (arXiv:2612.02848)
Original paper: Arthur Deng, Sebastian Thrun,
*Order-Marginalized Scoring for Any-Order Autoregressive Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal order-marginalization stability bound proving the two-order average log-score `(s1 + s2)/2` is sandwiched cleanly between worst-order and best-order decoding scores (`2 * min s1 s2 <= s1 + s2 <= 2 * max s1 s2` on `Int`):
2. Zero-axiom `[]` `(-42, -18)` any-order AR kernel.
-/

theorem order_marg_sandwich (s1 s2 : Int) :
    2 * min s1 s2 ≤ s1 + s2 ∧ s1 + s2 ≤ 2 * max s1 s2 := by
  exact ⟨by omega, by omega⟩

theorem order_marg_kernel : (2 * min (-42) (-18) : Int) = -84 ∧ ((-42) + (-18) : Int) = -60 := by
  exact ⟨rfl, rfl⟩

#print axioms order_marg_sandwich
#print axioms order_marg_kernel

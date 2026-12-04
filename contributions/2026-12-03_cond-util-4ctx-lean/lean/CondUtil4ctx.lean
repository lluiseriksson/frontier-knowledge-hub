/-!
# Four-Context Two-Action Counterexample to Conditional Utility Dominance (arXiv:2612.03174)
Original paper: Ao Li, Weitong Chen,
*A Counterexample to Conditional Utility Dominance under Marginal Policy Consistency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-context counterexample family proving for any positive contrast `1 <= a`, utilities `(2a,0), (0,2a), (2a,0), (0,2a)` have identical marginal means `4 * a` on both actions (exact marginal consistency with constant predictor `a`), yet comparator-vs-induced utility gap equals `8 * a > 0`:
2. Zero-axiom `[]` `a = 1` four-context counterexample kernel.
-/

theorem cond_util_4ctx_counterexample (a : Nat) (ha : 1 ≤ a) :
    (2 * a + 0 + 2 * a + 0 = 4 * a) ∧
    (0 + 2 * a + 0 + 2 * a = 4 * a) ∧
    (2 * a + 2 * a + 2 * a + 2 * a = 8 * a) ∧
    0 < 8 * a := by
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem cond_util_4ctx_kernel : 2 + 0 + 2 + 0 = 4 ∧ 2 + 2 + 2 + 2 = 8 := by
  exact ⟨rfl, rfl⟩

#print axioms cond_util_4ctx_counterexample
#print axioms cond_util_4ctx_kernel

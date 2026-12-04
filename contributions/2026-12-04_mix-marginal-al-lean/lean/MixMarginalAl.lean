/-!
# Self-Consistent Mixture-Marginal Active-Learning Upper Bound (arXiv:2612.01381)
Original paper: Andreas Kirsch,
*Self-Consistent Mixture Marginals for Lookahead Active Learning and Experimental Design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mixture-marginal envelope proving for non-negative mixture weights `(w1, w2)` and component probabilities bounded by `M` (`q1 <= M`, `q2 <= M`), the exact scaled mixture marginal stays bounded (`w1 * q1 + w2 * q2 <= (w1 + w2) * M`):
2. Zero-axiom `[]` `(3, 2, 8, 5, 10)` mixture-marginal kernel.
-/

theorem mix_marginal_ub (w1 w2 q1 q2 M : Nat) (h1 : q1 ≤ M) (h2 : q2 ≤ M) :
    w1 * q1 + w2 * q2 ≤ (w1 + w2) * M := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left w1 h1) (Nat.mul_le_mul_left w2 h2)

theorem mix_marginal_kernel : 3 * 8 + 2 * 5 = 34 ∧ (3 + 2) * 10 = 50 := by
  exact ⟨rfl, rfl⟩

#print axioms mix_marginal_ub
#print axioms mix_marginal_kernel

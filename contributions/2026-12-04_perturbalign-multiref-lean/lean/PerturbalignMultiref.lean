/-!
# PerturbAlign Multi-Reference Cell-Perturbation Convex Envelope (arXiv:2612.01864)
Original paper: Jie Deng, Dan Liu, Libo Zhang,
*PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-reference convex bound proving any non-negative weighted sum of two reference perturbation profiles bounded above by `u` (`r1 <= u`, `r2 <= u`) stays bounded by `(w1 + w2) * u` (`w1 * r1 + w2 * r2 <= (w1 + w2) * u`):
2. Zero-axiom `[]` `(3, 2, 12, 9, 12)` PerturbAlign kernel.
-/

theorem perturbalign_convex_ub (w1 w2 r1 r2 u : Nat) (h1 : r1 ≤ u) (h2 : r2 ≤ u) :
    w1 * r1 + w2 * r2 ≤ (w1 + w2) * u := by
  have ha : w1 * r1 ≤ w1 * u := Nat.mul_le_mul_left w1 h1
  have hb : w2 * r2 ≤ w2 * u := Nat.mul_le_mul_left w2 h2
  rw [Nat.add_mul]
  exact Nat.add_le_add ha hb

theorem perturbalign_kernel : 3 * 12 + 2 * 9 = 54 ∧ (3 + 2) * 12 = 60 := by
  exact ⟨rfl, rfl⟩

#print axioms perturbalign_convex_ub
#print axioms perturbalign_kernel

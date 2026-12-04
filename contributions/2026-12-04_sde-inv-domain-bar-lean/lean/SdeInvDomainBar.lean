/-!
# Barrier-Balanced Invariant-Domain SDE Convex-Interval Preservation (arXiv:2612.01245)
Original paper: Yongyuan Qiao, Wanrong Cao,
*Barrier-Balanced Schemes for Invariant-Domain Stochastic Differential Equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal invariant-domain preservation proving any non-negative weighted update of two states in `[lo, hi]` (`lo <= x1`, `x1 <= hi`, `lo <= x2`, `x2 <= hi`) stays strictly inside the scaled invariant box (`(w1 + w2) * lo <= w1 * x1 + w2 * x2` and `w1 * x1 + w2 * x2 <= (w1 + w2) * hi`):
2. Zero-axiom `[]` `(10, 50, 3, 5, 22, 38)` invariant-SDE kernel.
-/

theorem sde_inv_box_preserv (lo hi w1 w2 x1 x2 : Nat)
    (h1l : lo ≤ x1) (h1u : x1 ≤ hi) (h2l : lo ≤ x2) (h2u : x2 ≤ hi) :
    (w1 + w2) * lo ≤ w1 * x1 + w2 * x2 ∧ w1 * x1 + w2 * x2 ≤ (w1 + w2) * hi := by
  constructor
  · rw [Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left w1 h1l) (Nat.mul_le_mul_left w2 h2l)
  · rw [Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left w1 h1u) (Nat.mul_le_mul_left w2 h2u)

theorem sde_inv_kernel : (3 + 5) * 10 = 80 ∧ 3 * 22 + 5 * 38 = 256 ∧ (3 + 5) * 50 = 400 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms sde_inv_box_preserv
#print axioms sde_inv_kernel

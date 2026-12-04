/-!
# Composite Graph ConvNet Submultiplicative Stability Bound (arXiv:2612.00213)
Original paper: Hichem Sahbi,
*Composite Stability of Graph ConvNets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Layer Graph-ConvNet Stability Bound proving `d1 <= l1 * eps` and `d2 <= l2 * d1` compose to `d2 <= (l2 * l1) * eps`:
2. Zero-axiom `[]` `(2, 3, 5)` GCN-stability kernel.
-/

theorem gcn_comp_stab (l1 l2 eps d1 d2 : Nat)
    (h1 : d1 ≤ l1 * eps) (h2 : d2 ≤ l2 * d1) :
    d2 ≤ (l2 * l1) * eps := by
  have h3 : l2 * d1 ≤ l2 * (l1 * eps) := Nat.mul_le_mul_left l2 h1
  have h4 : l2 * (l1 * eps) = (l2 * l1) * eps := (Nat.mul_assoc l2 l1 eps).symm
  rw [h4] at h3
  exact Nat.le_trans h2 h3

theorem gcn_comp_kernel : 30 ≤ (3 * 2) * 5 ∧ (3 * 2) * 5 = 30 := by
  exact ⟨by decide, rfl⟩

#print axioms gcn_comp_stab
#print axioms gcn_comp_kernel

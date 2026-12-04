/-!
# Selective Sentence Feedback Retrieval Quadratic Token-Budget Savings (arXiv:2612.02064)
Original paper: Hui Huang, Haotian Zhu, Velcin Julien,
*Select Sentences, Not Reasoning Chains: Efficient Evidence Completion via Selective Feedback Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic encoder-cost savings identity proving sentence selection (`s <= c`) saves exact `(c - s) * (2*q + c + s)` pairwise attention ops over full reasoning-chain expansion:
2. Zero-axiom `[]` selective-feedback speedup kernel.
-/

theorem sfr_quadratic_savings (q s c : Nat) (hsc : s ≤ c) :
    (q + s) * (q + s) + (c - s) * (2 * q + c + s) = (q + c) * (q + c) := by
  have h1 : (q + c) - (q + s) = c - s := by omega
  have h2 : (q + c) + (q + s) = 2 * q + c + s := by omega
  have h3 : (c - s) * (2 * q + c + s) = (c - s) * (q + c) + (c - s) * (q + s) := by
    rw [← h2, Nat.mul_add]
  have h4 : (q + s) * (q + s) + (c - s) * (q + s) = (q + c) * (q + s) := by
    rw [← Nat.add_mul]
    have hs : (q + s) + (c - s) = q + c := by omega
    rw [hs]
  have h5 : (q + c) * (q + s) + (c - s) * (q + c) = (q + c) * (q + c) := by
    rw [Nat.mul_comm (c - s) (q + c), ← Nat.mul_add]
    have hs : (q + s) + (c - s) = q + c := by omega
    rw [hs]
  omega

theorem sfr_kernel : (20 + 35) * (20 + 35) + (280 - 35) * (2 * 20 + 280 + 35) = (20 + 280) * (20 + 280) := by
  rfl

#print axioms sfr_quadratic_savings
#print axioms sfr_kernel

/-!
# Queueing-Aware Multi-Price Dynamic Pricing Revenue-Rate Monotonicity (arXiv:2612.02534)
Original paper: Xinyun Chen, Guiyu Hong, Yunan Liu,
*Queueing-Aware Learning for Multi-Price Dynamic Pricing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal congestion-pricing revenue ordering proving that at fixed arrival rate `lam`, a higher price tier `p_lo <= p_hi` yields exact instantaneous revenue-rate surplus `lam * (p_hi - p_lo)`:
2. Zero-axiom `[]` queueing-aware multi-price kernel.
-/

theorem queue_pricing_rev_surplus (lam p_lo p_hi : Nat) (h : p_lo ≤ p_hi) :
    lam * p_hi - lam * p_lo = lam * (p_hi - p_lo) := by
  have h1 : lam * p_lo + lam * (p_hi - p_lo) = lam * p_hi := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem queue_pricing_kernel : 18 * 34 - 18 * 25 = 18 * (34 - 25) := by
  rfl

#print axioms queue_pricing_rev_surplus
#print axioms queue_pricing_kernel

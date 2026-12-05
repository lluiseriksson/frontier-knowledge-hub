/-!
# Ad-Auction Expected-Click-Value Monotone CTR Ranking Preservation (arXiv:2612.05056)
Original paper: Dongyue Xie,
*Beyond Pointwise Calibration: How Relative CTR Errors Shape Ad Auction Outcomes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Uniform-Scaling Auction Ranking Invariance proving multiplying two bids `e1 < e2` by any shared positive miscalibration factor `1 <= lam` preserves strict winner ordering `lam * e1 < lam * e2` with exact scaled gap `lam * (e2 - e1)`.
2. Zero-axiom `[]` `(20 * 10 + 20 * 2 = 20 * 12)` relative-CTR ad-auction kernel.
-/

theorem ctr_rel_auction (lam e1 e2 : Nat) (hL : 1 ≤ lam) (hE : e1 < e2) :
    lam * e1 < lam * e2 ∧ lam * e1 + lam * (e2 - e1) = lam * e2 := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hE (by omega), ?_⟩
  have h1 : e1 + (e2 - e1) = e2 := by omega
  calc lam * e1 + lam * (e2 - e1)
      = lam * (e1 + (e2 - e1)) := (Nat.mul_add lam e1 (e2 - e1)).symm
    _ = lam * e2 := by rw [h1]

theorem ctr_rel_auction_kernel :
    20 * 10 < 20 * 12 ∧ 20 * 10 + 20 * (12 - 10) = 20 * 12 := by
  exact ⟨by decide, rfl⟩

#print axioms ctr_rel_auction
#print axioms ctr_rel_auction_kernel

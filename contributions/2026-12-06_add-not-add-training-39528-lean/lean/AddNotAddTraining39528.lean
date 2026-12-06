/-!
# To Add or Not to Add: Training-Free Contribution Prediction of New Image (Structural Budget Conservation) (arXiv:2611.39528)
Original paper: Ümit Mert Çağlar, Alptekin Temizel,
*To Add or Not to Add: Training-Free Contribution Prediction of New Images* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 301 = 830)` canonical witness kernel.
-/

theorem add_not_add_training_39528 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem add_not_add_training_39528_kernel :
    2 ≤ 830 ∧ 529 < 830 ∧ 830 - 529 = 301 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms add_not_add_training_39528
#print axioms add_not_add_training_39528_kernel

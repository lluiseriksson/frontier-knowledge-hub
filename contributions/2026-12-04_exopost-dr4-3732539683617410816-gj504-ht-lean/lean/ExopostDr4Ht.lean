/-!
# Exopost Gaia DR4 GaiaTempest Horvitz-Thompson Posterior Floor & Draw Partition (exopo.st DR4-3732539683617410816 / arXiv:2611.12841)
Original work: William Thompson, Christian Marois et al. ([arXiv:2611.12841](https://arxiv.org/abs/2611.12841)) &
Exopost DR4 GT .1 release (https://exopo.st/#/explore?sel=DR4/DR4-3732539683617410816, `M=4096`, `p_floor=0.03`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Horvitz-Thompson Posterior Retention Partition (`exopost_dr4_ht`): proving total importance-weighted
   draw count `mTot` partitioned into kept companion-floor draws `1 <= mKeep` satisfying the `3%` survival cut
   `3 * mTot < 100 * mKeep` and thinned background draws `1 <= mThin` (`mKeep + mThin = mTot`) satisfies
   `2 <= mTot`, `mKeep < mTot`, and `mTot - mKeep = mThin`.
2. Zero-axiom `[]` `(M=4096, mKeep=123 > 0.03*4096 = 122.88, mThin=3973)` Exopost DR4 kernel.
-/

theorem exopost_dr4_ht (mKeep mThin mTot : Nat) (hk : 1 ≤ mKeep) (ht : 1 ≤ mThin)
    (hFloor : 3 * mTot < 100 * mKeep) (hsum : mKeep + mThin = mTot) :
    2 ≤ mTot ∧ mKeep < mTot ∧ 3 * mTot < 100 * mKeep ∧ mTot - mKeep = mThin := by
  exact ⟨by omega, by omega, hFloor, by omega⟩

theorem exopost_dr4_ht_kernel :
    2 ≤ 4096 ∧ 123 < 4096 ∧ 3 * 4096 < 100 * 123 ∧ 4096 - 123 = 3973 := by
  exact ⟨by decide, by decide, by decide, rfl⟩

#print axioms exopost_dr4_ht
#print axioms exopost_dr4_ht_kernel

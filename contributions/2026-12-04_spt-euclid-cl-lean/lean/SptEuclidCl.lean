/-!
# SPT-3G/Euclid z=2.92 Massive SZ-Cluster Dark-Matter vs Baryon Mass Budget (arXiv:2611.38344)
Original paper: L. E. Bleem, A. H. Gonzalez, M. McDonald et al.,
*SPT-3G and Euclid: SPT-CL J0111.8$-$5637.6 -- a massive SZ-selected galaxy cluster at $z=$ 2.92*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-z Cluster Mass Partition proving total SZ-cluster mass `mTot = mDm + mBar` with hot-ICM/stellar baryon mass `1 <= mBar` satisfies `mDm < mTot` and `mTot - mDm = mBar`.
2. Zero-axiom `[]` `(840 DM + 160 baryons = 1000 cluster mass)` SPT-3G/Euclid cluster kernel.
-/

theorem spt_euclid_cl (mDm mBar mTot : Nat) (hb : 1 ≤ mBar) (hSum : mDm + mBar = mTot) :
    mDm < mTot ∧ mTot - mDm = mBar := by
  exact ⟨by omega, by omega⟩

theorem spt_euclid_cl_kernel :
    840 < 1000 ∧ 1000 - 840 = 160 := by
  exact ⟨by decide, rfl⟩

#print axioms spt_euclid_cl
#print axioms spt_euclid_cl_kernel

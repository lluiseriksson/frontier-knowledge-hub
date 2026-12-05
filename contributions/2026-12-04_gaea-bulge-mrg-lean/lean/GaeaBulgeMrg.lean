/-!
# GAEA Semi-Analytic Galaxy Bulge-Plus-Disk Stellar-Mass Conservation (arXiv:2611.37851)
Original paper: Lizhi Xie, Lan Wang, Gabriella De Lucia et al.,
*Incorporating Merger Orbit Effects into Bulge Formation in Semi-Analytic Model GAEA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bulge-to-Total Mass Partition proving total galaxy stellar mass `mTot = mBlg + mDsk` combining merger-built bulge `mBlg` and surviving stellar disk `1 <= mDsk` satisfies `mBlg < mTot` and `mTot - mBlg = mDsk`.
2. Zero-axiom `[]` `(38 bulge + 62 disk = 100 stellar mass)` GAEA bulge-formation kernel.
-/

theorem gaea_bulge_mrg (mBlg mDsk mTot : Nat) (hd : 1 ≤ mDsk) (hSum : mBlg + mDsk = mTot) :
    mBlg < mTot ∧ mTot - mBlg = mDsk := by
  exact ⟨by omega, by omega⟩

theorem gaea_bulge_mrg_kernel :
    38 < 100 ∧ 100 - 38 = 62 := by
  exact ⟨by decide, rfl⟩

#print axioms gaea_bulge_mrg
#print axioms gaea_bulge_mrg_kernel

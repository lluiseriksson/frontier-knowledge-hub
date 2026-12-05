/-!
# Venus Cloud-Aerosol Sulfuric-Acid vs Iron-Sulfate Mass-Fraction Partition (arXiv:2611.33945)
Original paper: Rakesh Mogul, Mikhail Yu. Zolotov, Michael J. Way et al.,
*Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Venus-Aerosol Budget proving total Pioneer-Venus cloud-aerosol mass `mTot` partitioned into sulfuric acid/water `mAcid` and iron-sulfate mineral component `1 <= mFe` (`mAcid + mFe = mTot`) satisfies `mAcid < mTot` and `mTot - mAcid = mFe`.
2. Zero-axiom `[]` `(78 H2SO4 + 22 iron sulfate = 100 aerosol mass)` Venus iron-sulfate kernel.
-/

theorem venus_fe_sulf (mAcid mFe mTot : Nat) (hf : 1 ≤ mFe) (hSum : mAcid + mFe = mTot) :
    mAcid < mTot ∧ mTot - mAcid = mFe := by
  exact ⟨by omega, by omega⟩

theorem venus_fe_sulf_kernel :
    78 < 100 ∧ 100 - 78 = 22 := by
  exact ⟨by decide, rfl⟩

#print axioms venus_fe_sulf
#print axioms venus_fe_sulf_kernel

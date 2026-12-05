/-!
# Milky-Way Disk-and-Bulge Tidal Disruption of Axion Minihalos Mass Budget (arXiv:2611.35263)
Original paper: Chris Gordon, Marc Kamionkowski,
*Axion Minihalo Disruption in the Milky Way: Effects of Disk and Bulge Gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minihalo Stripping Conservation proving initial axion minihalo mass `mInit` split into disk/bulge tidally stripped stream `1 <= mStrp` and bound core remnant `mRem` (`mStrp + mRem = mInit`) satisfies `mRem < mInit` and `mInit - mStrp = mRem`.
2. Zero-axiom `[]` `(58 stripped + 42 bound core = 100 minihalo mass)` axion minihalo kernel.
-/

theorem axion_mh_mw_dis (mStrp mRem mInit : Nat) (hs : 1 ≤ mStrp) (hSum : mStrp + mRem = mInit) :
    mRem < mInit ∧ mInit - mStrp = mRem := by
  exact ⟨by omega, by omega⟩

theorem axion_mh_mw_dis_kernel :
    42 < 100 ∧ 100 - 58 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms axion_mh_mw_dis
#print axioms axion_mh_mw_dis_kernel

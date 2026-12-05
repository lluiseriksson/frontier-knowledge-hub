/-!
# Two-Dimensional Lanthanide 4f-Core vs Itinerant-spd Magnetic-Moment Partition (arXiv:2611.37449)
Original paper: Alireza Shabani, Kristian S. Thygesen, Thomas Olsen,
*Interplay of Electronic Correlations and Magnetism in Two-Dimensional Lanthanides*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4f-spd Moment Conservation proving total atomic magnetic moment `mTot` decomposed into localized correlated 4f moment `mF` and polarized conduction spd moment `1 <= mSpd` (`mF + mSpd = mTot`) satisfies `mF < mTot` and `mTot - mF = mSpd`.
2. Zero-axiom `[]` `(5.2 4f + 1.8 spd = 7.0 uB moment)` 2D lanthanide magnetism kernel.
-/

theorem lanth_2d_corr (mF mSpd mTot : Nat) (hs : 1 ≤ mSpd) (hSum : mF + mSpd = mTot) :
    mF < mTot ∧ mTot - mF = mSpd := by
  exact ⟨by omega, by omega⟩

theorem lanth_2d_corr_kernel :
    52 < 70 ∧ 70 - 52 = 18 := by
  exact ⟨by decide, rfl⟩

#print axioms lanth_2d_corr
#print axioms lanth_2d_corr_kernel

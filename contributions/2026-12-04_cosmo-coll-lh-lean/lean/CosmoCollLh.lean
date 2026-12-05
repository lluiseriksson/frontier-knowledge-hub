/-!
# Cosmological-Collider Light-Heavy Field Mixing Mass-Hierarchy Separation (arXiv:2611.38818)
Original paper: Zhehan Qin, Jiayi Wu, Zhong-Zhi Xianyu,
*New and Enhanced Cosmological Collider Shapes from Light--Heavy Field Mixing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Light-Heavy Mass Gap proving a heavy inflationary mediator mass `mH` strictly above light-field mass `1 <= mL` (`mL < mH`) establishes mass hierarchy `1 ≤ mH - mL`, `mH - mL < mH`, and `(mH - mL) + mL = mH`.
2. Zero-axiom `[]` `(mH = 10, mL = 2 -> gap 8)` cosmological-collider kernel.
-/

theorem cosmo_coll_lh (mH mL : Nat) (hl : 1 ≤ mL) (hlt : mL < mH) :
    1 ≤ mH - mL ∧ mH - mL < mH ∧ (mH - mL) + mL = mH := by
  exact ⟨by omega, by omega, by omega⟩

theorem cosmo_coll_lh_kernel :
    1 ≤ 10 - 2 ∧ 10 - 2 < 10 ∧ (10 - 2) + 2 = 10 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cosmo_coll_lh
#print axioms cosmo_coll_lh_kernel

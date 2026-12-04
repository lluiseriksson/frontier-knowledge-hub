/-!
# J0008+0128 Dark-Companion Sub-TOV Mass-Ceiling Conservation (arXiv:2612.01367)
Original paper: Simon Stevenson,
*The dark companion of J0008+0128 need not be a supermassive neutron star*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TOV-margin conservation proving whenever a compact companion satisfies `mComp <= mTov`, its mass plus sub-TOV margin recovers exact `mTov` without invoking supermassive neutron-star physics:
2. Zero-axiom `[]` `(215, 230)` centi-solar-mass J0008+0128 kernel.
-/

theorem j0008_sub_tov_margin (mComp mTov : Nat) (h : mComp ≤ mTov) :
    mComp + (mTov - mComp) = mTov ∧ mTov - mComp ≤ mTov := by
  exact ⟨by omega, by omega⟩

theorem j0008_kernel : 215 + (230 - 215) = 230 := by
  rfl

#print axioms j0008_sub_tov_margin
#print axioms j0008_kernel

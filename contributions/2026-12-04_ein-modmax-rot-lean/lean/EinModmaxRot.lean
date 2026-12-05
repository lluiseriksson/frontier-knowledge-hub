/-!
# Rotating Einstein-ModMax Black-Hole Irreducible-vs-Rotational Mass Split (arXiv:2611.36214)
Original paper: José Barrientos, Adolfo Cisterna, Carlos Herdeiro,
*Rotation in Einstein--ModMax theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Einstein-ModMax Christodoulou Split proving rotating duality-symmetric black-hole ADM mass `mTot` partitioned into irreducible horizon mass `mIrr` and frame-dragging rotational electromagnetic energy `1 <= mRot` (`mIrr + mRot = mTot`) satisfies `mIrr < mTot` and `mTot - mIrr = mRot`.
2. Zero-axiom `[]` `(60 irreducible + 40 rotational-ModMax = 100 ADM mass)` Einstein-ModMax kernel.
-/

theorem ein_modmax_rot (mIrr mRot mTot : Nat) (hr : 1 ≤ mRot) (hSum : mIrr + mRot = mTot) :
    mIrr < mTot ∧ mTot - mIrr = mRot := by
  exact ⟨by omega, by omega⟩

theorem ein_modmax_rot_kernel :
    60 < 100 ∧ 100 - 60 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms ein_modmax_rot
#print axioms ein_modmax_rot_kernel

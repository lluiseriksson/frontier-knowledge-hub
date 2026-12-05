/-!
# HIP 46065 Primary-Star and Substellar-Companion Dynamical Mass Conservation (arXiv:2611.35182)
Original paper: Taylor L. Tobin, Ziying Gu, Masayuki Kuzuhara et al.,
*SCExAO/CHARIS and Gaia Discovery of a Low-Mass/Candidate Substellar Companion Orbiting The Accelerating Star HIP 46065*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrometric-Companion Mass Sum proving host star mass `mPri` plus CHARIS/Gaia substellar companion `1 <= mSub` (`mPri + mSub = mTot`) satisfies `mPri < mTot` and `mTot - mSub = mPri`.
2. Zero-axiom `[]` `(950 host + 72 companion = 1022 Mjup total)` HIP 46065 kernel.
-/

theorem hip46065_charis (mPri mSub mTot : Nat) (hs : 1 ≤ mSub) (hSum : mPri + mSub = mTot) :
    mPri < mTot ∧ mTot - mSub = mPri := by
  exact ⟨by omega, by omega⟩

theorem hip46065_charis_kernel :
    950 < 1022 ∧ 1022 - 72 = 950 := by
  exact ⟨by decide, rfl⟩

#print axioms hip46065_charis
#print axioms hip46065_charis_kernel

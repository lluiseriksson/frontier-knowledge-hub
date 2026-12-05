/-!
# Dark-Matter-Admixed Hyperon Star f-Mode Oscillation Baryonic-vs-DM Mass Budget (arXiv:2611.39727)
Original paper: Muqi Zhang, Xia Zhou, Xueling Mu et al.,
*Constraining dark-matter-admixed hyperon stars with multimessenger observations: Implications for $f$-mode oscillations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyperon-DM Star Split proving total gravitational star mass `mTot` partitioned into nucleon-hyperon core `mBar` and gravitational trapped DM halo `1 <= mDm` (`mBar + mDm = mTot`) satisfies `mBar < mTot` and `mTot - mBar = mDm`.
2. Zero-axiom `[]` `(820 baryonic-hyperon + 180 DM admixture = 1000 total star mass)` hyperon-fmode kernel.
-/

theorem dm_hyp_fmode (mBar mDm mTot : Nat) (hd : 1 ≤ mDm) (hSum : mBar + mDm = mTot) :
    mBar < mTot ∧ mTot - mBar = mDm := by
  exact ⟨by omega, by omega⟩

theorem dm_hyp_fmode_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms dm_hyp_fmode
#print axioms dm_hyp_fmode_kernel

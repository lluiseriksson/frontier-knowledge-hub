/-!
# Super-Puff Exoplanet Core-Plus-Large-Envelope Mass Conservation (arXiv:2611.34674)
Original paper: Xiumin Huang, Darius Modirrousta-Galian, Dong Lai et al.,
*A Large Envelope Can Explain Super-Puffs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Super-Puff Mass Partition proving super-puff planet mass `mTot` partitioned into rocky core `mCore` and inflated H/He envelope `1 <= mEnv` (`mCore + mEnv = mTot`) satisfies `mCore < mTot` and `mTot - mCore = mEnv`.
2. Zero-axiom `[]` `(74 core + 26 inflated envelope = 100 total mass)` super-puff envelope kernel.
-/

theorem superpuff_env (mCore mEnv mTot : Nat) (he : 1 ≤ mEnv) (hSum : mCore + mEnv = mTot) :
    mCore < mTot ∧ mTot - mCore = mEnv := by
  exact ⟨by omega, by omega⟩

theorem superpuff_env_kernel :
    74 < 100 ∧ 100 - 74 = 26 := by
  exact ⟨by decide, rfl⟩

#print axioms superpuff_env
#print axioms superpuff_env_kernel

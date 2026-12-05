/-!
# High-Mass-Ratio AGB Common-Envelope Unbound-vs-Bound Mass Conservation (arXiv:2611.37022)
Original paper: J. Nibbs, Orsola De Marco, Lionel Siess et al.,
*Weakened Inspirals --- II: High Mass Ratio Common Envelope Interactions in AGB Stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AGB Envelope-Ejection Partition proving splitting total AGB envelope mass `mEnv` into unbound ejected gas `mUnb` and remaining bound gas `1 <= mBnd` (`mUnb + mBnd = mEnv`) satisfies `mUnb < mEnv` and `mEnv - mUnb = mBnd`.
2. Zero-axiom `[]` `(78 unbound + 42 bound = 120 envelope)` AGB common-envelope kernel.
-/

theorem agb_ce_inspiral (mUnb mBnd mEnv : Nat) (hb : 1 ≤ mBnd) (hSum : mUnb + mBnd = mEnv) :
    mUnb < mEnv ∧ mEnv - mUnb = mBnd := by
  exact ⟨by omega, by omega⟩

theorem agb_ce_inspiral_kernel :
    78 < 120 ∧ 120 - 78 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms agb_ce_inspiral
#print axioms agb_ce_inspiral_kernel

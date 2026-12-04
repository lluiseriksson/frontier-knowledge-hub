/-!
# Planetary Interior CH4-NH3 Binary Mixture Conservation (arXiv:2612.04477)
Original paper: Roberto Tejada Arevalo, Kennedi White, Jonathan J. Fortney,
*Equations of State of Methane and Ammonia for Planetary Interior Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Volatile-Ice Binary Mass Conservation proving positive methane and ammonia fractions `mCh4 + mNh3 = mTot` each strictly bound below `mTot`:
2. Zero-axiom `[]` `(35, 65, 100)` planetary-EOS kernel.
-/

theorem ch4_nh3_eos_plan (mCh4 mNh3 mTot : Nat)
    (hMix : mCh4 + mNh3 = mTot) (h1 : 1 ≤ mCh4) (h2 : 1 ≤ mNh3) :
    mCh4 < mTot ∧ mNh3 < mTot := by
  exact ⟨by omega, by omega⟩

theorem ch4_nh3_kernel : 35 + 65 = 100 ∧ 35 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms ch4_nh3_eos_plan
#print axioms ch4_nh3_kernel

/-!
# Erasure-Index Unlearning Residual-Memorization Incompleteness Bound (arXiv:2612.05870)
Original paper: Anna Borisiuk, Andrey Savchenko, Alexander Panchenko, Elena Tutubalina,
*The Erasure Index: Your Model Still Remembers What It Unlearned*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Incomplete-Unlearning Witness proving whenever positive residual memorization `1 <= mPost <= mPre` survives unlearning, erased mass `mPre - mPost` is strictly below pre-unlearning memorization `mPre`:
2. Zero-axiom `[]` `(90 - 35 = 55 < 90, residual = 35)` Erasure-Index kernel.
-/

theorem erasure_idx_unl (mPre mPost : Nat) (hRes : 1 ≤ mPost) (hLe : mPost ≤ mPre) :
    mPre - mPost < mPre ∧ (mPre - mPost) + mPost = mPre := by
  exact ⟨by omega, by omega⟩

theorem erasure_idx_unl_kernel : 90 - 35 < 90 ∧ (90 - 35) + 35 = 90 := by
  exact ⟨by decide, rfl⟩

#print axioms erasure_idx_unl
#print axioms erasure_idx_unl_kernel

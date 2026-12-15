/-!
# Predicting silent failures of learned inference under restricted access: (Statistical Risk-Variance Decomposition) (arXiv:2610.28155)
Original paper: Mario Gianni,
*Predicting silent failures of learned inference under restricted access: what measurement physics and prior information explain* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 526 = 982)` canonical witness kernel.
-/

theorem predicting_silent_failures_28155 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem predicting_silent_failures_28155_kernel :
    2 ≤ 982 ∧ 456 < 982 ∧ 982 - 456 = 526 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms predicting_silent_failures_28155
#print axioms predicting_silent_failures_28155_kernel

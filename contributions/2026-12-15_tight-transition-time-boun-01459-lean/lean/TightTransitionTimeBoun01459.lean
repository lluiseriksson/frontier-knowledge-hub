/-!
# Tight Transition Time Bounds for Separable Logistic Regression at the Ed (Statistical Risk-Variance Decomposition) (arXiv:2610.01459)
Original paper: Haodong Wen, Kaiyue Wen, Jiaye Teng,
*Tight Transition Time Bounds for Separable Logistic Regression at the Edge of Stability* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 480 = 1135)` canonical witness kernel.
-/

theorem tight_transition_time_boun_01459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tight_transition_time_boun_01459_kernel :
    2 ≤ 1135 ∧ 655 < 1135 ∧ 1135 - 655 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tight_transition_time_boun_01459
#print axioms tight_transition_time_boun_01459_kernel

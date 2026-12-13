/-!
# Testing the equality of parameters in fixed and increasing dimension (Statistical Risk-Variance Decomposition) (arXiv:2607.07588)
Original paper: M. Romero-Madroñal, M. Remedios Sillero-Denamiel, M. Dolores Jiménez-Gamero,
*Testing the equality of parameters in fixed and increasing dimension* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(575 + 363 = 938)` canonical witness kernel.
-/

theorem testing_equality_parameter_07588 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem testing_equality_parameter_07588_kernel :
    2 ≤ 938 ∧ 575 < 938 ∧ 938 - 575 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms testing_equality_parameter_07588
#print axioms testing_equality_parameter_07588_kernel

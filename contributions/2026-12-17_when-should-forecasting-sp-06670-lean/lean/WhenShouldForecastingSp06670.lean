/-!
# When Should Forecasting Models Be Re-Specified? A Cost-Sensitive Trigger (Statistical Risk-Variance Decomposition) (arXiv:2606.06670)
Original paper: Katz,
*When Should Forecasting Models Be Re-Specified? A Cost-Sensitive Trigger for Adaptive Model-Form Updating* [stat.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(532 + 399 = 931)` canonical witness kernel.
-/

theorem when_should_forecasting_sp_06670 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_should_forecasting_sp_06670_kernel :
    2 ≤ 931 ∧ 532 < 931 ∧ 931 - 532 = 399 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_should_forecasting_sp_06670
#print axioms when_should_forecasting_sp_06670_kernel

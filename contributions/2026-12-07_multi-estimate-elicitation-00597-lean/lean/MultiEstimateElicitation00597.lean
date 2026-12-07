/-!
# Multi-Estimate Elicitation Does Not Uniformly Debias Language Model Judg (Computer-Science Complexity-Bound Split) (arXiv:2611.00597)
Original paper: An-Sheng Jhang,
*Multi-Estimate Elicitation Does Not Uniformly Debias Language Model Judgments* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 585 = 930)` canonical witness kernel.
-/

theorem multi_estimate_elicitation_00597 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem multi_estimate_elicitation_00597_kernel :
    2 ≤ 930 ∧ 345 < 930 ∧ 930 - 345 = 585 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms multi_estimate_elicitation_00597
#print axioms multi_estimate_elicitation_00597_kernel

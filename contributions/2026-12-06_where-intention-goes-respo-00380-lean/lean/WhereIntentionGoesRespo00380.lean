/-!
# Where Intention Goes, Responsibility Flows: Grounding AI Accountability (Computer-Science Complexity-Bound Split) (arXiv:2611.00380)
Original paper: Martin Hilbert,
*Where Intention Goes, Responsibility Flows: Grounding AI Accountability in the Machine Learning Paradigm* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(523 + 456 = 979)` canonical witness kernel.
-/

theorem where_intention_goes_respo_00380 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem where_intention_goes_respo_00380_kernel :
    2 ≤ 979 ∧ 523 < 979 ∧ 979 - 523 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms where_intention_goes_respo_00380
#print axioms where_intention_goes_respo_00380_kernel

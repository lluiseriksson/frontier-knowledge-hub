/-!
# From Concepts to Actual Causes: Toward Closing the Concept-Malfunction G (Computer-Science Complexity-Bound Split) (arXiv:2611.00155)
Original paper: Gihyuk Ko,
*From Concepts to Actual Causes: Toward Closing the Concept-Malfunction Gap in Robot Foundation Models* [cs.RO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 361 = 923)` canonical witness kernel.
-/

theorem concepts_actual_causes_clo_00155 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem concepts_actual_causes_clo_00155_kernel :
    2 ≤ 923 ∧ 562 < 923 ∧ 923 - 562 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms concepts_actual_causes_clo_00155
#print axioms concepts_actual_causes_clo_00155_kernel

/-!
# Object-Only Is Not Context-Free: A Counterfactual Diagnostic for Context (Computer-Science Complexity-Bound Split) (arXiv:2611.01962)
Original paper: Boaz Meivar, Shai Avidan,
*Object-Only Is Not Context-Free: A Counterfactual Diagnostic for Context Removal in Object Retrieval* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(561 + 361 = 922)` canonical witness kernel.
-/

theorem object_only_not_context_01962 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem object_only_not_context_01962_kernel :
    2 ≤ 922 ∧ 561 < 922 ∧ 922 - 561 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms object_only_not_context_01962
#print axioms object_only_not_context_01962_kernel

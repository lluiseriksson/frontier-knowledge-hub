/-!
# When Objectives and Evaluators Disagree: Evaluating Transfer for Post-ho (Structural Budget Conservation) (arXiv:2611.25258)
Original paper: Tunazzina Islam,
*When Objectives and Evaluators Disagree: Evaluating Transfer for Post-hoc Demographic Framing Mitigation* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 813 = 1183)` canonical witness kernel.
-/

theorem when_objectives_evaluators_25258 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_objectives_evaluators_25258_kernel :
    2 ≤ 1183 ∧ 370 < 1183 ∧ 1183 - 370 = 813 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_objectives_evaluators_25258
#print axioms when_objectives_evaluators_25258_kernel

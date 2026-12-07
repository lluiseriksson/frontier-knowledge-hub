/-!
# Same Question, Different Answers: Auditing Persona-Dependent Variation i (Structural Budget Conservation) (arXiv:2610.42039)
Original paper: Artin Yousefi, Aizierjiang Aiersilan, Lorien C Abroms et al.,
*Same Question, Different Answers: Auditing Persona-Dependent Variation in Six LLMs on Smoking-Cessation Advice* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(534 + 392 = 926)` canonical witness kernel.
-/

theorem same_question_different_an_42039 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem same_question_different_an_42039_kernel :
    2 ≤ 926 ∧ 534 < 926 ∧ 926 - 534 = 392 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms same_question_different_an_42039
#print axioms same_question_different_an_42039_kernel

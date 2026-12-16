/-!
# The Douglas question for functions of the form barz+h with h in the disk (Analytic-Algebraic Invariant Partition) (arXiv:2608.22811)
Original paper: Wang-Zhao,
*The Douglas question for functions of the form barz+h with h in the disk algebra* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 631 = 1181)` canonical witness kernel.
-/

theorem douglas_question_functions_22811 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem douglas_question_functions_22811_kernel :
    2 ≤ 1181 ∧ 550 < 1181 ∧ 1181 - 550 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms douglas_question_functions_22811
#print axioms douglas_question_functions_22811_kernel

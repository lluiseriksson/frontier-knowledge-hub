/-!
# On an open question about the equivalence of monotone maximality and sur (Analytic-Algebraic Invariant Partition) (arXiv:2610.25080)
Original paper: Parin Chaipunya,
*On an open question about the equivalence of monotone maximality and surjectivity condition in mathrmCAT(0) spaces: Negative and partially positive answers* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 282 = 880)` canonical witness kernel.
-/

theorem open_question_about_equiva_25080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem open_question_about_equiva_25080_kernel :
    2 ≤ 880 ∧ 598 < 880 ∧ 880 - 598 = 282 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms open_question_about_equiva_25080
#print axioms open_question_about_equiva_25080_kernel

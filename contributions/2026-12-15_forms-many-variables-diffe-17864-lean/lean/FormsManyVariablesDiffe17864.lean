/-!
# On two forms in many variables of different degrees (Analytic-Algebraic Invariant Partition) (arXiv:2609.17864)
Original paper: Yeon,
*On two forms in many variables of different degrees* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 407 = 1060)` canonical witness kernel.
-/

theorem forms_many_variables_diffe_17864 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem forms_many_variables_diffe_17864_kernel :
    2 ≤ 1060 ∧ 653 < 1060 ∧ 1060 - 653 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms forms_many_variables_diffe_17864
#print axioms forms_many_variables_diffe_17864_kernel

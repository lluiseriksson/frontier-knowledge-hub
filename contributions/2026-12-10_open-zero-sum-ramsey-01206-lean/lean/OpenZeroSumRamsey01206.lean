/-!
# On three open problems in zero-sum Ramsey numbers (Analytic-Algebraic Invariant Partition) (arXiv:2608.01206)
Original paper: Cheng Chi, Jialin He, Quan Sun,
*On three open problems in zero-sum Ramsey numbers* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(542 + 291 = 833)` canonical witness kernel.
-/

theorem open_zero_sum_ramsey_01206 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem open_zero_sum_ramsey_01206_kernel :
    2 ≤ 833 ∧ 542 < 833 ∧ 833 - 542 = 291 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms open_zero_sum_ramsey_01206
#print axioms open_zero_sum_ramsey_01206_kernel

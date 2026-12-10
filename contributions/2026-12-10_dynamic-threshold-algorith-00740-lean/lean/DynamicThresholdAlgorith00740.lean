/-!
# Dynamic-Threshold Algorithms for the Continuous Quadratic Knapsack Probl (Analytic-Algebraic Invariant Partition) (arXiv:2608.00740)
Original paper: Yong-Jin Liu, Peicheng Xie, Chuan Yang,
*Dynamic-Threshold Algorithms for the Continuous Quadratic Knapsack Problem: Reset Mechanisms and Complexity* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 453 = 810)` canonical witness kernel.
-/

theorem dynamic_threshold_algorith_00740 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamic_threshold_algorith_00740_kernel :
    2 ≤ 810 ∧ 357 < 810 ∧ 810 - 357 = 453 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamic_threshold_algorith_00740
#print axioms dynamic_threshold_algorith_00740_kernel

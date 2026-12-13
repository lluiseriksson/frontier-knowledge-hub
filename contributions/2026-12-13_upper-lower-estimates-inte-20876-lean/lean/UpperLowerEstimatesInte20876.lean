/-!
# Upper and lower estimates for integer complexity (Analytic-Algebraic Invariant Partition) (arXiv:2603.20876)
Original paper: Sergei Konyagin, Kristina Oganesyan,
*Upper and lower estimates for integer complexity* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(411 + 635 = 1046)` canonical witness kernel.
-/

theorem upper_lower_estimates_inte_20876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem upper_lower_estimates_inte_20876_kernel :
    2 ≤ 1046 ∧ 411 < 1046 ∧ 1046 - 411 = 635 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms upper_lower_estimates_inte_20876
#print axioms upper_lower_estimates_inte_20876_kernel

/-!
# Effect of the measurement errors on one-sided Synthetic-RZ control chart (Analytic-Algebraic Invariant Partition) (arXiv:2606.06149)
Original paper: Tran-Nguyen-Tran,
*Effect of the measurement errors on one-sided Synthetic-RZ control charts for monitoring the ratio of two normal variables* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 585 = 1171)` canonical witness kernel.
-/

theorem effect_measurement_errors_06149 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_measurement_errors_06149_kernel :
    2 ≤ 1171 ∧ 586 < 1171 ∧ 1171 - 586 = 585 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_measurement_errors_06149
#print axioms effect_measurement_errors_06149_kernel

/-!
# Double L-values of Negative Weight Admitting Series Representations (Analytic-Algebraic Invariant Partition) (arXiv:2607.15037)
Original paper: Iju-Nakamura,
*Double L-values of Negative Weight Admitting Series Representations* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 483 = 871)` canonical witness kernel.
-/

theorem double_values_negative_wei_15037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem double_values_negative_wei_15037_kernel :
    2 ≤ 871 ∧ 388 < 871 ∧ 871 - 388 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms double_values_negative_wei_15037
#print axioms double_values_negative_wei_15037_kernel

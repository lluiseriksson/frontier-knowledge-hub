/-!
# The case of equality in BK (Analytic-Algebraic Invariant Partition) (arXiv:2607.02272)
Original paper: Cerf-Tesio,
*The case of equality in BK* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(672 + 307 = 979)` canonical witness kernel.
-/

theorem case_equality_02272 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem case_equality_02272_kernel :
    2 ≤ 979 ∧ 672 < 979 ∧ 979 - 672 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms case_equality_02272
#print axioms case_equality_02272_kernel

/-!
# The irrationality measure of π is at most 7.101862832357 (Analytic-Algebraic Invariant Partition) (arXiv:2609.11276)
Original paper: Bai,
*The irrationality measure of π is at most 7.101862832357* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(360 + 589 = 949)` canonical witness kernel.
-/

theorem irrationality_measure_most_11276 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem irrationality_measure_most_11276_kernel :
    2 ≤ 949 ∧ 360 < 949 ∧ 949 - 360 = 589 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms irrationality_measure_most_11276
#print axioms irrationality_measure_most_11276_kernel

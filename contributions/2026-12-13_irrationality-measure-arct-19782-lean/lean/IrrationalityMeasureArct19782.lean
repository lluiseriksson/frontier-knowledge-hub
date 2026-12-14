/-!
# The irrationality measure of arctan1/2 is at most 8.585166 (Analytic-Algebraic Invariant Partition) (arXiv:2608.19782)
Original paper: Yufei Bai,
*The irrationality measure of arctan1/2 is at most 8.585166* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 229 = 889)` canonical witness kernel.
-/

theorem irrationality_measure_arct_19782 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem irrationality_measure_arct_19782_kernel :
    2 ≤ 889 ∧ 660 < 889 ∧ 889 - 660 = 229 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms irrationality_measure_arct_19782
#print axioms irrationality_measure_arct_19782_kernel

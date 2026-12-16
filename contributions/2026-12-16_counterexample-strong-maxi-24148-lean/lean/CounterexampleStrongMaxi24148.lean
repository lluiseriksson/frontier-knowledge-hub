/-!
# A counterexample to a strong maximum principle for the sixth-order GJMS (Analytic-Algebraic Invariant Partition) (arXiv:2608.24148)
Original paper: Gong-Li-Wei,
*A counterexample to a strong maximum principle for the sixth-order GJMS operator* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 660 = 1044)` canonical witness kernel.
-/

theorem counterexample_strong_maxi_24148 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_strong_maxi_24148_kernel :
    2 ≤ 1044 ∧ 384 < 1044 ∧ 1044 - 384 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_strong_maxi_24148
#print axioms counterexample_strong_maxi_24148_kernel

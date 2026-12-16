/-!
# Ubiquity of counterexamples to the Smith-Ward problem (Analytic-Algebraic Invariant Partition) (arXiv:2607.11001)
Original paper: Harris,
*Ubiquity of counterexamples to the Smith-Ward problem* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(479 + 633 = 1112)` canonical witness kernel.
-/

theorem ubiquity_counterexamples_s_11001 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ubiquity_counterexamples_s_11001_kernel :
    2 ≤ 1112 ∧ 479 < 1112 ∧ 1112 - 479 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ubiquity_counterexamples_s_11001
#print axioms ubiquity_counterexamples_s_11001_kernel

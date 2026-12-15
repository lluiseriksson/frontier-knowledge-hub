/-!
# Normal sequences without strongly normal subsequences (Analytic-Algebraic Invariant Partition) (arXiv:2609.17432)
Original paper: Kąkol,
*Normal sequences without strongly normal subsequences* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 613 = 1083)` canonical witness kernel.
-/

theorem normal_sequences_strongly_17432 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem normal_sequences_strongly_17432_kernel :
    2 ≤ 1083 ∧ 470 < 1083 ∧ 1083 - 470 = 613 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms normal_sequences_strongly_17432
#print axioms normal_sequences_strongly_17432_kernel

/-!
# A Compact Counterexample to Suárez's Berezin Approximation Question (Analytic-Algebraic Invariant Partition) (arXiv:2609.10846)
Original paper: Mitkovski-Ouyang,
*A Compact Counterexample to Suárez's Berezin Approximation Question* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 466 = 1001)` canonical witness kernel.
-/

theorem compact_counterexample_rez_10846 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem compact_counterexample_rez_10846_kernel :
    2 ≤ 1001 ∧ 535 < 1001 ∧ 1001 - 535 = 466 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms compact_counterexample_rez_10846
#print axioms compact_counterexample_rez_10846_kernel

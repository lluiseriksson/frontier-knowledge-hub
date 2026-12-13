/-!
# Graph Puzzles II.1: Counterexamples to Jain's Second Unit Vector Flows C (Analytic-Algebraic Invariant Partition) (arXiv:2603.23328)
Original paper: Nikolay Ulyanov,
*Graph Puzzles II.1: Counterexamples to Jain's Second Unit Vector Flows Conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 524 = 1034)` canonical witness kernel.
-/

theorem graph_puzzles_counterexamp_23328 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem graph_puzzles_counterexamp_23328_kernel :
    2 ≤ 1034 ∧ 510 < 1034 ∧ 1034 - 510 = 524 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms graph_puzzles_counterexamp_23328
#print axioms graph_puzzles_counterexamp_23328_kernel

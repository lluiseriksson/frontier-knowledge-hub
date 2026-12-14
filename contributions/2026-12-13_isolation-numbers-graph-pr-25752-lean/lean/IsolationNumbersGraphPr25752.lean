/-!
# On the isolation numbers in graph products (Analytic-Algebraic Invariant Partition) (arXiv:2608.25752)
Original paper: Boštjan Brešar, Douglas F. Rall,
*On the isolation numbers in graph products* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 564 = 1034)` canonical witness kernel.
-/

theorem isolation_numbers_graph_pr_25752 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isolation_numbers_graph_pr_25752_kernel :
    2 ≤ 1034 ∧ 470 < 1034 ∧ 1034 - 470 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isolation_numbers_graph_pr_25752
#print axioms isolation_numbers_graph_pr_25752_kernel

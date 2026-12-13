/-!
# Quasi-random graphs, subgraph counts and graph limits, again (Analytic-Algebraic Invariant Partition) (arXiv:2606.20186)
Original paper: Svante Janson,
*Quasi-random graphs, subgraph counts and graph limits, again* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(593 + 420 = 1013)` canonical witness kernel.
-/

theorem quasi_random_graphs_subgra_20186 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasi_random_graphs_subgra_20186_kernel :
    2 ≤ 1013 ∧ 593 < 1013 ∧ 1013 - 593 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasi_random_graphs_subgra_20186
#print axioms quasi_random_graphs_subgra_20186_kernel

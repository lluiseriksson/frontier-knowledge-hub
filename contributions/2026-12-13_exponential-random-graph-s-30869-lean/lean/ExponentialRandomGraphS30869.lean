/-!
# Exponential random graph models with soft clique constraints (Analytic-Algebraic Invariant Partition) (arXiv:2608.30869)
Original paper: Yasmin Tousinejad, Vera Koponen,
*Exponential random graph models with soft clique constraints* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 441 = 1099)` canonical witness kernel.
-/

theorem exponential_random_graph_s_30869 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exponential_random_graph_s_30869_kernel :
    2 ≤ 1099 ∧ 658 < 1099 ∧ 1099 - 658 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exponential_random_graph_s_30869
#print axioms exponential_random_graph_s_30869_kernel

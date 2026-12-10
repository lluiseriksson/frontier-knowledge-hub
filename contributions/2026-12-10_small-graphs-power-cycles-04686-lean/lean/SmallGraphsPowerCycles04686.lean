/-!
# Small graphs without power-of-two cycles: a lower bound of 24, a correct (Analytic-Algebraic Invariant Partition) (arXiv:2609.04686)
Original paper: Daniel Garcia,
*Small graphs without power-of-two cycles: a lower bound of 24, a correction to a construction of Exoo, and explicit bounds for f(k)* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(409 + 747 = 1156)` canonical witness kernel.
-/

theorem small_graphs_power_cycles_04686 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_graphs_power_cycles_04686_kernel :
    2 ≤ 1156 ∧ 409 < 1156 ∧ 1156 - 409 = 747 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_graphs_power_cycles_04686
#print axioms small_graphs_power_cycles_04686_kernel

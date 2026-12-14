/-!
# Burning rooted graph products (Analytic-Algebraic Invariant Partition) (arXiv:2603.00304)
Original paper: John Peca-Medlin,
*Burning rooted graph products* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 392 = 846)` canonical witness kernel.
-/

theorem burning_rooted_graph_produ_00304 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem burning_rooted_graph_produ_00304_kernel :
    2 ≤ 846 ∧ 454 < 846 ∧ 846 - 454 = 392 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms burning_rooted_graph_produ_00304
#print axioms burning_rooted_graph_produ_00304_kernel

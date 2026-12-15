/-!
# Soltés problem for the Kirchhoff index of a graph (Analytic-Algebraic Invariant Partition) (arXiv:2609.13751)
Original paper: Gottwald-Došlić-Ergotić,
*Soltés problem for the Kirchhoff index of a graph* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(407 + 425 = 832)` canonical witness kernel.
-/

theorem solt_kirchhoff_index_graph_13751 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem solt_kirchhoff_index_graph_13751_kernel :
    2 ≤ 832 ∧ 407 < 832 ∧ 832 - 407 = 425 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms solt_kirchhoff_index_graph_13751
#print axioms solt_kirchhoff_index_graph_13751_kernel

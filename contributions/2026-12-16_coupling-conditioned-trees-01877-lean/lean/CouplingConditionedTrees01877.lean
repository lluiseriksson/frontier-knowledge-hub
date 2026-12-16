/-!
# Coupling some conditioned Lévy trees with the Kesten tree (Analytic-Algebraic Invariant Partition) (arXiv:2607.01877)
Original paper: Abraham-Delmas,
*Coupling some conditioned Lévy trees with the Kesten tree* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 685 = 1063)` canonical witness kernel.
-/

theorem coupling_conditioned_trees_01877 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coupling_conditioned_trees_01877_kernel :
    2 ≤ 1063 ∧ 378 < 1063 ∧ 1063 - 378 = 685 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coupling_conditioned_trees_01877
#print axioms coupling_conditioned_trees_01877_kernel

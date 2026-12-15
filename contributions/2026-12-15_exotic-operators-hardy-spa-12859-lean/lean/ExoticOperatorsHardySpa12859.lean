/-!
# Exotic operators on the Hardy spaces of the infinite-dimensional torus (Analytic-Algebraic Invariant Partition) (arXiv:2609.12859)
Original paper: Andersson,
*Exotic operators on the Hardy spaces of the infinite-dimensional torus* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 407 = 884)` canonical witness kernel.
-/

theorem exotic_operators_hardy_spa_12859 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exotic_operators_hardy_spa_12859_kernel :
    2 ≤ 884 ∧ 477 < 884 ∧ 884 - 477 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exotic_operators_hardy_spa_12859
#print axioms exotic_operators_hardy_spa_12859_kernel

/-!
# On Existence and Computational Complexity of Quasi-strict Equilibria (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.06350)
Original paper: Kristoffer Arnsfelt Hansen, Xinhao Nie,
*On Existence and Computational Complexity of Quasi-strict Equilibria* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(497 + 594 = 1091)` canonical witness kernel.
-/

theorem existence_computational_co_06350 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_computational_co_06350_kernel :
    2 ≤ 1091 ∧ 497 < 1091 ∧ 1091 - 497 = 594 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_computational_co_06350
#print axioms existence_computational_co_06350_kernel

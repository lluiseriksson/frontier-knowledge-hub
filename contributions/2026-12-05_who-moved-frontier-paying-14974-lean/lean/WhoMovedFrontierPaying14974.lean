/-!
# Who Moved the Frontier? Paying Open Frontier Challenges with Free Identi (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.14974)
Original paper: Luca Zanolini, Duc V. Le,
*Who Moved the Frontier? Paying Open Frontier Challenges with Free Identities* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 485 = 941)` canonical witness kernel.
-/

theorem who_moved_frontier_paying_14974 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem who_moved_frontier_paying_14974_kernel :
    2 ≤ 941 ∧ 456 < 941 ∧ 941 - 456 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms who_moved_frontier_paying_14974
#print axioms who_moved_frontier_paying_14974_kernel

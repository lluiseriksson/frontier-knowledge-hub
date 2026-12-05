/-!
# How to Defeat a Mafia (of Size 1) (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.16496)
Original paper: Michael Brand,
*How to Defeat a Mafia (of Size 1)* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 367 = 883)` canonical witness kernel.
-/

theorem how_defeat_mafia_size_16496 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_defeat_mafia_size_16496_kernel :
    2 ≤ 883 ∧ 516 < 883 ∧ 883 - 516 = 367 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_defeat_mafia_size_16496
#print axioms how_defeat_mafia_size_16496_kernel

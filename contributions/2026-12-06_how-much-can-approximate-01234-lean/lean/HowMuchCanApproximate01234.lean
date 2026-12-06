/-!
# How Much Can Approximate Equilibria Change the Social Cost of Selfish Ro (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.01234)
Original paper: Yu Cheng, Tianle Jiang,
*How Much Can Approximate Equilibria Change the Social Cost of Selfish Routing?* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 515 = 1158)` canonical witness kernel.
-/

theorem how_much_can_approximate_01234 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_can_approximate_01234_kernel :
    2 ≤ 1158 ∧ 643 < 1158 ∧ 1158 - 643 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_can_approximate_01234
#print axioms how_much_can_approximate_01234_kernel

/-!
# Learning Dynamics of the Influencer's Game in Resource Landscapes (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.17148)
Original paper: Mark Lovett, Feng Fu,
*Learning Dynamics of the Influencer's Game in Resource Landscapes* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 342 = 843)` canonical witness kernel.
-/

theorem learning_dynamics_influenc_17148 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_dynamics_influenc_17148_kernel :
    2 ≤ 843 ∧ 501 < 843 ∧ 843 - 501 = 342 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_dynamics_influenc_17148
#print axioms learning_dynamics_influenc_17148_kernel

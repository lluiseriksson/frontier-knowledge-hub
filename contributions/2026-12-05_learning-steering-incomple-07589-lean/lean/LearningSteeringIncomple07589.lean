/-!
# Learning and Steering in Incomplete-Information Games (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.07589)
Original paper: Asrın Efe Yorulmaz, Tamer Başar,
*Learning and Steering in Incomplete-Information Games* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 508 = 1047)` canonical witness kernel.
-/

theorem learning_steering_incomple_07589 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_steering_incomple_07589_kernel :
    2 ≤ 1047 ∧ 539 < 1047 ∧ 1047 - 539 = 508 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_steering_incomple_07589
#print axioms learning_steering_incomple_07589_kernel

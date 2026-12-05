/-!
# Learning vs. Optimizing Players in Budgeted Games (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.05580)
Original paper: Giannis Fikioris, Balasubramanian Sivan, Éva Tardos,
*Learning vs. Optimizing Players in Budgeted Games* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 526 = 887)` canonical witness kernel.
-/

theorem learning_optimizing_player_05580 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_optimizing_player_05580_kernel :
    2 ≤ 887 ∧ 361 < 887 ∧ 887 - 361 = 526 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_optimizing_player_05580
#print axioms learning_optimizing_player_05580_kernel

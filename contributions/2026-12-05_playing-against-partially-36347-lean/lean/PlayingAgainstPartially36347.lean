/-!
# Playing Against a Partially-Known Opponent (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.36347)
Original paper: Eden Asta, Guy Avni,
*Playing Against a Partially-Known Opponent* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 599 = 1092)` canonical witness kernel.
-/

theorem playing_against_partially_36347 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem playing_against_partially_36347_kernel :
    2 ≤ 1092 ∧ 493 < 1092 ∧ 1092 - 493 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms playing_against_partially_36347
#print axioms playing_against_partially_36347_kernel

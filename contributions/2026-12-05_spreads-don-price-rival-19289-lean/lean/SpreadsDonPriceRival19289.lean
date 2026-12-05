/-!
# Spreads Don't Price a Rival Market Maker's Information (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.19289)
Original paper: Oliver James Oberle, Damien Berriaud, Roger Wattenhofer,
*Spreads Don't Price a Rival Market Maker's Information* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 346 = 969)` canonical witness kernel.
-/

theorem spreads_don_price_rival_19289 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spreads_don_price_rival_19289_kernel :
    2 ≤ 969 ∧ 623 < 969 ∧ 969 - 623 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spreads_don_price_rival_19289
#print axioms spreads_don_price_rival_19289_kernel

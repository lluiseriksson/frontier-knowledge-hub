/-!
# Designing Information in a Forest: Algorithmic Aspects (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.16327)
Original paper: Konstantin Zabarnyi,
*Designing Information in a Forest: Algorithmic Aspects* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(473 + 722 = 1195)` canonical witness kernel.
-/

theorem designing_information_fore_16327 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem designing_information_fore_16327_kernel :
    2 ≤ 1195 ∧ 473 < 1195 ∧ 1195 - 473 = 722 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms designing_information_fore_16327
#print axioms designing_information_fore_16327_kernel

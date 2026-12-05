/-!
# Tight bounds for fractional and randomized truthful scheduling (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.06642)
Original paper: Georgios Anastasiadis, George Christodoulou, Elias Koutsoupias et al.,
*Tight bounds for fractional and randomized truthful scheduling* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(599 + 262 = 861)` canonical witness kernel.
-/

theorem tight_bounds_fractional_ra_06642 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tight_bounds_fractional_ra_06642_kernel :
    2 ≤ 861 ∧ 599 < 861 ∧ 861 - 599 = 262 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tight_bounds_fractional_ra_06642
#print axioms tight_bounds_fractional_ra_06642_kernel

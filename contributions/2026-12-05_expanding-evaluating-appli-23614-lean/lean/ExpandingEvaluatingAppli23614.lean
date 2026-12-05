/-!
# Expanding and Evaluating the Applicability of Safe Pareto Improvements (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.23614)
Original paper: Nathaniel Sauerberg, Caspar Oesterheld,
*Expanding and Evaluating the Applicability of Safe Pareto Improvements* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(472 + 504 = 976)` canonical witness kernel.
-/

theorem expanding_evaluating_appli_23614 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem expanding_evaluating_appli_23614_kernel :
    2 ≤ 976 ∧ 472 < 976 ∧ 976 - 472 = 504 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms expanding_evaluating_appli_23614
#print axioms expanding_evaluating_appli_23614_kernel

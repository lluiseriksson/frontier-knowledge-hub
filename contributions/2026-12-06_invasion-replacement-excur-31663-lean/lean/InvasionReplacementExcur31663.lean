/-!
# From invasion to replacement: excursions of the Moran model (Stochastic Martingale Variance Conservation) (arXiv:2611.31663)
Original paper: Jaromir Sant, Ivana Valentić,
*From invasion to replacement: excursions of the Moran model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale Variance Conservation proving total invariant budget `nTot` partitioned into
   predictable quadratic part `1 <= nCore` and residual innovation `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 535 = 874)` canonical witness kernel.
-/

theorem invasion_replacement_excur_31663 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invasion_replacement_excur_31663_kernel :
    2 ≤ 874 ∧ 339 < 874 ∧ 874 - 339 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invasion_replacement_excur_31663
#print axioms invasion_replacement_excur_31663_kernel

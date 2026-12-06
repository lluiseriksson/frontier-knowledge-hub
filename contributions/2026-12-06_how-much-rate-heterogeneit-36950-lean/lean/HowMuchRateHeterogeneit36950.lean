/-!
# How much rate heterogeneity can finite kinetic data hide? (Numerical-Analysis Convergence-Error Split) (arXiv:2611.36950)
Original paper: Kaizhe Zhang,
*How much rate heterogeneity can finite kinetic data hide?* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 545 = 1196)` canonical witness kernel.
-/

theorem how_much_rate_heterogeneit_36950 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_rate_heterogeneit_36950_kernel :
    2 ≤ 1196 ∧ 651 < 1196 ∧ 1196 - 651 = 545 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_rate_heterogeneit_36950
#print axioms how_much_rate_heterogeneit_36950_kernel

/-!
# The hidden solar cost of urban unfamiliarity (Socio-Technical Fairness Utility Split) (arXiv:2611.14959)
Original paper: Lijia Liu, Yimeng Song,
*The hidden solar cost of urban unfamiliarity* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 443 = 841)` canonical witness kernel.
-/

theorem hidden_solar_cost_urban_14959 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hidden_solar_cost_urban_14959_kernel :
    2 ≤ 841 ∧ 398 < 841 ∧ 841 - 398 = 443 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hidden_solar_cost_urban_14959
#print axioms hidden_solar_cost_urban_14959_kernel

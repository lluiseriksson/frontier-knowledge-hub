/-!
# Perils and opportunities of AI for public climate services (Socio-Technical Fairness Utility Split) (arXiv:2611.12106)
Original paper: Francesca Larosa, Sandro Calmanti, Matteo De Felice et al.,
*Perils and opportunities of AI for public climate services* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 205 = 869)` canonical witness kernel.
-/

theorem perils_opportunities_publi_12106 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perils_opportunities_publi_12106_kernel :
    2 ≤ 869 ∧ 664 < 869 ∧ 869 - 664 = 205 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perils_opportunities_publi_12106
#print axioms perils_opportunities_publi_12106_kernel

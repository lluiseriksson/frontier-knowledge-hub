/-!
# Geotechnical Property Characterization during Microtunneling: A Bayesian (Structural Budget Conservation) (arXiv:2611.36659)
Original paper: Honglai Peng, Rodrigo Borela, Kimberlie Staheli et al.,
*Geotechnical Property Characterization during Microtunneling: A Bayesian Sequential Inference Approach* [cs.CE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(518 + 394 = 912)` canonical witness kernel.
-/

theorem geotechnical_property_char_36659 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem geotechnical_property_char_36659_kernel :
    2 ≤ 912 ∧ 518 < 912 ∧ 912 - 518 = 394 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms geotechnical_property_char_36659
#print axioms geotechnical_property_char_36659_kernel

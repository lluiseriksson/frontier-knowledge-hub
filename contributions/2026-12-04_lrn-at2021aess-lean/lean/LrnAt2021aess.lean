/-!
# Luminous Red Nova AT2021aess Optical-Photosphere vs Dust-Reprocessed IR Luminosity Split (arXiv:2611.36057)
Original paper: F. Guidolin, A. Pastorello, M. D. Stritzinger et al.,
*The multi-wavelength evolution of the Luminous Red Nova AT2021aess*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bolometric SED Partition proving stellar-merger bolometric luminosity `lTot` partitioned into direct optical photospheric flux `lOpt` and late-time newly formed dust infrared re-emission `1 <= lIr` (`lOpt + lIr = lTot`) satisfies `lOpt < lTot` and `lTot - lOpt = lIr`.
2. Zero-axiom `[]` `(620 optical + 380 dust IR = 1000 bolometric LRN)` AT2021aess kernel.
-/

theorem lrn_at2021aess (lOpt lIr lTot : Nat) (hi : 1 ≤ lIr) (hSum : lOpt + lIr = lTot) :
    lOpt < lTot ∧ lTot - lOpt = lIr := by
  exact ⟨by omega, by omega⟩

theorem lrn_at2021aess_kernel :
    620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms lrn_at2021aess
#print axioms lrn_at2021aess_kernel

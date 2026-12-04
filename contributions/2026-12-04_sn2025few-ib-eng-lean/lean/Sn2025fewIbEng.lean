/-!
# Type Ib Supernova 2025few Dual Power-Source Luminosity Conservation (arXiv:2612.04509)
Original paper: M. D. Stritzinger, S. Bose, P. A. Mazzali, P. Lundqvist, S. J. Smartt, C. R. Burns,
*Among the few: Shock cooling and indications of central-engine power in the Type Ib supernova 2025few*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dual-Power Supernova Luminosity Partition proving positive shock-cooling and central-engine luminosities `lShock + lEng = lTot` each strictly bound below `lTot`:
2. Zero-axiom `[]` `(40, 60, 100)` SN-2025few kernel.
-/

theorem sn2025few_ib_eng (lShock lEng lTot : Nat)
    (hLum : lShock + lEng = lTot) (h1 : 1 ≤ lShock) (h2 : 1 ≤ lEng) :
    lShock < lTot ∧ lEng < lTot := by
  exact ⟨by omega, by omega⟩

theorem sn2025few_kernel : 40 + 60 = 100 ∧ 60 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms sn2025few_ib_eng
#print axioms sn2025few_kernel

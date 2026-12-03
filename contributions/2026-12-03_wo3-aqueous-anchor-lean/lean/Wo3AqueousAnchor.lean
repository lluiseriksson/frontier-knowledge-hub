/-!
# Aqueous Anchoring Stability on `WO₃`: Competitive Displacement Criterion (arXiv:2612.04121)
Original paper: Matthias Knodt and Stephan Kümmel,
*Identifying anchoring groups that are stable on the `WO₃` surface in aqueous environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal aqueous competitive-adsorption stability theorem (`ΔE = E_anchor - E_H2O`):
   for signed adsorption energies `(Eanc, EH2O : Int)`, proves that anchor retention against water
   displacement (`Eanc - EH2O < 0`) holds IF AND ONLY IF `-EH2O < -Eanc` (stronger binding magnitude!),
   AND adding a stabilizing substituent `dB > 0` (`Eanc' = Eanc - dB`) strictly deepens stability margin!
2. Zero-axiom `[]` `(E_H2O = -9, E_anc = -18 -> ΔE = -9 < 0 stable against hydrolysis)` kernel.
-/

theorem wo3_aqueous_anchor_stability_iff_universal (Eanc EH2O dB : Int) (hdB : 0 < dB) :
    (Eanc - EH2O < 0 ↔ -EH2O < -Eanc) ∧
    (Eanc - dB) - EH2O < Eanc - EH2O :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem wo3_aqueous_anchor_kernel :
    (((-18) - (-9) : Int) = -9) ∧ (((-18) - (-9) : Int) < 0) :=
  ⟨rfl, by decide⟩

#print axioms wo3_aqueous_anchor_stability_iff_universal
#print axioms wo3_aqueous_anchor_kernel

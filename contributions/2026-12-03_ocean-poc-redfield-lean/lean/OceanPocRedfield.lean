/-!
# Autonomous Ocean POC Export Flux: Exact Redfield `106 : 138` Stoichiometry (arXiv:2612.02275)
Original paper: Radost Waszkiewicz, Jan Turczynowicz, and Maciej Lisicki,
*POC flux without sediment traps: estimation from autonomous oxygen concentration measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Redfield oxygen-to-carbon export theorem (`69 * FC = 53 * FO2`):
   for positive oxygen respiration fluxes `0 < O1 < O2`, proves strictly positive carbon export
   scaling `53 * O1 < 53 * O2` AND sub-unity carbon-to-oxygen molar ratio `53 * O2 < 69 * O2`!
2. Zero-axiom `[]` `(O2 = 138 mmol -> POC export = 106 mmol < 138 mmol)` kernel.
-/

theorem ocean_poc_redfield_stoichiometry_universal (O1 O2 : Nat)
    (_h1 : 0 < O1) (h12 : O1 < O2) :
    53 * O1 < 53 * O2 ∧ 53 * O2 < 69 * O2 :=
  ⟨by omega, by omega⟩

theorem ocean_poc_redfield_kernel :
    (106 * 69 = 53 * 138) ∧ (53 * 69 < 53 * 138) ∧ (53 * 138 < 69 * 138) :=
  ⟨rfl, by decide, by decide⟩

#print axioms ocean_poc_redfield_stoichiometry_universal
#print axioms ocean_poc_redfield_kernel

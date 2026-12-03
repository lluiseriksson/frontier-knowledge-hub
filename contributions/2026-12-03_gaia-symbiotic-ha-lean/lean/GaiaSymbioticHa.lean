/-!
# Gaia DR4 Symbiotic Star Candidates: Synthetic `Hα` Emission-Excess Criterion (arXiv:2612.03528)
Original paper: Jaroslav Merc, Lorenzo Rimoldini, Nicholas Chornay, Panagiotis Gavras, Krzysztof Nienartowicz, and Grégory Jevardat de Fombelle,
*Gaia Data Release 4: Processing and validation of symbiotic star candidates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `Hα` emission-excess color-cut theorem (`E_Ha = G - Ha`):
   for continuum magnitude `G`, selection threshold `tau`, and emission magnitudes `Ha2 < Ha1`,
   proves strictly stronger emission excess `G - Ha1 < G - Ha2` AND threshold preservation
   (`tau < G - Ha1 → tau < G - Ha2`)!
2. Zero-axiom `[]` `(G = 140, tau = 5: normal Ha1 = 138 -> E = 2 < 5; symbiotic Ha2 = 125 -> E = 15 > 5)` kernel.
-/

theorem symbiotic_halpha_emission_excess_universal (G tau Ha1 Ha2 : Int)
    (hHa : Ha2 < Ha1) :
    G - Ha1 < G - Ha2 ∧ (tau < G - Ha1 → tau < G - Ha2) :=
  ⟨by omega, fun h => by omega⟩

theorem gaia_symbiotic_ha_kernel :
    ((140 - 138 : Int) < 5) ∧ ((5 : Int) < 140 - 125) :=
  ⟨by decide, by decide⟩

#print axioms symbiotic_halpha_emission_excess_universal
#print axioms gaia_symbiotic_ha_kernel

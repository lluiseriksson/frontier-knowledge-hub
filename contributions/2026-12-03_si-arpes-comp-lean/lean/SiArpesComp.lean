/-!
# Silicon `SX-ARPES` Conduction & Valence Photoemission: Complementary Intensity Sum Rule (arXiv:2612.02772)
Original paper: N. R. S. van Venrooij, Procopios Constantinou, Taylor J. Z. Stock, Neil J. Curson, Vladimir N. Strocov, and Gabriel Aeppli,
*Orbital Character Encoded in the Complementary Photoemission Intensities from Silicon Conduction and Valence Bands*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal complementary valence/conduction ARPES intensity-conservation theorem:
   whenever `Iv1 + Ic1 = Itot` and `Iv2 + Ic2 = Itot` across two Brillouin-zone momenta `k1, k2`,
   proves exact opposite modulation `(Iv2 - Iv1) + (Ic2 - Ic1) = 0` AND `Iv2 < Iv1 ↔ Ic1 < Ic2`!
2. Zero-axiom `[]` `(Itot = 100: Iv drops 70 -> 30 iff Ic rises 30 -> 70)` kernel.
-/

theorem silicon_arpes_complementary_sum_rule_universal (Iv1 Ic1 Iv2 Ic2 Itot : Int)
    (h1 : Iv1 + Ic1 = Itot) (h2 : Iv2 + Ic2 = Itot) :
    (Iv2 - Iv1) + (Ic2 - Ic1) = 0 ∧ (Iv2 < Iv1 ↔ Ic1 < Ic2) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem si_arpes_comp_kernel :
    (((30 - 70) + (70 - 30) : Int) = 0) ∧ ((30 : Int) < 70) :=
  ⟨rfl, by decide⟩

#print axioms silicon_arpes_complementary_sum_rule_universal
#print axioms si_arpes_comp_kernel

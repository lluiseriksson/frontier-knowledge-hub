/-!
# Asia-Pacific Community Microgrids: Diesel-Displacement CO₂ Abatement Law (arXiv:2612.03162)
Original paper: Moslem Uddin, Huadong Mo, and Daoyi Dong,
*Costs and climate impacts of community microgrids across Asia and the Pacific*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal microgrid diesel-displacement abatement theorem (`E > 0`, `emg < ed`):
   proves strict total emission reduction `emg * E < ed * E` AND exact avoided CO₂ tonnage
   `ed * E - emg * E = (ed - emg) * E`!
2. Zero-axiom `[]` `(E = 1000 MWh: microgrid 120 vs diesel 850 -> 730,000 units CO₂ abated)` kernel.
-/

theorem microgrid_diesel_abatement_universal (E emg ed : Nat)
    (hE : 0 < E) (hclean : emg < ed) :
    emg * E < ed * E ∧ ed * E - emg * E = (ed - emg) * E :=
  ⟨Nat.mul_lt_mul_of_pos_right hclean hE, (Nat.mul_sub_right_distrib ed emg E).symm⟩

theorem microgrid_co2_kernel :
    (120 * 1000 < 850 * 1000) ∧ (850 * 1000 - 120 * 1000 = (850 - 120) * 1000) :=
  ⟨by decide, rfl⟩

#print axioms microgrid_diesel_abatement_universal
#print axioms microgrid_co2_kernel

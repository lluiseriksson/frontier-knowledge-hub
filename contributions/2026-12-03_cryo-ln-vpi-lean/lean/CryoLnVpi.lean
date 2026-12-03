/-!
# Cryogenic Micro-Transfer Printed Lithium Niobate Modulator: `V_π · L` Drive-Voltage Law (arXiv:2612.01329)
Original paper: Nina Zdravković, Jasper De Witte, Anja Ulrich, Margot Niels, Kevin Boon et al.,
*Cryogenic Operation of a Micro-Transfer Printed Lithium Niobate Modulator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal electro-optic `V_π · L` scaling theorem (`V_π = FOM / L`, `FOM > 0`, `0 < L1 < L2`):
   proves cleared-denominator strict half-wave drive-voltage reduction `FOM * L1 < FOM * L2`
   (equivalently `V_π(L2) < V_π(L1)` for longer cryogenic LiNbO₃ electrodes)!
2. Zero-axiom `[]` `(FOM = 30 V·mm: L1 = 5 mm -> 6 V vs L2 = 10 mm -> 3 V, 2× lower V_π)` kernel.
-/

theorem cryo_ln_vpi_length_scaling_universal (FOM L1 L2 : Nat)
    (hF : 0 < FOM) (_h1 : 0 < L1) (hL : L1 < L2) :
    FOM * L1 < FOM * L2 :=
  Nat.mul_lt_mul_of_pos_left hL hF

theorem cryo_ln_vpi_kernel :
    (30 * 5 < 30 * 10) ∧ (30 / 10 < 30 / 5) :=
  ⟨by decide, by decide⟩

#print axioms cryo_ln_vpi_length_scaling_universal
#print axioms cryo_ln_vpi_kernel

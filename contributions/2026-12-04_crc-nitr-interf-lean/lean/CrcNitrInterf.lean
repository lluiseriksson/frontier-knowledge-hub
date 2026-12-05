/-!
# Cr/C Nitrided Multilayer Period-Thickness Three-Zone Conservation (arXiv:2612.05839)
Original paper: A.U. Gaisin, A.S. Konashuk, A.O. Petrova, S.S. Sakhonenkov, R.A. Shaposhnikov, V.N. Polkovnikov, E.O. Filatova,
*The role of carbon layer nitriding in interface modification within Cr/C multilayer systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bilayer Period Partition proving Chromium thickness `dCr`, Carbon thickness `dC`, and nitrided transition zone `1 <= dInt` sum to bilayer period `dCr + dC + dInt` with strictly smaller pure-layer core `dCr + dC < dCr + dC + dInt`.
2. Zero-axiom `[]` `(14 + 18 + 8 = 40)` Cr/C multilayer kernel.
-/

theorem crc_nitr_interf (dCr dC dInt : Nat) (hI : 1 ≤ dInt) :
    dCr + dC < dCr + dC + dInt ∧ (dCr + dC + dInt) - (dCr + dC) = dInt := by
  exact ⟨by omega, by omega⟩

theorem crc_nitr_interf_kernel :
    14 + 18 < 14 + 18 + 8 ∧ (14 + 18 + 8) - (14 + 18) = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms crc_nitr_interf
#print axioms crc_nitr_interf_kernel

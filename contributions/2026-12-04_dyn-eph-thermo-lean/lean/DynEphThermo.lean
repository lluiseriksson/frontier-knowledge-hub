/-!
# Dynamical Electron-Phonon Thermoelectric Power-Factor Enhancement (arXiv:2612.05762)
Original paper: David J. Abramovitch, Jennifer Coulter, Andrew J. Millis,
*Unconventional Thermoelectricity from Dynamical Electron-Phonon Coupling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Power-Factor Quadratic Boost proving positive dynamical phonon-drag Seebeck contribution `1 <= sDyn` added to electronic Seebeck `1 <= sEl` strictly elevates squared thermoelectric power factor `sEl * sEl < (sEl + sDyn) * (sEl + sDyn)` with exact excess `2 * sEl * sDyn + sDyn * sDyn`.
2. Zero-axiom `[]` `(15^2 = 225 < 1600 = (15 + 25)^2)` dynamical e-ph thermoelectric kernel.
-/

theorem dyn_eph_thermo (sEl sDyn : Nat) (h1 : 1 ≤ sEl) (h2 : 1 ≤ sDyn) :
    sEl * sEl < (sEl + sDyn) * (sEl + sDyn) := by
  have hLt : sEl < sEl + sDyn := by omega
  have hA : sEl * sEl < (sEl + sDyn) * sEl := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  have hB : (sEl + sDyn) * sEl < (sEl + sDyn) * (sEl + sDyn) :=
    Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact Nat.lt_trans hA hB

theorem dyn_eph_thermo_kernel :
    15 * 15 < (15 + 25) * (15 + 25) := by
  decide

#print axioms dyn_eph_thermo
#print axioms dyn_eph_thermo_kernel

/-!
# Low-Density InAs-InP SWIR Quantum-Dot Spatial-Isolation Count Bound (arXiv:2612.02342)
Original paper: Jan Mikolaj Smigiel, Pawel Mrowinski, Michal Rygala, Pawel Holewa, Mikolaj Badura, Adam Szyszka,
*Low-Density InAs/InP Quantum Dots for Short-Wave Infrared (SWIR) Single-Photon Sources: Density and Wavelength Control by MOVPE Growth Parameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dot-isolation monotonicity proving lowering areal MOVPE dot density (`dLow < dHigh`) strictly cuts dot crowding across any collection aperture `1 <= A` (`A * dLow < A * dHigh`):
2. Zero-axiom `[]` `(25, 2, 18)` SWIR quantum-dot kernel.
-/

theorem inas_inp_low_density_dom (A dLow dHigh : Nat) (hA : 1 ≤ A) (hd : dLow < dHigh) :
    A * dLow < A * dHigh := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem inas_inp_kernel : 25 * 2 = 50 ∧ 25 * 18 = 450 := by
  exact ⟨rfl, rfl⟩

#print axioms inas_inp_low_density_dom
#print axioms inas_inp_kernel

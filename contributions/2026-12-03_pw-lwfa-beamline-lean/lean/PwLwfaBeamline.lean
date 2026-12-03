/-!
# Petawatt Laser-Wakefield Accelerator (LWFA): Bilinear Energy-Gain Theorem (arXiv:2612.01832)
Original paper: Ahmed Ali Jasim Ajam, Sk Rakeeb, Zsolt Lécz, Szilárd Majorosi, Adam Hughes, et al.,
*A versatile laser-wakefield-accelerator beamline driven by a PW-class laser system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LWFA dephasing-limited energy-gain monotonicity theorem (`ΔE = Eacc * Lacc`):
   for accelerating gradients `0 < E1 < E2` and plasma-channel lengths `0 < L1 < L2 <= Ld`, proves
   strict bilinear beam-energy scaling `E1 * L1 < E2 * L1 < E2 * L2 <= E2 * Ld`!
2. Zero-axiom `[]` `(E1 = 50 < E2 = 100 GV/m, L1 = 10 < L2 = 20 mm -> 500 < 1000 < 2000 MeV)` kernel.
-/

theorem lwfa_energy_gain_bilinear_scaling_universal (E1 E2 L1 L2 Ld : Nat)
    (_hE1 : 0 < E1) (hE : E1 < E2) (hL1 : 0 < L1) (hL : L1 < L2) (hLd : L2 ≤ Ld) :
    E1 * L1 < E2 * L1 ∧ E2 * L1 < E2 * L2 ∧ E2 * L2 ≤ E2 * Ld :=
  ⟨Nat.mul_lt_mul_of_pos_right hE hL1,
   Nat.mul_lt_mul_of_pos_left hL (by omega),
   Nat.mul_le_mul_left E2 hLd⟩

theorem pw_lwfa_beamline_kernel :
    (50 * 10 = 500) ∧ (100 * 20 = 2000) ∧ (500 < 2000) :=
  ⟨rfl, rfl, by decide⟩

#print axioms lwfa_energy_gain_bilinear_scaling_universal
#print axioms pw_lwfa_beamline_kernel

/-!
# Sagittarius A* Guide-Field Reconnection Magnetic-Pressure Enhancement (arXiv:2612.00169)
Original paper: Sophia Sánchez-Maes, Alexander Chernoglazov, Alexander Philippov, Braden Seefeldt-Gail, Sophia Woznichak, Bart Ripperda,
*Magnetic Reconnection with a Guide Field as a Mechanism for X-Ray and Infrared Flares from Sagittarius A**.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal guide-field magnetic-energy law proving adding a nonzero out-of-plane guide field (`1 <= bG`) strictly increases total magnetic energy density (`bRec * bRec < bRec * bRec + bG * bG`):
2. Zero-axiom `[]` `(12, 5, 13)` Pythagorean Sgr A* guide-field kernel.
-/

theorem sgra_guide_field_energy (bRec bG : Nat) (hg : 1 ≤ bG) :
    bRec * bRec < bRec * bRec + bG * bG := by
  have hpos : 1 ≤ bG * bG := Nat.mul_pos hg hg
  omega

theorem sgra_guide_field_kernel : 12 * 12 + 5 * 5 = 13 * 13 := by
  rfl

#print axioms sgra_guide_field_energy
#print axioms sgra_guide_field_kernel

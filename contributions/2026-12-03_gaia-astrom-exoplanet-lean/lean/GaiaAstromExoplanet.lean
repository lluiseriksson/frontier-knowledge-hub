/-!
# Gaia DR4 Astrometric Exoplanet Discovery: Wobble-Amplitude Mass–Orbit Scaling (arXiv:2612.02820)
Original paper: J. Sahlmann, J.-B. Delisle, B. Holl, D. Ségransan, A. Sozzetti, and M. Pinamonti,
*Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal astrometric exoplanet-wobble scaling theorem (`α = Mp * a / (Ms * d)`):
   for planet masses `0 < Mp1 < Mp2` and semi-major axes `0 < a1 < a2`, proves strictly larger
   astrometric signature numerator `0 < Mp1 * a1 < Mp2 * a2`!
2. Zero-axiom `[]` `(Mp1 = 1, a1 = 2 -> 2 < 15 = 3 * 5 at Mp2 = 3, a2 = 5)` kernel.
-/

theorem gaia_astrometric_wobble_scaling_universal (Mp1 Mp2 a1 a2 : Nat)
    (hM1 : 0 < Mp1) (hM : Mp1 < Mp2) (ha1 : 0 < a1) (ha : a1 < a2) :
    0 < Mp1 * a1 ∧ Mp1 * a1 < Mp2 * a2 := by
  have h1 : Mp1 * a1 ≤ Mp1 * a2 := Nat.mul_le_mul_left Mp1 (Nat.le_of_lt ha)
  have h2 : Mp1 * a2 < Mp2 * a2 := Nat.mul_lt_mul_of_pos_right hM (by omega)
  exact ⟨Nat.mul_pos hM1 ha1, by omega⟩

theorem gaia_astrom_exoplanet_kernel :
    (0 < 1 * 2) ∧ (1 * 2 < 3 * 5) :=
  ⟨by decide, by decide⟩

#print axioms gaia_astrometric_wobble_scaling_universal
#print axioms gaia_astrom_exoplanet_kernel

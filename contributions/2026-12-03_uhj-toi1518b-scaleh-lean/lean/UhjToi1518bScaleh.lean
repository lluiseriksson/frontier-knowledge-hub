/-!
# Ultra-Hot Jupiter `TOI-1518b` Atmosphere: Dayside Scale-Height Inflation Theorem (arXiv:2612.02757)
Original paper: Emily K. Deibert, Ernst de Mooij, Ray Jayawardhana, Stevanus K. Nugroho, Suresh Sivanandam, and Laura Flagg,
*High-Resolution Spectroscopy of the Ultra-Hot Jupiter `TOI-1518b` with SPIRou/CFHT: Detections of Refractory and Volatile Species in the Dayside Atmosphere*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exoplanet atmospheric scale-height inflation theorem (`H = T / (mu * g)`):
   for gravity `g > 0`, hotter dayside `0 < Tn < Td`, and `H₂`-dissociated lighter mean molecular
   weight `0 < mud < mun`, proves cleared-denominator strict dayside inflation:
   `Tn * (mud * g) < Td * (mun * g)` (i.e. `H_night < H_day`)!
2. Zero-axiom `[]` `(Tn = 1500, mun = 23 vs Td = 3000, mud = 13 -> H_day / H_night = 46/13 > 3)` kernel.
-/

theorem uhj_dayside_scale_height_inflation_universal (Tn Td mun mud g : Nat)
    (_hTn : 0 < Tn) (hT : Tn < Td) (hmud : 0 < mud) (hmu : mud < mun) (hg : 0 < g) :
    Tn * (mud * g) < Td * (mun * g) := by
  have h1 : Tn * mud < Td * mud := Nat.mul_lt_mul_of_pos_right hT hmud
  have h2 : Td * mud < Td * mun := Nat.mul_lt_mul_of_pos_left hmu (by omega)
  have h3 : (Tn * mud) * g < (Td * mun) * g := Nat.mul_lt_mul_of_pos_right (by omega) hg
  rw [Nat.mul_assoc Tn mud g, Nat.mul_assoc Td mun g] at h3
  exact h3

theorem uhj_toi1518b_scaleh_kernel :
    (3 * (1500 * 13) < 3000 * 23) ∧ (1500 * 13 < 3000 * 23) :=
  ⟨by decide, by decide⟩

#print axioms uhj_dayside_scale_height_inflation_universal
#print axioms uhj_toi1518b_scaleh_kernel

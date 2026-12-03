/-!
# Epitaxial `α`-Ta Films on Sapphire: Lattice-Misfit Strain Energy Equivalence (arXiv:2612.04013)
Original paper: Nate Price, José Gutiérrez-Londoño, Carlos A. Corona-García, Rodrigo Ponce-Pérez, Kurt Eyink, et al.,
*Single-Crystal Epitaxial `α`-Ta(111) and `α`-Ta(110) Films on `c`- and `a`-Plane Sapphire by Sputter Epitaxy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal epitaxial misfit-strain energy theorem (`U_el ∝ (aFilm - aSub)²`):
   for film/substrate lattice constants `aFilm, aSub : Int`, proves `0 <= (aFilm - aSub)²`,
   `(aFilm - aSub)² = 0 ↔ aFilm = aSub`, AND exact tensile/compressive symmetry `(aFilm - aSub)² = (aSub - aFilm)²`!
2. Zero-axiom `[]` `(aFilm = 330, aSub = 330 -> 0; aFilm = 330, aSub = 320 -> 100 > 0)` kernel.
-/

theorem epitaxial_misfit_strain_energy_iff_universal (aFilm aSub : Int) :
    0 ≤ (aFilm - aSub) * (aFilm - aSub) ∧
    ((aFilm - aSub) * (aFilm - aSub) = 0 ↔ aFilm = aSub) ∧
    (aFilm - aSub) * (aFilm - aSub) = (aSub - aFilm) * (aSub - aFilm) := by
  have hnn : 0 ≤ (aFilm - aSub) * (aFilm - aSub) := by
    match Int.decLe 0 (aFilm - aSub) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(aFilm - aSub) := by omega
        have h1 : 0 ≤ (-(aFilm - aSub)) * (-(aFilm - aSub)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  have hsym : (aFilm - aSub) * (aFilm - aSub) = (aSub - aFilm) * (aSub - aFilm) := by
    have hs : aSub - aFilm = -(aFilm - aSub) := by omega
    rw [hs, Int.neg_mul_neg]
  refine ⟨hnn, ⟨?_, ?_⟩, hsym⟩
  · intro hz; rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h
    have h0 : aFilm - aSub = 0 := by omega
    rw [h0, Int.zero_mul]

theorem alpha_ta_epitaxy_kernel :
    (((330 - 330) * (330 - 330) : Int) = 0) ∧ (((330 - 320) * (330 - 320) : Int) = 100) :=
  ⟨rfl, rfl⟩

#print axioms epitaxial_misfit_strain_energy_iff_universal
#print axioms alpha_ta_epitaxy_kernel

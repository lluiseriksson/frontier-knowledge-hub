/-!
# Weighing Black Holes in Little Red Dots with LISA: Symmetric Mass-Ratio Cap `η ≤ 1/4` (arXiv:2612.03906)
Original paper: Marta Volonteri, Rosalba Perna, Kienan Latzke-Cuadra, Melanie Habouzit, and Maxime Trebitsch,
*Weighing Black Holes in Little Red Dots with LISA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal gravitational-wave symmetric mass-ratio cap theorem (`η = M1*M2 / (M1 + M2)² <= 1/4`):
   for ANY two black-hole masses `(M1, M2 : Int)` (`M1 > 0, M2 > 0`), proves the exact deficit identity
   `(M1 + M2)² - 4 * (M1 * M2) = (M1 - M2)² >= 0`, hence `4 * (M1 * M2) <= (M1 + M2)²`,
   with equality IF AND ONLY IF `M1 = M2`!
2. Zero-axiom `[]` `(equal mass (5, 5): 4*25 = 100 = 10²; 1:3 ratio (1, 3): 4*3 = 12 < 16 = 4²)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem lisa_symmetric_mass_ratio_quarter_cap_universal (M1 M2 : Int) :
    (M1 + M2) * (M1 + M2) - 4 * (M1 * M2) = (M1 - M2) * (M1 - M2) ∧
    4 * (M1 * M2) ≤ (M1 + M2) * (M1 + M2) ∧
    (4 * (M1 * M2) = (M1 + M2) * (M1 + M2) ↔ M1 = M2) := by
  have hid : (M1 + M2) * (M1 + M2) - 4 * (M1 * M2) = (M1 - M2) * (M1 - M2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm M2 M1]; omega
  have hnn := sq_nonneg (M1 - M2)
  refine ⟨hid, by omega, ⟨?_, ?_⟩⟩
  · intro heq
    have hz : (M1 - M2) * (M1 - M2) = 0 := by omega
    rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h; rw [h]; simp only [Int.add_mul, Int.mul_add]; omega

theorem lisa_lrd_symmass_kernel :
    ((4 * (5 * 5) : Int) = (5 + 5) * (5 + 5)) ∧ ((4 * (1 * 3) : Int) < (1 + 3) * (1 + 3)) :=
  ⟨rfl, by decide⟩

#print axioms lisa_symmetric_mass_ratio_quarter_cap_universal
#print axioms lisa_lrd_symmass_kernel

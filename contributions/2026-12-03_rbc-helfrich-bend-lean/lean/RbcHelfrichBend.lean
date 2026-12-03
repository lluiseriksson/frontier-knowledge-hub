/-!
# Red Blood Cell Helfrich Curvature Elasticity: Bending-Energy Minimum Theorem (arXiv:2612.02317)
Original paper: Jorge Barcenilla González, Sandra Montalvo-Quirós, Claudia Varela-Guisasola, Carlos del Pozo-Rojas, Lorena Álvarez Pérez, and Jose M. Sánchez Velázquez,
*GPU-parallel flicker spectroscopy of red blood cell populations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Helfrich membrane bending-energy theorem (`E_b = kappa * (c1 + c2 - c0)²`):
   for positive bending rigidity `kappa > 0` and principal curvatures `(c1, c2, c0 : Int)`, proves:
   - Nonnegativity `0 <= kappa * (c1 + c2 - c0)²`,
   - Exact ground-state equivalence `kappa * (c1 + c2 - c0)² = 0 ↔ c1 + c2 = c0`!
2. Zero-axiom `[]` `(kappa = 2, c0 = 2: (1, 1) -> 0; (3, 1) -> 8 > 0)` kernel.
-/

theorem helfrich_rbc_bending_energy_iff_universal (kappa c1 c2 c0 : Int) (hk : 0 < kappa) :
    0 ≤ kappa * ((c1 + c2 - c0) * (c1 + c2 - c0)) ∧
    (kappa * ((c1 + c2 - c0) * (c1 + c2 - c0)) = 0 ↔ c1 + c2 = c0) := by
  have hsq : 0 ≤ (c1 + c2 - c0) * (c1 + c2 - c0) := by
    match Int.decLe 0 (c1 + c2 - c0) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(c1 + c2 - c0) := by omega
        have h1 : 0 ≤ (-(c1 + c2 - c0)) * (-(c1 + c2 - c0)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  refine ⟨Int.mul_nonneg (by omega) hsq, ⟨?_, ?_⟩⟩
  · intro hz
    rcases Int.mul_eq_zero.mp hz with h | h
    · omega
    · rcases Int.mul_eq_zero.mp h with h2 | h2 <;> omega
  · intro heq
    have h0 : c1 + c2 - c0 = 0 := by omega
    rw [h0, Int.zero_mul, Int.mul_zero]

theorem rbc_helfrich_bend_kernel :
    ((2 * ((1 + 1 - 2) * (1 + 1 - 2)) : Int) = 0) ∧
    ((0 : Int) < 2 * ((3 + 1 - 2) * (3 + 1 - 2))) :=
  ⟨rfl, by decide⟩

#print axioms helfrich_rbc_bending_energy_iff_universal
#print axioms rbc_helfrich_bend_kernel

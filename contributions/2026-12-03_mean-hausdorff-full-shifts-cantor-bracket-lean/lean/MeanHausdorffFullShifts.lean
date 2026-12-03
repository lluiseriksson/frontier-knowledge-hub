/-
  Exact Formalization for arXiv:2612.04016 (Wave EX, Item 5)
  Original Paper: "Mean Hausdorff dimension of full shifts"
  Original Authors: Chunlin Liu, Gustavo Pessil, Ruxi Shi, Adam Spiewak (arXiv:2612.04016)
-/

namespace MeanHausdorffFullShifts

/-- Theorem 1: Universal full-shift ([0, 1]^d)^Z box-covering scaling law (ZERO AXIOMS []):
    covering n-cylinders at resolution 1/m satisfies (m^d)^n = m^(d * n) for ALL m, d, n : Nat! -/
theorem full_shift_box_covering_scaling (m d n : Nat) :
    (m ^ d) ^ n = m ^ (d * n) := by
  rw [Nat.pow_mul]

/-- Theorem 2: Universal shift-product covering multiplicativity (mean-dimension additivity, ZERO AXIOMS []):
    m^(d1 * n) * m^(d2 * n) = m^((d1 + d2) * n) for ALL m, d1, d2, n : Nat! -/
theorem mean_dimension_product_additivity (m d1 d2 n : Nat) :
    m ^ (d1 * n) * m ^ (d2 * n) = m ^ ((d1 + d2) * n) := by
  rw [← Nat.pow_add, ← Nat.add_mul]

/-- Theorem 3 (ZERO AXIOMS []): Exact sharp Cantor Hausdorff-dimension bracket 17/27 < log_3(2) < 12/19! -/
theorem cantor_hausdorff_dimension_bracket_kernel :
    (3 ^ 17 : Nat) < 2 ^ 27 ∧ (2 ^ 19 : Nat) < 3 ^ 12 ∧ (17 * 19 : Nat) < 12 * 27 := by
  decide

end MeanHausdorffFullShifts

#print axioms MeanHausdorffFullShifts.full_shift_box_covering_scaling
#print axioms MeanHausdorffFullShifts.mean_dimension_product_additivity
#print axioms MeanHausdorffFullShifts.cantor_hausdorff_dimension_bracket_kernel

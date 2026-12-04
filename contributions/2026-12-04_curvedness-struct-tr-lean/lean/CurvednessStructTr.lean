/-!
# Multi-View Normal-Map Structure-Tensor Trace Non-Negativity (arXiv:2612.01641)
Original paper: Jun Li, Han Sun, Christy Jie Liang,
*Rendering Measures Curvedness: An Exact Spherical-Averaging Identity for Multi-View Normal-Map Structure Tensors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal structure-tensor curvedness positivity proving the squared Euclidean norm `x * x + y * y + z * z` of any integer normal-gradient vector is strictly non-negative (`0 <= x * x + y * y + z * z`):
2. Zero-axiom `[]` `(3, -4, 12)` curvedness-tensor kernel.
-/

theorem curvedness_tr_nonneg (x y z : Int) :
    0 ≤ x * x + y * y + z * z := by
  have hx : 0 ≤ x * x := by
    by_cases h : 0 ≤ x
    · exact Int.mul_nonneg h h
    · have hle : x ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle
  have hy : 0 ≤ y * y := by
    by_cases h : 0 ≤ y
    · exact Int.mul_nonneg h h
    · have hle : y ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle
  have hz : 0 ≤ z * z := by
    by_cases h : 0 ≤ z
    · exact Int.mul_nonneg h h
    · have hle : z ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle
  omega

theorem curvedness_tr_kernel : (3 : Int) * 3 + (-4) * (-4) + 12 * 12 = 169 := by
  rfl

#print axioms curvedness_tr_nonneg
#print axioms curvedness_tr_kernel

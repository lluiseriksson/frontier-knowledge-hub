/-!
# Robust-Reference Distance-Profile Squared-Metric Symmetry & Positivity (arXiv:2612.00297)
Original paper: Jialiang Yao, Johan F. Hoorn,
*Inference for robust-reference distance-profile correlation: regular theory and finite-sample behavior*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal distance-profile metric symmetry proving `(a - b) * (a - b) = (b - a) * (b - a)` and `0 <= (a - b) * (a - b)` for all `a b : Int`:
2. Zero-axiom `[]` `(31, 47 -> 256)` distance-profile kernel.
-/

private theorem prof_sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have hle : z ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle

theorem rob_dist_prof_sym (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) ∧ 0 ≤ (a - b) * (a - b) := by
  have hneg : b - a = -(a - b) := by omega
  refine ⟨?_, prof_sq_nonneg (a - b)⟩
  rw [hneg, Int.neg_mul_neg]

theorem rob_dist_prof_kernel : (31 - 47 : Int) * (31 - 47) = 256 := by
  rfl

#print axioms rob_dist_prof_sym
#print axioms rob_dist_prof_kernel

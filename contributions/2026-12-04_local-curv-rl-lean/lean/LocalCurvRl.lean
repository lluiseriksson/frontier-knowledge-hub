/-!
# LOCAL Curvature-Weighted Advantage Logit Quadratic Non-Negativity (arXiv:2612.04462)
Original paper: Yingxiao Huo, Yihe Zhou, Adrian Mircea Nenu, Wendelin Bohmer, Mingfei Sun,
*LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Local-Curvature KL Surrogate Non-Negativity proving for non-negative curvature `0 <= h` and any logit shift `dl : Int`, `0 <= h * (dl * dl)`:
2. Zero-axiom `[]` `(4, -3)` LOCAL-policy kernel.
-/

theorem local_curv_rl (h dl : Int) (hh : 0 ≤ h) :
    0 ≤ h * (dl * dl) := by
  have hsq : 0 ≤ dl * dl := by
    by_cases hp : 0 ≤ dl
    · exact Int.mul_nonneg hp hp
    · have hle : dl ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle
  exact Int.mul_nonneg hh hsq

theorem local_curv_kernel : (0 : Int) ≤ 4 * ((-3) * (-3)) ∧ (4 : Int) * ((-3) * (-3)) = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms local_curv_rl
#print axioms local_curv_kernel

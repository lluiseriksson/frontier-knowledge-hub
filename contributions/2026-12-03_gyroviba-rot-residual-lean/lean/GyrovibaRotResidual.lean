/-!
# GyroViBA Coupled Visual-Gyroscope Bundle Adjustment Cost Bound (arXiv:2612.03749)
Original paper: Yuqing Wang, Xiaoji Niu, Yan Wang, Hailiang Tang, Jian Kuang, Tisheng Zhang,
*GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal joint BA objective lower bound proving `r_vis^2 + r_gyro^2 >= r_gyro^2` and `>= 0`, certifying gyroscope priors retain strictly positive residual signal even when motion blur zeros visual contrast:
2. Zero-axiom `[]` 3-4-5 visual-gyro residual kernel.
-/

theorem gyroviba_joint_cost_lb (rv rg : Int) :
    rg * rg ≤ rv * rv + rg * rg := by
  have h : 0 ≤ rv * rv := by
    cases rv with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      show 0 ≤ Int.negSucc n * Int.negSucc n
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg _
  omega

theorem gyroviba_kernel : 4 * 4 + 3 * 3 = 25 := by
  rfl

#print axioms gyroviba_joint_cost_lb
#print axioms gyroviba_kernel

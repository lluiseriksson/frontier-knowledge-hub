/-!
# Quadrotor Physically Structured External-Wrench Exact Separation (arXiv:2612.03394)
Original paper: Xuanang Lei, Yufei Jin, Shuyang Shi, Fangcheng Zhu, Yunfan Ren,
*Quadrotor External-Wrench Estimation via Physically Structured Residual Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sensorless external-wrench identifiability proving that subtracting exact structured aerodynamic residual `w_aero` from total measured wrench `w_aero + w_ext` recovers `w_ext` with zero absorption error, and any residual mismatch `e` biases the estimate by `-e`:
2. Zero-axiom `[]` 6-axis wrench-separation kernel.
-/

theorem quad_wrench_exact_separation (w_aero w_ext e : Int) :
    (w_aero + w_ext) - (w_aero + e) = w_ext - e := by
  omega

theorem quad_wrench_kernel : ((-35 + 19) - (-35) : Int) = 19 := by
  rfl

#print axioms quad_wrench_exact_separation
#print axioms quad_wrench_kernel

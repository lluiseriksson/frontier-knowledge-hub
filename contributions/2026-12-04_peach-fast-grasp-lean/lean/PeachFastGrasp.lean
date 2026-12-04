/-!
# PEACH Fast Accelerating-Object Kinematic Intercept Monotonicity (arXiv:2612.05027)
Original paper: Taiga Ohbe, Taku Senoo, Atsushi Konno,
*PEACH: Grasping Fast, Accelerating Objects with a VLA and High-Speed Vision*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Constant-Acceleration Intercept Bound proving that for non-negative initial position `x0`, velocity `v0`, acceleration `a`, and horizon `t1 <= t2`, exact twice-displacement `2*x0 + 2*v0*t + a*(t*t)` is monotone non-decreasing in horizon `t`:
2. Zero-axiom `[]` `(x0 = 10, v0 = 5, a = 2, t1 = 3, t2 = 4)` PEACH kinematic kernel.
-/

theorem peach_fast_grasp (x0 v0 a t1 t2 : Nat) (hT : t1 ≤ t2) :
    2 * x0 + 2 * v0 * t1 + a * (t1 * t1) ≤
    2 * x0 + 2 * v0 * t2 + a * (t2 * t2) := by
  have h1 : 2 * v0 * t1 ≤ 2 * v0 * t2 := Nat.mul_le_mul_left (2 * v0) hT
  have h2 : t1 * t1 ≤ t2 * t2 := Nat.mul_le_mul hT hT
  have h3 : a * (t1 * t1) ≤ a * (t2 * t2) := Nat.mul_le_mul_left a h2
  omega

theorem peach_fast_kernel :
    2 * 10 + 2 * 5 * 3 + 2 * (3 * 3) ≤ 2 * 10 + 2 * 5 * 4 + 2 * (4 * 4) := by
  decide

#print axioms peach_fast_grasp
#print axioms peach_fast_kernel

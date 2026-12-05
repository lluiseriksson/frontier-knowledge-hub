/-!
# Inverse Physics Engine (IPE) Exact Second-Difference Acceleration Recovery (arXiv:2612.06280)
Original paper: Nuo Chen, Bangya Liu, Jian Zhang, Guandao Yang, Wuyang Chen, Atlas Wang, Leonidas Guibas, Gordon Wetzstein, Zhiwen Fan,
*IPE: Inverse Physics Engine for Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inverse-Kinematics Acceleration Recovery proving for any ballistic frame triple `x0`, `x1 = x0 + v0`, `x2 = x0 + 2 * v0 + a` in `Int`, exact discrete acceleration is recovered by `x2 - 2 * x1 + x0 = a`:
2. Zero-axiom `[]` `(x0=10, x1=15, x2=24 -> 24 - 30 + 10 = 4)` IPE kernel.
-/

theorem ipe_inv_phys (x0 v0 a : Int) :
    (x0 + 2 * v0 + a) - 2 * (x0 + v0) + x0 = a := by
  omega

theorem ipe_inv_phys_kernel :
    ((10 : Int) + 2 * 5 + 4) - 2 * ((10 : Int) + 5) + 10 = 4 := by
  rfl

#print axioms ipe_inv_phys
#print axioms ipe_inv_phys_kernel

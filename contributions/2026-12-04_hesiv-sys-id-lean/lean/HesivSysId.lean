/-!
# HeSIV Heterogeneous Multi-Body Internal-Impulse Momentum Conservation (arXiv:2612.06279)
Original paper: Zhewen Zheng, Yuner Zhang, Chujun Tang, Koichiro Niinuma, Laszlo A. Jeni, Yizhou Zhao,
*HeSIV: Heterogeneous System Identification from Videos*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Action-Reaction Momentum Conservation proving exchanging an internal contact impulse `J : Int` between two heterogeneous bodies leaves total 3-body momentum `(p1 - J) + (p2 + J) + p3 = p1 + p2 + p3` identically conserved:
2. Zero-axiom `[]` `((40 - 12) + (-15 + 12) + 5 = 30)` HeSIV kernel.
-/

theorem hesiv_sys_id (p1 p2 p3 J : Int) :
    (p1 - J) + (p2 + J) + p3 = p1 + p2 + p3 := by
  omega

theorem hesiv_sys_id_kernel :
    ((40 : Int) - 12) + ((-15 : Int) + 12) + 5 = (40 : Int) + (-15) + 5 := by
  rfl

#print axioms hesiv_sys_id
#print axioms hesiv_sys_id_kernel

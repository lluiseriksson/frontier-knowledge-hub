/-!
# MOTSR Multi-Order Temporal Difference Telescoping Identity (arXiv:2612.04851)
Original paper: Hang Wang, Chao Shen,
*MOTSR: Learning Multi-Order Temporal Dynamics with Spatial Residuals for Generalizable AI-Generated Video Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Second-Order Temporal Difference Telescoping proving that for any 4 consecutive integer frame features `x0, x1, x2, x3`, the sum of second-order differences `((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1))` equals endpoint velocity jump `(x3 - x2) - (x1 - x0)`:
2. Zero-axiom `[]` `(10, 14, 21, 30)` MOTSR temporal-difference kernel.
-/

theorem motsr_vid_det (x0 x1 x2 x3 : Int) :
    ((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1)) = (x3 - x2) - (x1 - x0) := by
  omega

theorem motsr_kernel :
    ((21 - 14 : Int) - (14 - 10)) + ((30 - 21) - (21 - 14)) = (30 - 21) - (14 - 10) := by
  rfl

#print axioms motsr_vid_det
#print axioms motsr_kernel

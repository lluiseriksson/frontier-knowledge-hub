/-!
# Fixed-Point Group-Wise Quantization Smoothing Exact Bilinear-Rescaling Identity (arXiv:2612.05140)
Original paper: Ba-Thinh Lam, Tam Ngoc-Bang Nguyen, Jingyi Xu, Srijan Das, Hieu Le,
*Fixed-Point Smoothing for Group-Wise Quantization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Group-Smoothing Bilinear Identity proving that scaling weights by `s` and activations by `t` over `Int` satisfies exact product scaling `(w * s) * (t * x) = (s * t) * (w * x)` (in particular invariant when `s * t = 1`):
2. Zero-axiom `[]` `(w = 12, x = 10, s = 5, t = 2)` fixed-point smoothing kernel.
-/

theorem fxpt_smooth_grp (w x s t : Int) :
    (w * s) * (t * x) = (s * t) * (w * x) := by
  rw [Int.mul_assoc w s (t * x), ← Int.mul_assoc s t x, Int.mul_left_comm w (s * t) x]

theorem fxpt_smooth_kernel : (12 * 5 : Int) * (2 * 10) = (5 * 2) * (12 * 10) := by
  rfl

#print axioms fxpt_smooth_grp
#print axioms fxpt_smooth_kernel

/-!
# Eq-WaLa 3D Wavelet-Latent 90-Degree Rotation Isometric Norm Invariance (arXiv:2612.03882)
Original paper: Ka-Hei Hui, Arianna Rampini, Pradyumna Reddy, Mehdi Safaee, Aditya Sanghi, Pradeep Kumar Jayaraman,
*Eq-WaLa: Equivariant Augmentation and Regularization for Wavelet Latent Flow Matching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D C4-rotation isometry proving quarter-turn rotation `(x, y, z) -> (-y, x, z)` preserves exact squared Euclidean norm `(-y)*(-y) + x*x + z*z = x*x + y*y + z*z` for all `x, y, z : Int`:
2. Zero-axiom `[]` `(3, -7, 5)` C4-isometry kernel.
-/

theorem eqwala_rot90_norm_invariant (x y z : Int) :
    (-y) * (-y) + x * x + z * z = x * x + y * y + z * z := by
  rw [Int.neg_mul_neg]
  omega

theorem eqwala_rot90_kernel : ((-(-7)) * (-(-7)) + 3 * 3 + 5 * 5 : Int) = 3 * 3 + (-7) * (-7) + 5 * 5 := by
  rfl

#print axioms eqwala_rot90_norm_invariant
#print axioms eqwala_rot90_kernel

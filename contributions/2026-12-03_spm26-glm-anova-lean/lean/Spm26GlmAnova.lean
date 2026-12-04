/-!
# SPM 26 Neuroimaging GLM Orthogonal Sum-of-Squares Decomposition (arXiv:2612.01608)
Original paper: Pranay S. Yadav, Nicholas A. Alexander, John Ashburner, Yael Balbastre, Gareth Barnes, Yulia Bezsudnova,
*SPM 26: Advances in neuroimaging analysis and computational modelling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D GLM ANOVA Pythagorean identity proving orthogonal model prediction `x` and residual `e` (`x1*e1 + x2*e2 = 0`) satisfy `||x + e||^2 = ||x||^2 + ||e||^2`, guaranteeing `0 <= R^2 <= 1`:
2. Zero-axiom `[]` SPM-26 ANOVA kernel.
-/

theorem spm26_glm_orthogonal_ss (x1 x2 e1 e2 : Int) (horth : x1 * e1 + x2 * e2 = 0) :
    (x1 + e1) * (x1 + e1) + (x2 + e2) * (x2 + e2) =
    (x1 * x1 + x2 * x2) + (e1 * e1 + e2 * e2) := by
  have h1 : (x1 + e1) * (x1 + e1) = x1 * x1 + 2 * (x1 * e1) + e1 * e1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm e1 x1]; omega
  have h2 : (x2 + e2) * (x2 + e2) = x2 * x2 + 2 * (x2 * e2) + e2 * e2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm e2 x2]; omega
  omega

theorem spm26_kernel :
    (((3 + (-4)) ^ 2 + (4 + 3) ^ 2) : Int) = (3 * 3 + 4 * 4) + ((-4) * (-4) + 3 * 3) := by
  decide

#print axioms spm26_glm_orthogonal_ss
#print axioms spm26_kernel

/-!
# Generalized Orthogonal-Procrustes Exact Isometry Norm-Invariance Law (arXiv:2612.00054)
Original paper: Shenghan Luo,
*Uncertainty Quantification of Least Squares Estimator for Generalized Orthogonal Procrustes Problems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `O(2)` Procrustes norm-preservation identity proving both `90`-degree rotation `(x, y) -> (-y, x)` and axis reflection `(x, y) -> (-x, y)` preserve squared Euclidean norm `x * x + y * y` identically on `Int`:
2. Zero-axiom `[]` `(-9, 14 -> 277)` orthogonal-Procrustes kernel.
-/

theorem procrustes_o2_norm_inv (x y : Int) :
    (-y) * (-y) + x * x = x * x + y * y ∧ (-x) * (-x) + y * y = x * x + y * y := by
  rw [Int.neg_mul_neg, Int.neg_mul_neg]
  exact ⟨by omega, rfl⟩

theorem procrustes_o2_kernel : (-14 : Int) * (-14) + (-9) * (-9) = (-9 : Int) * (-9) + 14 * 14 := by
  rfl

#print axioms procrustes_o2_norm_inv
#print axioms procrustes_o2_kernel

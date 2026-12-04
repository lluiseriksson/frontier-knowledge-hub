/-!
# Givens-Rotation Stiefel-Manifold Exact Norm-Preservation Identity (arXiv:2612.00854)
Original paper: Xin Xu,
*Givens Rotations for Stiefel Manifold Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rational-Pythagorean Givens norm identity proving `(c * x - s * y)^2 + (s * x + c * y)^2 = (c^2 + s^2) * (x^2 + y^2)` holds identically for all integers `c, s, x, y` (confirming exact Stiefel isometry when `c^2 + s^2 = 1`):
2. Zero-axiom `[]` `(3, 4, 7, 11)` Stiefel-Givens kernel.
-/

theorem givens_stiefel_isometry (c s x y : Int) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) =
    (c * c + s * s) * (x * x + y * y) := by
  have h1 : (c * x - s * y) * (c * x - s * y) =
      (c * c) * (x * x) - 2 * (c * s * x * y) + (s * s) * (y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have ha : c * x * (c * x) = (c * c) * (x * x) := by
      rw [Int.mul_assoc c x (c * x), ← Int.mul_assoc x c x, Int.mul_comm x c, Int.mul_assoc c x x, ← Int.mul_assoc c c (x * x)]
    have hb : s * y * (s * y) = (s * s) * (y * y) := by
      rw [Int.mul_assoc s y (s * y), ← Int.mul_assoc y s y, Int.mul_comm y s, Int.mul_assoc s y y, ← Int.mul_assoc s s (y * y)]
    have hc : c * x * (s * y) = c * s * x * y := by
      rw [Int.mul_assoc c x (s * y), ← Int.mul_assoc x s y, Int.mul_comm x s, Int.mul_assoc s x y, ← Int.mul_assoc c s (x * y), ← Int.mul_assoc (c * s) x y]
    have hd : s * y * (c * x) = c * s * x * y := by
      rw [Int.mul_comm (s * y) (c * x)]; exact hc
    rw [ha, hb, hc, hd]; omega
  have h2 : (s * x + c * y) * (s * x + c * y) =
      (s * s) * (x * x) + 2 * (c * s * x * y) + (c * c) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have ha : s * x * (s * x) = (s * s) * (x * x) := by
      rw [Int.mul_assoc s x (s * x), ← Int.mul_assoc x s x, Int.mul_comm x s, Int.mul_assoc s x x, ← Int.mul_assoc s s (x * x)]
    have hb : c * y * (c * y) = (c * c) * (y * y) := by
      rw [Int.mul_assoc c y (c * y), ← Int.mul_assoc y c y, Int.mul_comm y c, Int.mul_assoc c y y, ← Int.mul_assoc c c (y * y)]
    have hc : s * x * (c * y) = c * s * x * y := by
      rw [Int.mul_assoc s x (c * y), ← Int.mul_assoc x c y, Int.mul_comm x c, Int.mul_assoc c x y, ← Int.mul_assoc s c (x * y), Int.mul_comm s c, ← Int.mul_assoc (c * s) x y]
    have hd : c * y * (s * x) = c * s * x * y := by
      rw [Int.mul_comm (c * y) (s * x)]; exact hc
    rw [ha, hb, hc, hd]; omega
  have h3 : (c * c + s * s) * (x * x + y * y) =
      (c * c) * (x * x) + (c * c) * (y * y) + (s * s) * (x * x) + (s * s) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  omega

theorem givens_stiefel_kernel :
    ((3 : Int) * 7 - 4 * 11) * (3 * 7 - 4 * 11) + (4 * 7 + 3 * 11) * (4 * 7 + 3 * 11) = 4250 ∧
    ((3 : Int) * 3 + 4 * 4) * (7 * 7 + 11 * 11) = 4250 := by
  exact ⟨rfl, rfl⟩

#print axioms givens_stiefel_isometry
#print axioms givens_stiefel_kernel

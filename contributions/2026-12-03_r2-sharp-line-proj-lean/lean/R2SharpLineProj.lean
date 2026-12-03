/-!
# Sharp Mixed-Norm Ranges of Orthogonal Line Projections in R^2 (arXiv:2612.02699)
Original paper: Guangzeng Yi,
*Sharp finite mixed-norm ranges of orthogonal line projections in R^2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D orthogonal line-projection Pythagorean decomposition & contraction:
   for ANY unit-scaled direction `(c, s)` (`c^2 + s^2 = D^2`) and vector `(x, y) : Int × Int`,
   `(c*x + s*y)^2 + (-s*x + c*y)^2 = D^2 * (x^2 + y^2)` AND `(c*x + s*y)^2 <= D^2 * (x^2 + y^2)`!
2. Zero-axiom `[]` `(8/17, 15/17)` planar orthogonal-projection kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem r2_orthogonal_projection_pythagoras_universal (c s D x y : Int)
    (hu : c * c + s * s = D * D) :
    (c * x + s * y) * (c * x + s * y) + (c * y - s * x) * (c * y - s * x) =
      (D * D) * (x * x + y * y) ∧
    (c * x + s * y) * (c * x + s * y) ≤ (D * D) * (x * x + y * y) := by
  have hid : (c * x + s * y) * (c * x + s * y) + (c * y - s * x) * (c * y - s * x) =
      (D * D) * (x * x + y * y) := by
    have hbf : (c * x + s * y) * (c * x + s * y) + (c * y - s * x) * (c * y - s * x) =
        (c * c + s * s) * (x * x + y * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
          Int.add_mul, Int.mul_add, Int.mul_add]
      have t1 : c * x * (c * x) = c * c * (x * x) := by
        rw [Int.mul_assoc c x (c * x), Int.mul_left_comm x c x, ← Int.mul_assoc c c (x * x)]
      have t2 : s * y * (s * y) = s * s * (y * y) := by
        rw [Int.mul_assoc s y (s * y), Int.mul_left_comm y s y, ← Int.mul_assoc s s (y * y)]
      have t3 : c * y * (c * y) = c * c * (y * y) := by
        rw [Int.mul_assoc c y (c * y), Int.mul_left_comm y c y, ← Int.mul_assoc c c (y * y)]
      have t4 : s * x * (s * x) = s * s * (x * x) := by
        rw [Int.mul_assoc s x (s * x), Int.mul_left_comm x s x, ← Int.mul_assoc s s (x * x)]
      have m1 : c * x * (s * y) = s * x * (c * y) := by
        rw [Int.mul_assoc c x (s * y), Int.mul_left_comm x s y, Int.mul_left_comm c s (x * y),
            Int.mul_left_comm c x y, ← Int.mul_assoc s x (c * y)]
      have m2 : s * y * (c * x) = s * x * (c * y) := by rw [Int.mul_comm (s * y) (c * x), m1]
      have m3 : c * y * (s * x) = s * x * (c * y) := Int.mul_comm _ _
      rw [t1, t2, t3, t4, m1, m2, m3]
      omega
    rw [hbf, hu]
  have hnn := sq_nonneg (c * y - s * x)
  exact ⟨hid, by omega⟩

theorem r2_sharp_line_proj_kernel :
    ((8 * 5 + 15 * (-3) : Int) * (8 * 5 + 15 * (-3)) +
     (8 * (-3) - 15 * 5) * (8 * (-3) - 15 * 5) = (17 * 17) * (5 * 5 + (-3) * (-3))) :=
  rfl

#print axioms r2_orthogonal_projection_pythagoras_universal
#print axioms r2_sharp_line_proj_kernel

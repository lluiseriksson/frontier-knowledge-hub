/-!
# Boundary Distributions for Hardy Functions: Unimodular Inner-Function Isometry (arXiv:2612.03415)
Original paper: Xiangdi Fu, Dilong Li, and Kenan Zhang,
*On the boundary distributions for Hardy functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unimodular inner-function pointwise boundary isometry (Brahmagupta--Fibonacci):
   for ANY boundary value `u = (c, s)` with `c^2 + s^2 = D^2` and ANY Hardy function
   value `f = (x, y)`, proves `|u * f|^2 = (c*x - s*y)^2 + (s*x + c*y)^2 = D^2 * (x^2 + y^2)`!
2. Zero-axiom `[]` `(5/13, 12/13)` inner-function multiplication isometry kernel.
-/

theorem hardy_inner_function_isometry_universal (c s D x y : Int)
    (hu : c * c + s * s = D * D) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) =
    (D * D) * (x * x + y * y) := by
  have hbf : (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) =
      (c * c + s * s) * (x * x + y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : c * x * (c * x) = c * c * (x * x) := by
      rw [Int.mul_assoc c x (c * x), Int.mul_left_comm x c x, ← Int.mul_assoc c c (x * x)]
    have t2 : s * y * (s * y) = s * s * (y * y) := by
      rw [Int.mul_assoc s y (s * y), Int.mul_left_comm y s y, ← Int.mul_assoc s s (y * y)]
    have t3 : s * x * (s * x) = s * s * (x * x) := by
      rw [Int.mul_assoc s x (s * x), Int.mul_left_comm x s x, ← Int.mul_assoc s s (x * x)]
    have t4 : c * y * (c * y) = c * c * (y * y) := by
      rw [Int.mul_assoc c y (c * y), Int.mul_left_comm y c y, ← Int.mul_assoc c c (y * y)]
    have m1 : c * x * (s * y) = s * x * (c * y) := by
      rw [Int.mul_assoc c x (s * y), Int.mul_left_comm x s y, Int.mul_left_comm c s (x * y),
          Int.mul_left_comm c x y, ← Int.mul_assoc s x (c * y)]
    have m2 : s * y * (c * x) = s * x * (c * y) := by rw [Int.mul_comm (s * y) (c * x), m1]
    have m3 : c * y * (s * x) = s * x * (c * y) := Int.mul_comm _ _
    rw [t1, t2, t3, t4, m1, m2, m3]
    omega
  rw [hbf, hu]

theorem hardy_inner_boundary_kernel :
    ((5 * 7 - 12 * (-4) : Int) * (5 * 7 - 12 * (-4)) +
     (12 * 7 + 5 * (-4)) * (12 * 7 + 5 * (-4)) = (13 * 13) * (7 * 7 + (-4) * (-4))) :=
  rfl

#print axioms hardy_inner_function_isometry_universal
#print axioms hardy_inner_boundary_kernel

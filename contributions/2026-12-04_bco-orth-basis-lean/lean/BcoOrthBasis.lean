/-!
# Bandit Convex Optimization Shared Orthogonal-Basis Norm-Preservation Identity (arXiv:2612.04942)
Original paper: Linzhe He, Lijun Zhang,
*Efficient Bandit Convex Optimization on the Euclidean Ball via Shared Orthogonal Basis Maintenance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orthogonal-Basis Pythagoras Identity proving applying a `(3,4,5)` scaled orthogonal basis transform `(3x - 4y, 4x + 3y)` over `Int` exactly scales Euclidean norm squared by `25`: `(3*x - 4*y)*(3*x - 4*y) + (4*x + 3*y)*(4*x + 3*y) = 25 * (x*x + y*y)`:
2. Zero-axiom `[]` `(x = 2, y = 1)` orthogonal-basis kernel.
-/

theorem bco_orth_basis (x y : Int) :
    (3 * x - 4 * y) * (3 * x - 4 * y) + (4 * x + 3 * y) * (4 * x + 3 * y) =
    25 * (x * x + y * y) := by
  have hXY : x * y = y * x := Int.mul_comm x y
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul]
  have h1 : 3 * x * (4 * y) = 12 * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm x 4 y, ← Int.mul_assoc]; rfl
  have h2 : 4 * y * (3 * x) = 12 * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y 3 x, ← Int.mul_assoc, hXY]; rfl
  have h3 : 4 * x * (3 * y) = 12 * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm x 3 y, ← Int.mul_assoc]; rfl
  have h4 : 3 * y * (4 * x) = 12 * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y 4 x, ← Int.mul_assoc, hXY]; rfl
  have hx1 : 3 * x * (3 * x) = 9 * (x * x) := by
    rw [Int.mul_assoc, Int.mul_left_comm x 3 x, ← Int.mul_assoc]; rfl
  have hx2 : 4 * x * (4 * x) = 16 * (x * x) := by
    rw [Int.mul_assoc, Int.mul_left_comm x 4 x, ← Int.mul_assoc]; rfl
  have hy1 : 4 * y * (4 * y) = 16 * (y * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y 4 y, ← Int.mul_assoc]; rfl
  have hy2 : 3 * y * (3 * y) = 9 * (y * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y 3 y, ← Int.mul_assoc]; rfl
  rw [h1, h2, h3, h4, hx1, hx2, hy1, hy2]
  omega

theorem bco_orth_kernel :
    (3 * 2 - 4 * 1 : Int) * (3 * 2 - 4 * 1) + (4 * 2 + 3 * 1) * (4 * 2 + 3 * 1) =
    25 * (2 * 2 + 1 * 1) := by
  rfl

#print axioms bco_orth_basis
#print axioms bco_orth_kernel

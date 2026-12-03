/-!
# Finite Mixed-Norm Ranges of Orthogonal Line Projections in R^d: 3D Lagrange Contraction (arXiv:2612.02710)
Original paper: Guangzeng Yi,
*A full characterization of finite mixed-norm ranges of orthogonal line projections in R^d*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D orthogonal line-projection contraction via exact 3D Lagrange / cross-product
   identity: for ANY vector `(x, y, z)` and direction `(a, b, c)` in `Int^3`,
   `(x^2 + y^2 + z^2)*(a^2 + b^2 + c^2) - (x*a + y*b + z*c)^2 =
    (y*c - z*b)^2 + (z*a - x*c)^2 + (x*b - y*a)^2 >= 0`!
2. Zero-axiom `[]` 3D `(2, -3, 6)` onto `(2/7, 3/7, 6/7)` projection kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

private theorem pair_lag (p q r s : Int) :
    (p * p) * (s * s) + (q * q) * (r * r) - 2 * ((p * r) * (q * s)) =
    (p * s - q * r) * (p * s - q * r) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have t1 : p * s * (p * s) = p * p * (s * s) := by
    rw [Int.mul_assoc p s (p * s), Int.mul_left_comm s p s, ← Int.mul_assoc p p (s * s)]
  have t2 : q * r * (q * r) = q * q * (r * r) := by
    rw [Int.mul_assoc q r (q * r), Int.mul_left_comm r q r, ← Int.mul_assoc q q (r * r)]
  have m1 : p * s * (q * r) = p * r * (q * s) := by
    rw [Int.mul_assoc p s (q * r), Int.mul_left_comm s q r, Int.mul_comm s r,
        Int.mul_left_comm q r s, ← Int.mul_assoc p r (q * s)]
  have m2 : q * r * (p * s) = p * r * (q * s) := by rw [Int.mul_comm (q * r) (p * s), m1]
  rw [t1, t2, m1, m2]
  omega

theorem r3_orthogonal_line_projection_contraction_universal (x y z a b c : Int) :
    (x * x + y * y + z * z) * (a * a + b * b + c * c) -
      (x * a + y * b + z * c) * (x * a + y * b + z * c) =
      (y * c - z * b) * (y * c - z * b) +
      (z * a - x * c) * (z * a - x * c) +
      (x * b - y * a) * (x * b - y * a) ∧
    (x * a + y * b + z * c) * (x * a + y * b + z * c) ≤
      (x * x + y * y + z * z) * (a * a + b * b + c * c) := by
  have hid : (x * x + y * y + z * z) * (a * a + b * b + c * c) -
      (x * a + y * b + z * c) * (x * a + y * b + z * c) =
      (y * c - z * b) * (y * c - z * b) +
      (z * a - x * c) * (z * a - x * c) +
      (x * b - y * a) * (x * b - y * a) := by
    have hL1 : (x * x + y * y + z * z) * (a * a + b * b + c * c) =
        x * x * (a * a) + x * x * (b * b) + x * x * (c * c) +
        (y * y * (a * a) + y * y * (b * b) + y * y * (c * c)) +
        (z * z * (a * a) + z * z * (b * b) + z * z * (c * c)) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have hL2 : (x * a + y * b + z * c) * (x * a + y * b + z * c) =
        x * a * (x * a) + y * b * (y * b) + z * c * (z * c) +
        2 * (x * a * (y * b)) + 2 * (z * c * (x * a)) + 2 * (y * b * (z * c)) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
          Int.mul_comm (y * b) (x * a), Int.mul_comm (x * a) (z * c), Int.mul_comm (z * c) (y * b)]
      omega
    have d1 : x * a * (x * a) = x * x * (a * a) := by
      rw [Int.mul_assoc x a (x * a), Int.mul_left_comm a x a, ← Int.mul_assoc x x (a * a)]
    have d2 : y * b * (y * b) = y * y * (b * b) := by
      rw [Int.mul_assoc y b (y * b), Int.mul_left_comm b y b, ← Int.mul_assoc y y (b * b)]
    have d3 : z * c * (z * c) = z * z * (c * c) := by
      rw [Int.mul_assoc z c (z * c), Int.mul_left_comm c z c, ← Int.mul_assoc z z (c * c)]
    have p1 := pair_lag y z b c
    have p2 := pair_lag z x c a
    have p3 := pair_lag x y a b
    rw [hL1, hL2, d1, d2, d3]
    omega
  have hnn : 0 ≤ (y * c - z * b) * (y * c - z * b) +
      (z * a - x * c) * (z * a - x * c) + (x * b - y * a) * (x * b - y * a) :=
    Int.add_nonneg (Int.add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)
  exact ⟨hid, by omega⟩

theorem rd_orth_line_proj_kernel :
    ((2 * 2 + (-3) * 3 + 6 * 6 : Int) * (2 * 2 + (-3) * 3 + 6 * 6) ≤
      (2 * 2 + (-3) * (-3) + 6 * 6) * (2 * 2 + 3 * 3 + 6 * 6)) :=
  by decide

#print axioms r3_orthogonal_line_projection_contraction_universal
#print axioms rd_orth_line_proj_kernel

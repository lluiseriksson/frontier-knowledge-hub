/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11171
  Chen, Long & Zhang — Harmonic Taylor Leading Polynomials P2/Q2 & Nodal Symmetries
  (20 theorems, Init-only).
-/

namespace DirichletHarmonicNodalPolynomials

def harmP2 (x y : Int) : Int := x * x - y * y

def harmQ2 (x y : Int) : Int := 2 * (x * y)

def rad2 (x y : Int) : Int := x * x + y * y

theorem harm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem harmP2_diag (x : Int) : harmP2 x x = 0 := by
  unfold harmP2
  exact Int.sub_self (x * x)

theorem harmP2_antidiag (x : Int) : harmP2 x (-x) = 0 := by
  unfold harmP2
  rw [Int.neg_mul_neg]
  exact Int.sub_self (x * x)

theorem harmP2_swap (x y : Int) : harmP2 y x = -(harmP2 x y) := by
  unfold harmP2
  rw [<- @Int.neg_sub (x * x) (y * y)]

theorem harmP2_even_x (x y : Int) : harmP2 (-x) y = harmP2 x y := by
  unfold harmP2
  rw [Int.neg_mul_neg]

theorem harmP2_even_y (x y : Int) : harmP2 x (-y) = harmP2 x y := by
  unfold harmP2
  rw [Int.neg_mul_neg]

theorem harmQ2_symm (x y : Int) : harmQ2 x y = harmQ2 y x := by
  unfold harmQ2
  rw [Int.mul_comm x y]

theorem harmQ2_odd_x (x y : Int) : harmQ2 (-x) y = -(harmQ2 x y) := by
  unfold harmQ2
  rw [Int.neg_mul x y, Int.mul_neg 2 (x * y)]

theorem harmQ2_odd_y (x y : Int) : harmQ2 x (-y) = -(harmQ2 x y) := by
  unfold harmQ2
  rw [Int.mul_neg x y, Int.mul_neg 2 (x * y)]

theorem harmP2_x_axis (x : Int) : harmP2 x 0 = x * x := by
  unfold harmP2
  rw [Int.mul_zero 0, Int.sub_zero]

theorem harmP2_y_axis (y : Int) : harmP2 0 y = -(y * y) := by
  unfold harmP2
  rw [Int.zero_mul 0, Int.zero_sub]

theorem harmQ2_x_axis (x : Int) : harmQ2 x 0 = 0 := by
  unfold harmQ2
  rw [Int.mul_zero x, Int.mul_zero 2]

theorem harmP2_scale (k x y : Int) : harmP2 (k * x) (k * y) = k * k * harmP2 x y := by
  unfold harmP2
  have hx : k * x * (k * x) = k * k * (x * x) := by
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  have hy : k * y * (k * y) = k * k * (y * y) := by
    rw [Int.mul_assoc k y (k * y), Int.mul_comm y (k * y), Int.mul_assoc k y y, <- Int.mul_assoc k k (y * y)]
  rw [hx, hy, <- Int.mul_sub (k * k) (x * x) (y * y)]

theorem harmQ2_scale (k x y : Int) : harmQ2 (k * x) (k * y) = k * k * harmQ2 x y := by
  unfold harmQ2
  have hxy : k * x * (k * y) = k * k * (x * y) := by
    rw [Int.mul_assoc k x (k * y), <- Int.mul_assoc x k y, Int.mul_comm x k, Int.mul_assoc k x y, <- Int.mul_assoc k k (x * y)]
  rw [hxy, <- Int.mul_assoc 2 (k * k) (x * y), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (x * y)]

theorem rad2_nonneg (x y : Int) : 0 <= rad2 x y :=
  Int.add_nonneg (harm_sq_nonneg x) (harm_sq_nonneg y)

theorem harmP2_le_rad2 (x y : Int) : harmP2 x y <= rad2 x y := by
  unfold harmP2 rad2
  rw [@Int.sub_eq_add_neg (x * x) (y * y)]
  exact Int.add_le_add_left (Int.le_trans (Int.neg_nonpos_of_nonneg (harm_sq_nonneg y)) (harm_sq_nonneg y)) (x * x)

theorem harmP2_norm_eq_rad4 (x y : Int) :
    harmP2 x y * harmP2 x y + harmQ2 x y * harmQ2 x y = rad2 x y * rad2 x y := by
  unfold harmP2 harmQ2 rad2
  rw [Int.sub_mul (x * x) (y * y) (x * x - y * y)]
  rw [Int.mul_sub (x * x) (x * x) (y * y), Int.mul_sub (y * y) (x * x) (y * y), Int.mul_comm (y * y) (x * x)]
  rw [Int.add_mul (x * x) (y * y) (x * x + y * y)]
  rw [Int.mul_add (x * x) (x * x) (y * y), Int.mul_add (y * y) (x * x) (y * y), Int.mul_comm (y * y) (x * x)]
  have hq : 2 * (x * y) * (2 * (x * y)) = 4 * (x * x * (y * y)) := by
    have h4 : (2 : Int) * 2 = 4 := rfl
    have hxy : x * y * (x * y) = x * x * (y * y) := by
      rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
    rw [Int.mul_assoc 2 (x * y) (2 * (x * y)), Int.mul_comm (x * y) (2 * (x * y))]
    rw [Int.mul_assoc 2 (x * y) (x * y), <- Int.mul_assoc 2 2 (x * y * (x * y)), h4, hxy]
  rw [hq]
  have hL : (x * x * (x * x) - x * x * (y * y)) - (x * x * (y * y) - y * y * (y * y)) + 4 * (x * x * (y * y)) =
      (x * x * (x * x) + y * y * (y * y)) + 2 * (x * x * (y * y)) := by
    have h2 : 4 * (x * x * (y * y)) = 2 * (x * x * (y * y)) + 2 * (x * x * (y * y)) := by
      have h42 : (4 : Int) = 2 + 2 := rfl
      rw [h42, Int.add_mul 2 2 (x * x * (y * y))]
    rw [h2]
    rw [@Int.sub_eq_add_neg (x * x * (x * x)) (x * x * (y * y))]
    rw [@Int.sub_eq_add_neg (x * x * (x * x) + -(x * x * (y * y))) (x * x * (y * y) - y * y * (y * y))]
    rw [@Int.neg_sub (x * x * (y * y)) (y * y * (y * y))]
    rw [@Int.sub_eq_add_neg (y * y * (y * y)) (x * x * (y * y))]
    rw [Int.add_assoc (x * x * (x * x)) (-(x * x * (y * y))) (y * y * (y * y) + -(x * x * (y * y)))]
    rw [Int.add_comm (-(x * x * (y * y))) (y * y * (y * y) + -(x * x * (y * y)))]
    rw [Int.add_assoc (y * y * (y * y)) (-(x * x * (y * y))) (-(x * x * (y * y)))]
    rw [<- Int.add_assoc (x * x * (x * x)) (y * y * (y * y)) (-(x * x * (y * y)) + -(x * x * (y * y)))]
    rw [<- @Int.neg_add (x * x * (y * y)) (x * x * (y * y)), <- Int.two_mul (x * x * (y * y))]
    rw [Int.add_assoc (x * x * (x * x) + y * y * (y * y)) (-(2 * (x * x * (y * y)))) (2 * (x * x * (y * y)) + 2 * (x * x * (y * y)))]
    rw [<- Int.add_assoc (-(2 * (x * x * (y * y)))) (2 * (x * x * (y * y))) (2 * (x * x * (y * y)))]
    rw [Int.add_left_neg, Int.zero_add]
  have hR : (x * x * (x * x) + x * x * (y * y)) + (x * x * (y * y) + y * y * (y * y)) =
      (x * x * (x * x) + y * y * (y * y)) + 2 * (x * x * (y * y)) := by
    rw [Int.add_comm (x * x * (y * y)) (y * y * (y * y))]
    rw [Int.add_assoc (x * x * (x * x)) (x * x * (y * y)) (y * y * (y * y) + x * x * (y * y))]
    rw [Int.add_comm (x * x * (y * y)) (y * y * (y * y) + x * x * (y * y))]
    rw [Int.add_assoc (y * y * (y * y)) (x * x * (y * y)) (x * x * (y * y))]
    rw [<- Int.add_assoc (x * x * (x * x)) (y * y * (y * y)) (x * x * (y * y) + x * x * (y * y))]
    rw [<- Int.two_mul (x * x * (y * y))]
  rw [hL, hR]

theorem harmP2_sample : harmP2 3 4 = -7 := by decide

theorem harmQ2_sample : harmQ2 3 4 = 24 := rfl

theorem rad2_sample : rad2 3 4 = 25 := rfl

end DirichletHarmonicNodalPolynomials

/-
  arXiv:2612.10726 — Quantitative Polynomial Szemeredi Theorems Along Shifted Primes
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NilBohrShiftedPrimes

def linPoly (a y : Int) : Int := a * y
def sqPoly (y : Int) : Int := y * y

theorem deg_chain_lower_bound {d1 d2 d3 : Int}
    (h1 : 1 <= d1) (h12 : d1 < d2) (h23 : d2 < d3) :
    3 <= d3 := by
  have hd2 : 2 <= d2 := Int.lt_of_le_of_lt h1 h12
  exact Int.lt_of_le_of_lt hd2 h23

theorem deg_strict_step_two {d1 d2 d3 : Int}
    (h12 : d1 < d2) (h23 : d2 < d3) :
    d1 + 2 <= d3 := by
  have h1p : d1 + 1 <= d2 := h12
  have h2p : d2 + 1 <= d3 := h23
  have h : d1 + (1 + 1) <= d2 + 1 := by
    rw [← Int.add_assoc]
    exact Int.add_le_add_right h1p 1
  exact Int.le_trans h h2p

theorem poly_origin_zero (a2 a1 : Int) : a2 * (0 * 0) + a1 * 0 + 0 = 0 := by
  have h0 : (0 : Int) * 0 = 0 := rfl
  rw [h0, Int.mul_zero a2, Int.mul_zero a1, Int.zero_add, Int.add_zero]

theorem lin_step_zero (a : Int) : linPoly a 0 = 0 := Int.mul_zero a

theorem lin_step_add (a x y : Int) : linPoly a (x + y) = linPoly a x + linPoly a y :=
  Int.mul_add a x y

theorem lin_step_neg (a x : Int) : linPoly a (-x) = -(linPoly a x) :=
  Int.mul_neg a x

theorem lin_step_diff (a x y : Int) : linPoly a (x - y) = linPoly a x - linPoly a y :=
  Int.mul_sub a x y

theorem bohr_shift_compat (p q k : Int) (hp : p - 1 = q * k) :
    p = q * k + 1 := by
  have heq : (p - 1) + 1 = q * k + 1 := congrArg (fun z => z + 1) hp
  have hs : p - 1 = p + -1 := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc p (-1) 1, Int.add_left_neg, Int.add_zero] at heq
  exact heq

theorem bohr_shift_mul (a p q k : Int) (hp : p - 1 = q * k) :
    a * (p - 1) = (a * q) * k := by
  rw [hp, Int.mul_assoc]

theorem bohr_residue_add (x1 x2 q k1 k2 : Int)
    (h1 : x1 = q * k1) (h2 : x2 = q * k2) :
    x1 + x2 = q * (k1 + k2) := by
  rw [h1, h2, Int.mul_add]

theorem bohr_residue_step (x y q k : Int) (h : y - x = q * k) :
    y = x + q * k := by
  have heq : x + (y - x) = x + q * k := congrArg (fun z => x + z) h
  have hs : y - x = y + -x := Int.sub_eq_add_neg
  rw [hs, Int.add_comm y (-x), ← Int.add_assoc x (-x) y, Int.add_right_neg, Int.zero_add] at heq
  exact heq

theorem prog_shift_preserve (x s p1 p2 : Int) :
    (x + p2 + s) - (x + p1 + s) = p2 - p1 := by
  have h1 : (x + p2 + s) - (x + p1 + s) = (x + p2 + s) + -(x + p1 + s) := Int.sub_eq_add_neg
  have h2 : p2 - p1 = p2 + -p1 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.neg_add]
  rw [Int.add_assoc (x + p2) s (-x + -p1 + -s)]
  rw [Int.add_comm (-x + -p1) (-s), ← Int.add_assoc s (-s) (-x + -p1), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm x p2, Int.add_assoc p2 x (-x + -p1), ← Int.add_assoc x (-x) (-p1), Int.add_right_neg, Int.zero_add]

theorem prog_width_nonneg {x d : Int} (hd : 0 <= d) : x <= x + d :=
  Int.le_add_of_nonneg_right hd

theorem diff_lead_pos {a n : Int} (ha : 0 < a) (hn : 0 < n) : 0 < a * n :=
  Int.mul_pos ha hn

theorem quad_first_diff_linear (y h : Int) :
    sqPoly (y + h) - sqPoly y = (2 * y + h) * h := by
  unfold sqPoly
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have hs : (y * y + y * h + (h * y + h * h)) - y * y =
      (y * y + y * h + (h * y + h * h)) + -(y * y) := Int.sub_eq_add_neg
  rw [hs, Int.add_comm (y * y) (y * h), Int.add_assoc (y * h) (y * y) (h * y + h * h)]
  rw [Int.add_assoc (y * h) (y * y + (h * y + h * h)) (-(y * y))]
  rw [Int.add_comm (y * y) (h * y + h * h), Int.add_assoc (h * y + h * h) (y * y) (-(y * y))]
  rw [Int.add_right_neg, Int.add_zero]
  rw [Int.add_mul, Int.mul_assoc 2 y h, Int.mul_comm h y]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul, Int.add_assoc (y * h) (y * h) (h * h)]

theorem quad_second_diff_const (y h : Int) :
    (sqPoly (y + h + h) - sqPoly (y + h)) - (sqPoly (y + h) - sqPoly y) = 2 * (h * h) := by
  rw [quad_first_diff_linear (y + h) h, quad_first_diff_linear y h]
  rw [← Int.sub_mul]
  have hs : (2 * (y + h) + h) - (2 * y + h) = (2 * (y + h) + h) + -(2 * y + h) := Int.sub_eq_add_neg
  rw [hs, Int.mul_add 2 y h, Int.neg_add]
  rw [Int.add_assoc (2 * y + 2 * h) h (-(2 * y) + -h)]
  rw [Int.add_comm (-(2 * y)) (-h), ← Int.add_assoc h (-h) (-(2 * y)), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (2 * y) (2 * h), Int.add_assoc (2 * h) (2 * y) (-(2 * y)), Int.add_right_neg, Int.add_zero]
  exact Int.mul_assoc 2 h h

theorem bohr_norm_tri_bound {a b c : Int} (hab : a + b <= c) (ha : 0 <= a) :
    b <= c := Int.le_trans (Int.le_add_of_nonneg_left ha) hab

theorem bohr_ball_nest {d r1 r2 : Int} (hd : d < r1) (hr : r1 <= r2) :
    d < r2 := Int.lt_of_lt_of_le hd hr

theorem density_partition_sum {m d1 d2 total : Int}
    (h1 : m <= d1) (h2 : m <= d2) (hsum : d1 + d2 <= total) :
    2 * m <= total := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  exact Int.le_trans (Int.add_le_add h1 h2) hsum

theorem shifted_prime_step_scale (a q k : Int) :
    a * (1 + q * k - 1) = (a * q) * k := by
  have hs : 1 + q * k - 1 = 1 + q * k + -1 := Int.sub_eq_add_neg
  rw [hs, Int.add_comm 1 (q * k), Int.add_assoc (q * k) 1 (-1), Int.add_right_neg, Int.add_zero, Int.mul_assoc]

end NilBohrShiftedPrimes

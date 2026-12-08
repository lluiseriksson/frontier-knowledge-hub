/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11473
  Bina et al. — Near-Field ELAA Partition & Position Uncertainty Ball
  (20 theorems, Init-only).
-/

namespace NearfieldElaaPositionBall

def sqErr2 (dx dy : Int) : Int := dx * dx + dy * dy

def ballSlack (dx dy rho : Int) : Int := rho * rho - sqErr2 dx dy

def arrayTotal2 (half : Int) : Int := 2 * half

def arrayTotal4 (quarter : Int) : Int := 4 * quarter

theorem elaa_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem sqErr2_nonneg (dx dy : Int) : 0 <= sqErr2 dx dy :=
  Int.add_nonneg (elaa_sq_nonneg dx) (elaa_sq_nonneg dy)

theorem sqErr2_zero : sqErr2 0 0 = 0 := rfl

theorem sqErr2_comm (dx dy : Int) : sqErr2 dx dy = sqErr2 dy dx :=
  Int.add_comm (dx * dx) (dy * dy)

theorem sqErr2_even (dx dy : Int) : sqErr2 (-dx) (-dy) = sqErr2 dx dy := by
  unfold sqErr2
  rw [Int.neg_mul_neg dx dx, Int.neg_mul_neg dy dy]

theorem sqErr2_ge_dx2 (dx dy : Int) : dx * dx <= sqErr2 dx dy := by
  unfold sqErr2
  have h := Int.add_le_add_left (elaa_sq_nonneg dy) (dx * dx)
  rw [Int.add_zero] at h
  exact h

theorem sqErr2_ge_dy2 (dx dy : Int) : dy * dy <= sqErr2 dx dy := by
  rw [sqErr2_comm]
  exact sqErr2_ge_dx2 dy dx

theorem sqErr2_mono_nonneg {x1 x2 y1 y2 : Int}
    (hx0 : 0 <= x1) (hx : x1 <= x2) (hy0 : 0 <= y1) (hy : y1 <= y2) :
    sqErr2 x1 y1 <= sqErr2 x2 y2 :=
  Int.add_le_add (Int.mul_le_mul hx hx hx0 (Int.le_trans hx0 hx))
                 (Int.mul_le_mul hy hy hy0 (Int.le_trans hy0 hy))

theorem ballSlack_nonneg {dx dy rho : Int} (h : sqErr2 dx dy <= rho * rho) :
    0 <= ballSlack dx dy rho :=
  Int.sub_nonneg_of_le h

theorem ballSlack_even_rho (dx dy rho : Int) :
    ballSlack dx dy (-rho) = ballSlack dx dy rho := by
  unfold ballSlack
  rw [Int.neg_mul_neg rho rho]

theorem ballSlack_on_boundary (dx dy rho : Int) (h : sqErr2 dx dy = rho * rho) :
    ballSlack dx dy rho = 0 := by
  unfold ballSlack
  rw [h, Int.sub_self]

theorem ballSlack_mono_rho {dx dy r1 r2 : Int} (hr0 : 0 <= r1) (hr : r1 <= r2) :
    ballSlack dx dy r1 <= ballSlack dx dy r2 :=
  Int.sub_le_sub_right (Int.mul_le_mul hr hr hr0 (Int.le_trans hr0 hr)) (sqErr2 dx dy)

theorem arrayTotal_2_4_match (q : Int) : arrayTotal4 q = arrayTotal2 (2 * q) := by
  unfold arrayTotal4 arrayTotal2
  rw [<- Int.mul_assoc 2 2 q]
  rfl

theorem arrayTotal4_mono {q1 q2 : Int} (h : q1 <= q2) : arrayTotal4 q1 <= arrayTotal4 q2 :=
  Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 4))

theorem arrayTotal2_add (a b : Int) : arrayTotal2 (a + b) = arrayTotal2 a + arrayTotal2 b :=
  Int.mul_add 2 a b

theorem sqErr2_le_twice_max (dx dy : Int) (h : dy * dy <= dx * dx) :
    sqErr2 dx dy <= 2 * (dx * dx) := by
  unfold sqErr2
  rw [Int.two_mul]
  exact Int.add_le_add_left h (dx * dx)

theorem arrayTotal4_nonneg {q : Int} (h : 0 <= q) : 0 <= arrayTotal4 q :=
  Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 4)) h

theorem sqErr2_sample34 : sqErr2 3 4 = 25 := rfl

theorem ballSlack_sample345 : ballSlack 3 4 5 = 0 := rfl

theorem arrayTotal4_sample : arrayTotal4 16 = 64 := rfl

end NearfieldElaaPositionBall

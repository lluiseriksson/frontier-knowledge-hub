/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11449
  Mier-Alonso, Rodríguez & Herrero — Myers-Perry Binary Ergoregion Axis Bounds
  (20 theorems, Init-only).
-/

namespace MyersPerryErgoregionAxisBounds

def dMid2 (a b : Int) : Int := 2 + (a * a + b * b)

def dAx2 (a b : Int) : Int := 2 + 2 * (a * b)

def wSum2 (a b : Int) : Int := 2 * a + (1 - a + b) + (1 - a - b)

theorem mp_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem sq_diff_ident (a b : Int) :
    (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [@Int.sub_eq_add_neg a b, Int.add_mul a (-b) (a + -b), @Int.mul_add a a (-b), @Int.mul_add (-b) a (-b)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul b b, Int.neg_neg, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b)]
  rw [<- Int.add_assoc (-(a * b)) (-(a * b)) (b * b), Int.add_comm (-(a * b) + -(a * b)) (b * b)]
  rw [<- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem dMid2_eq_dAx2_plus_sq (a b : Int) :
    dMid2 a b = dAx2 a b + (a - b) * (a - b) := by
  unfold dMid2 dAx2
  rw [sq_diff_ident a b]
  rw [Int.add_assoc 2 (2 * (a * b)) ((a * a + b * b) - 2 * (a * b))]
  rw [Int.add_comm (2 * (a * b)) ((a * a + b * b) - 2 * (a * b)), Int.sub_add_cancel]

theorem dMid2_ge_dAx2 (a b : Int) : dAx2 a b <= dMid2 a b := by
  rw [dMid2_eq_dAx2_plus_sq]
  have ha := Int.add_le_add_left (mp_sq_nonneg (a - b)) (dAx2 a b)
  rw [Int.add_zero] at ha
  exact ha

theorem dMid2_eq_dAx2_at_diag (a : Int) : dMid2 a a = dAx2 a a := by
  rw [dMid2_eq_dAx2_plus_sq, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem dMid2_ge_two (a b : Int) : 2 <= dMid2 a b := by
  unfold dMid2
  have ha := Int.add_le_add_left (Int.add_nonneg (mp_sq_nonneg a) (mp_sq_nonneg b)) 2
  rw [Int.add_zero] at ha
  exact ha

theorem dMid2_symm (a b : Int) : dMid2 a b = dMid2 b a := by
  unfold dMid2
  rw [Int.add_comm (a * a) (b * b)]

theorem dAx2_comm (a b : Int) : dAx2 a b = dAx2 b a := by
  unfold dAx2
  rw [Int.mul_comm a b]

theorem dAx2_nonneg_same_sign {a b : Int} (h : 0 <= a * b) : 2 <= dAx2 a b := by
  unfold dAx2
  have ha := Int.add_le_add_left (Int.mul_nonneg (by decide : (0 : Int) <= 2) h) 2
  rw [Int.add_zero] at ha
  exact ha

theorem dAx2_zero_a (b : Int) : dAx2 0 b = 2 := by
  unfold dAx2
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem wSum2_eq_two (a b : Int) : wSum2 a b = 2 := by
  unfold wSum2
  have hb : (1 - a + b) + (1 - a - b) = (1 - a) + (1 - a) := by
    rw [@Int.sub_eq_add_neg (1 - a) b]
    rw [Int.add_assoc (1 - a) b ((1 - a) + -b), Int.add_comm (1 - a) (-b)]
    rw [<- Int.add_assoc b (-b) (1 - a), Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc (2 * a) (1 - a + b) (1 - a - b), hb]
  rw [<- Int.two_mul (1 - a), <- Int.mul_add 2 a (1 - a)]
  rw [Int.add_comm a (1 - a), Int.sub_add_cancel 1 a, Int.mul_one]

theorem vertex_wp_nonneg {a b : Int} (h : a - 1 <= b) : 0 <= 1 - a + b := by
  have ha := Int.sub_nonneg_of_le h
  rw [@Int.sub_eq_add_neg b (a - 1), @Int.sub_eq_add_neg a 1, @Int.neg_add a (-1), Int.neg_neg] at ha
  rw [Int.add_comm (-a) 1, <- @Int.sub_eq_add_neg 1 a, Int.add_comm b (1 - a)] at ha
  exact ha

theorem vertex_wm_nonneg {a b : Int} (h : a + b <= 1) : 0 <= 1 - a - b := by
  have hs := Int.sub_nonneg_of_le h
  rw [@Int.sub_eq_add_neg 1 (a + b), @Int.neg_add a b, <- Int.add_assoc 1 (-a) (-b)] at hs
  rw [<- @Int.sub_eq_add_neg 1 a, <- @Int.sub_eq_add_neg (1 - a) b] at hs
  exact hs

theorem spin_j1_pos {a b : Int} (h : b < a) : 0 < a - b := Int.sub_pos_of_lt h

theorem spin_j1_lt_one {a b : Int} (h : a - b < 2) : a - b < 2 := h

theorem dMid2_even_a (a b : Int) : dMid2 (-a) b = dMid2 a b := by
  unfold dMid2
  rw [Int.neg_mul_neg]

theorem dMid2_even_b (a b : Int) : dMid2 a (-b) = dMid2 a b := by
  unfold dMid2
  rw [Int.neg_mul_neg]

theorem dMid2_sample : dMid2 1 3 = 12 := rfl

theorem dAx2_sample : dAx2 1 3 = 8 := rfl

theorem wSum2_sample : wSum2 5 7 = 2 := rfl

end MyersPerryErgoregionAxisBounds

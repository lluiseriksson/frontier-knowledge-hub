/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11445
  Tkačik — Homeostatic Control Tracking Error & Push-Pull Balance
  (20 theorems, Init-only).
-/

namespace HomeostaticTrackingErrorBounds

def trackErr (x x0 : Int) : Int := (x - x0) * (x - x0)

def homeoDrift (k x s up ud : Int) : Int := -(k * x) + s + up - ud

def obsGap (x sig eta : Int) : Int := (x + sig * eta) - x

theorem ht_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem trackErr_nonneg (x x0 : Int) : 0 <= trackErr x x0 := ht_sq_nonneg _

theorem trackErr_zero_setpoint (x : Int) : trackErr x 0 = x * x := by
  unfold trackErr
  rw [Int.sub_zero]

theorem trackErr_exact (x : Int) : trackErr x x = 0 := by
  unfold trackErr
  rw [Int.sub_self, Int.mul_zero]

theorem trackErr_symm (x x0 : Int) : trackErr x x0 = trackErr x0 x := by
  unfold trackErr
  rw [<- Int.neg_mul_neg (x - x0) (x - x0), Int.neg_sub]

theorem trackErr_shift (x x0 c : Int) : trackErr (x + c) (x0 + c) = trackErr x x0 := by
  unfold trackErr
  rw [Int.add_sub_add_right x c x0]

theorem trackErr_sum_avg2 (a b x0 : Int) :
    trackErr a x0 + trackErr b x0 = trackErr (a + b) (2 * x0) - 2 * ((a - x0) * (b - x0)) := by
  unfold trackErr
  have hdiff : (a + b) - 2 * x0 = (a - x0) + (b - x0) := by
    rw [Int.two_mul x0, @Int.sub_eq_add_neg (a + b) (x0 + x0), @Int.neg_add x0 x0]
    rw [Int.add_assoc a b (-x0 + -x0), Int.add_comm b (-x0 + -x0)]
    rw [Int.add_assoc (-x0) (-x0) b, Int.add_comm (-x0) b, <- Int.add_assoc a (-x0) (b + -x0)]
    rw [<- @Int.sub_eq_add_neg a x0, <- @Int.sub_eq_add_neg b x0]
  rw [hdiff, Int.add_mul (a - x0) (b - x0) ((a - x0) + (b - x0))]
  rw [@Int.mul_add (a - x0) (a - x0) (b - x0), @Int.mul_add (b - x0) (a - x0) (b - x0)]
  rw [Int.mul_comm (b - x0) (a - x0)]
  let p := (a - x0) * (a - x0)
  let q := (b - x0) * (b - x0)
  let c := (a - x0) * (b - x0)
  change p + q = (p + c + (c + q)) - 2 * c
  rw [Int.add_assoc p c (c + q), <- Int.add_assoc c c q, <- Int.two_mul c]
  rw [Int.add_comm (2 * c) q, <- Int.add_assoc p q (2 * c), Int.add_sub_cancel]

theorem trackErr_avg_gap_nonneg (a b : Int) :
    0 <= 2 * (a * a + b * b) - (a + b) * (a + b) := by
  have hs : (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
    rw [@Int.sub_eq_add_neg a b, Int.add_mul a b (a + b), @Int.mul_add a a b, @Int.mul_add b a b]
    rw [Int.add_mul a (-b) (a + -b), @Int.mul_add a a (-b), @Int.mul_add (-b) a (-b)]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul b b, Int.neg_neg, Int.mul_comm b a]
    have h1 : (a * a + a * b) + (a * b + b * b) = (a * a + b * b) + (a * b + a * b) := by
      rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
      rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
    have h2 : (a * a + -(a * b)) + (-(a * b) + b * b) = (a * a + b * b) + (-(a * b) + -(a * b)) := by
      rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
      rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [h1, h2]
    rw [Int.add_assoc (a * a + b * b) (a * b + a * b), Int.add_comm (a * a + b * b) (-(a * b) + -(a * b))]
    rw [<- Int.add_assoc (a * b + a * b) (-(a * b) + -(a * b)) (a * a + b * b)]
    rw [<- @Int.neg_add (a * b) (a * b), Int.add_right_neg, Int.zero_add, <- Int.two_mul (a * a + b * b)]
  have hnn : 0 <= (a - b) * (a - b) := ht_sq_nonneg (a - b)
  rw [<- hs, Int.add_comm ((a + b) * (a + b)) ((a - b) * (a - b)), Int.add_sub_cancel]
  exact hnn

theorem homeoDrift_balance (k x s u : Int) (hx : k * x = s) :
    homeoDrift k x s u u = 0 := by
  unfold homeoDrift
  rw [hx, Int.add_left_neg, Int.zero_add, Int.sub_self]

theorem homeoDrift_zero_drive (k : Int) : homeoDrift k 0 0 0 0 = 0 := by
  unfold homeoDrift
  rw [Int.mul_zero, Int.neg_zero, Int.add_zero, Int.add_zero, Int.sub_zero]

theorem homeoDrift_mono_up {k x s u1 u2 ud : Int} (h : u1 <= u2) :
    homeoDrift k x s u1 ud <= homeoDrift k x s u2 ud :=
  Int.sub_le_sub_right (Int.add_le_add_left h (-(k * x) + s)) ud

theorem homeoDrift_anti_ud {k x s up d1 d2 : Int} (h : d1 <= d2) :
    homeoDrift k x s up d2 <= homeoDrift k x s up d1 :=
  Int.sub_le_sub_left h _

theorem homeoDrift_anti_x {k x1 x2 s up ud : Int} (hk : 0 <= k) (hx : x1 <= x2) :
    homeoDrift k x2 s up ud <= homeoDrift k x1 s up ud :=
  Int.sub_le_sub_right
    (Int.add_le_add_right
      (Int.add_le_add_right (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hx hk)) s) up) ud

theorem obsGap_eq_noise (x sig eta : Int) : obsGap x sig eta = sig * eta := by
  unfold obsGap
  rw [Int.add_comm x (sig * eta), Int.add_sub_cancel]

theorem obsGap_zero_sig (x eta : Int) : obsGap x 0 eta = 0 := by
  rw [obsGap_eq_noise, Int.zero_mul]

theorem obsGap_zero_eta (x sig : Int) : obsGap x sig 0 = 0 := by
  rw [obsGap_eq_noise, Int.mul_zero]

theorem trackErr_scale_two (x x0 : Int) : trackErr (2 * x) (2 * x0) = 4 * trackErr x x0 := by
  unfold trackErr
  rw [<- Int.mul_sub 2 x x0, Int.mul_assoc 2 (x - x0) (2 * (x - x0))]
  rw [Int.mul_comm (x - x0) (2 * (x - x0)), Int.mul_assoc 2 (x - x0) (x - x0)]
  rw [<- Int.mul_assoc 2 2 ((x - x0) * (x - x0))]
  rfl

theorem trackErr_sample : trackErr 7 3 = 16 := rfl

theorem homeoDrift_sample : homeoDrift 2 3 1 5 0 = 0 := rfl

theorem obsGap_sample : obsGap 10 3 2 = 6 := rfl

end HomeostaticTrackingErrorBounds

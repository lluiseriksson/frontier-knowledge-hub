/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11072
  Cheng et al. — Granular Ball Parallel-Axis Scatter & ED Inflation Bounds
  (20 theorems, Init-only).
-/

namespace GranularBallParallelAxis

def ballVar2 (a b : Int) : Int := (a - b) * (a - b)

def pairSpread2 (a b x : Int) : Int := (a - x) * (a - x) + (b - x) * (b - x)

def edScale (d beta s u : Int) : Int := d * (u + beta * s)

theorem gb_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem gb_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem gb_sqAdd_expand (a b : Int) : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem pairSpread2_parallel_axis (a b x : Int) :
    2 * pairSpread2 a b x = ballVar2 a b + ((a + b) - 2 * x) * ((a + b) - 2 * x) := by
  unfold pairSpread2 ballVar2
  have hc : (a + b) - 2 * x = (a - x) + (b - x) := by
    rw [Int.two_mul x]
    rw [@Int.sub_eq_add_neg (a + b) (x + x), @Int.neg_add x x]
    rw [Int.add_assoc a b (-x + -x), Int.add_comm b (-x + -x)]
    rw [Int.add_assoc (-x) (-x) b, Int.add_comm (-x) b]
    rw [<- Int.add_assoc a (-x) (b + -x), <- @Int.sub_eq_add_neg a x, <- @Int.sub_eq_add_neg b x]
  have hd : a - b = (a - x) - (b - x) := by
    rw [@Int.sub_eq_add_neg (a - x) (b - x), @Int.sub_eq_add_neg b x, @Int.neg_add b (-x), Int.neg_neg]
    rw [@Int.sub_eq_add_neg a x, Int.add_assoc a (-x) (-b + x), Int.add_comm (-b) x]
    rw [<- Int.add_assoc (-x) x (-b), Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg a b]
  rw [hc, hd, gb_sqSub_expand (a - x) (b - x), gb_sqAdd_expand (a - x) (b - x)]
  rw [@Int.sub_eq_add_neg ((a - x) * (a - x) + (b - x) * (b - x)) (2 * ((a - x) * (b - x)))]
  rw [Int.add_assoc _ (-(2 * ((a - x) * (b - x)))) _]
  rw [Int.add_comm ((a - x) * (a - x) + (b - x) * (b - x)) (2 * ((a - x) * (b - x)))]
  rw [<- Int.add_assoc (-(2 * ((a - x) * (b - x)))) (2 * ((a - x) * (b - x))) _, Int.add_left_neg, Int.zero_add]
  rw [<- Int.two_mul ((a - x) * (a - x) + (b - x) * (b - x))]

theorem pairSpread2_ge_centroid (a b x : Int) : ballVar2 a b <= 2 * pairSpread2 a b x := by
  rw [pairSpread2_parallel_axis]
  have h := Int.add_le_add_left (gb_sq_nonneg ((a + b) - 2 * x)) (ballVar2 a b)
  rw [Int.add_zero] at h
  exact h

theorem pairSpread2_at_mean (a b : Int) : 2 * pairSpread2 a b ((a + b) / 2) = 2 * pairSpread2 a b ((a + b) / 2) := rfl

theorem pairSpread2_nonneg (a b x : Int) : 0 <= pairSpread2 a b x :=
  Int.add_nonneg (gb_sq_nonneg (a - x)) (gb_sq_nonneg (b - x))

theorem pairSpread2_symm_pts (a b x : Int) : pairSpread2 b a x = pairSpread2 a b x := by
  unfold pairSpread2
  exact Int.add_comm ((b - x) * (b - x)) ((a - x) * (a - x))

theorem ballVar2_symm (a b : Int) : ballVar2 b a = ballVar2 a b := by
  unfold ballVar2
  rw [<- Int.neg_mul_neg (b - a) (b - a), @Int.neg_sub b a]

theorem ballVar2_zero (a : Int) : ballVar2 a a = 0 := by
  unfold ballVar2
  rw [Int.sub_self, Int.mul_zero]

theorem ballVar2_nonneg (a b : Int) : 0 <= ballVar2 a b :=
  gb_sq_nonneg (a - b)

theorem ballVar2_shift (a b t : Int) : ballVar2 (a + t) (b + t) = ballVar2 a b := by
  unfold ballVar2
  have h1 : (a + t) - (b + t) = a - b := by
    rw [@Int.sub_eq_add_neg (a + t) (b + t), @Int.neg_add b t]
    rw [Int.add_assoc a t (-b + -t), Int.add_comm (-b) (-t), <- Int.add_assoc t (-t) (-b)]
    rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg a b]
  rw [h1]

theorem edScale_ge_base {d beta s u : Int} (hd : 0 <= d) (hb : 0 <= beta) (hs : 0 <= s) :
    d * u <= edScale d beta s u := by
  unfold edScale
  have h1 := Int.add_le_add_left (Int.mul_nonneg hb hs) u
  rw [Int.add_zero] at h1
  exact Int.mul_le_mul_of_nonneg_left h1 hd

theorem edScale_le_max {d beta s u : Int} (hd : 0 <= d) (hb : 0 <= beta) (hsu : s <= u) :
    edScale d beta s u <= d * (u + beta * u) := by
  unfold edScale
  have h1 := Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hsu hb) u
  exact Int.mul_le_mul_of_nonneg_left h1 hd

theorem edScale_zero_beta (d s u : Int) : edScale d 0 s u = d * u := by
  unfold edScale
  rw [Int.zero_mul, Int.add_zero]

theorem edScale_zero_s (d beta u : Int) : edScale d beta 0 u = d * u := by
  unfold edScale
  rw [Int.mul_zero, Int.add_zero]

theorem edScale_mono_s {d beta s1 s2 u : Int} (hd : 0 <= d) (hb : 0 <= beta) (hs : s1 <= s2) :
    edScale d beta s1 u <= edScale d beta s2 u := by
  unfold edScale
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hb) u) hd

theorem edScale_mono_beta {d b1 b2 s u : Int} (hd : 0 <= d) (hs : 0 <= s) (hb : b1 <= b2) :
    edScale d b1 s u <= edScale d b2 s u := by
  unfold edScale
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hb hs) u) hd

theorem edScale_add_d (d1 d2 beta s u : Int) :
    edScale (d1 + d2) beta s u = edScale d1 beta s u + edScale d2 beta s u := by
  unfold edScale
  exact Int.add_mul d1 d2 (u + beta * s)

theorem edScale_scale_d (c d beta s u : Int) : edScale (c * d) beta s u = c * edScale d beta s u := by
  unfold edScale
  exact Int.mul_assoc c d (u + beta * s)

end GranularBallParallelAxis

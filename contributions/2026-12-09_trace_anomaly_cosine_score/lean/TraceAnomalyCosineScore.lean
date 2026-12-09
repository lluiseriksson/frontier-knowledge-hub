/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10987
  Mishra et al. — TRACE Cosine Patch Anomaly Score Bounds in [0, 1]
  (20 theorems, Init-only).
-/

namespace TraceAnomalyCosineScore

def anomNum (maxSim normScale : Int) : Int := normScale - maxSim

def anomDen (normScale : Int) : Int := 2 * normScale

def cosineDiffSq (a b : Int) : Int := (a - b) * (a - b)

def dotUnit2 (p1 p2 q1 q2 : Int) : Int := p1 * q1 + p2 * q2

def normUnit2 (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

theorem tr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem anomNum_nonneg {maxSim normScale : Int} (hle : maxSim <= normScale) :
    0 <= anomNum maxSim normScale :=
  Int.sub_nonneg_of_le hle

theorem anomNum_le_den {maxSim normScale : Int} (hlo : -normScale <= maxSim) :
    anomNum maxSim normScale <= anomDen normScale := by
  unfold anomNum anomDen
  have h1 := Int.neg_le_neg hlo
  rw [Int.neg_neg] at h1
  have h2 := Int.add_le_add_left h1 normScale
  rw [<- @Int.sub_eq_add_neg normScale maxSim, <- Int.two_mul normScale] at h2
  exact h2

theorem anomNum_zero_match (normScale : Int) : anomNum normScale normScale = 0 :=
  Int.sub_self normScale

theorem anomNum_anti_maxSim {s1 s2 normScale : Int} (hs : s1 <= s2) :
    anomNum s2 normScale <= anomNum s1 normScale :=
  Int.sub_le_sub_left hs normScale

theorem anomNum_anti_match (normScale : Int) :
    anomNum (-normScale) normScale = anomDen normScale := by
  unfold anomNum anomDen
  rw [@Int.sub_eq_add_neg normScale (-normScale), Int.neg_neg, <- Int.two_mul normScale]

theorem anomNum_ortho (normScale : Int) : anomNum 0 normScale = normScale :=
  Int.sub_zero normScale

theorem anomNum_midpoint (normScale : Int) :
    2 * anomNum 0 normScale = anomDen normScale := by
  unfold anomNum anomDen
  rw [Int.sub_zero]

theorem anomNum_scale (k maxSim normScale : Int) :
    anomNum (k * maxSim) (k * normScale) = k * anomNum maxSim normScale :=
  (Int.mul_sub k normScale maxSim).symm

theorem anomDen_scale (k normScale : Int) : anomDen (k * normScale) = k * anomDen normScale := by
  unfold anomDen
  rw [<- Int.mul_assoc 2 k normScale, Int.mul_comm 2 k, Int.mul_assoc k 2 normScale]

theorem anomNum_add_sim (maxSim normScale : Int) : anomNum maxSim normScale + maxSim = normScale :=
  Int.sub_add_cancel normScale maxSim

theorem unit_cauchy_upper {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    2 * dotUnit2 p1 p2 q1 q2 <= 2 := by
  have h1 := Int.add_nonneg (tr_sq_nonneg (p1 - q1)) (tr_sq_nonneg (p2 - q2))
  unfold dotUnit2 normUnit2 at *
  have hex : (p1 - q1) * (p1 - q1) + (p2 - q2) * (p2 - q2) =
      (p1 * p1 + p2 * p2) + (q1 * q1 + q2 * q2) - 2 * (p1 * q1 + p2 * q2) := by
    have hs : forall a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
      intro a b
      rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
      rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
      rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
      rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
      rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
      rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
    rw [hs p1 q1, hs p2 q2, Int.mul_add 2 (p1 * q1) (p2 * q2)]
    have h4 : forall x1 y1 x2 y2 : Int, (x1 - y1) + (x2 - y2) = (x1 + x2) - (y1 + y2) := by
      intro x1 y1 x2 y2
      rw [@Int.sub_eq_add_neg x1 y1, @Int.sub_eq_add_neg x2 y2, @Int.sub_eq_add_neg (x1 + x2) (y1 + y2)]
      rw [@Int.neg_add y1 y2, Int.add_assoc x1 (-y1) (x2 + -y2), Int.add_comm (-y1) (x2 + -y2)]
      rw [Int.add_assoc x2 (-y2) (-y1), Int.add_comm (-y2) (-y1), <- Int.add_assoc x1 x2 (-y1 + -y2)]
    rw [h4 (p1 * p1 + q1 * q1) (2 * (p1 * q1)) (p2 * p2 + q2 * q2) (2 * (p2 * q2))]
    have hsw : (p1 * p1 + q1 * q1) + (p2 * p2 + q2 * q2) = (p1 * p1 + p2 * p2) + (q1 * q1 + q2 * q2) := by
      rw [Int.add_assoc (p1 * p1) (q1 * q1) (p2 * p2 + q2 * q2), Int.add_comm (q1 * q1) (p2 * p2 + q2 * q2)]
      rw [Int.add_assoc (p2 * p2) (q2 * q2) (q1 * q1), Int.add_comm (q2 * q2) (q1 * q1)]
      rw [<- Int.add_assoc (p1 * p1) (p2 * p2) (q1 * q1 + q2 * q2)]
    rw [hsw]
  rw [hex, hp, hq] at h1
  exact Int.le_of_sub_nonneg h1

theorem unit_cauchy_lower {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    -2 <= 2 * dotUnit2 p1 p2 q1 q2 := by
  have hqneg : normUnit2 (-q1) (-q2) = 1 := by
    unfold normUnit2
    rw [Int.neg_mul_neg, Int.neg_mul_neg]
    exact hq
  have hu := unit_cauchy_upper hp hqneg
  have hd : dotUnit2 p1 p2 (-q1) (-q2) = -dotUnit2 p1 p2 q1 q2 := by
    unfold dotUnit2
    rw [Int.mul_neg p1 q1, Int.mul_neg p2 q2, <- @Int.neg_add (p1 * q1) (p2 * q2)]
  rw [hd, Int.mul_neg 2 (dotUnit2 p1 p2 q1 q2)] at hu
  have hn := Int.neg_le_neg hu
  rw [Int.neg_neg] at hn
  exact hn

theorem unit_dot_le_one {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    dotUnit2 p1 p2 q1 q2 <= 1 := by
  have hu := unit_cauchy_upper hp hq
  have h2 : (2 : Int) = 2 * 1 := rfl
  rw [h2] at hu
  exact Int.le_of_mul_le_mul_left hu (by decide)

theorem unit_dot_ge_neg_one {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    -1 <= dotUnit2 p1 p2 q1 q2 := by
  have hl := unit_cauchy_lower hp hq
  have h2 : (-2 : Int) = 2 * (-1) := rfl
  rw [h2] at hl
  exact Int.le_of_mul_le_mul_left hl (by decide)

theorem trace_anomNum_unit_nonneg {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    0 <= anomNum (dotUnit2 p1 p2 q1 q2) 1 :=
  anomNum_nonneg (unit_dot_le_one hp hq)

theorem trace_anomNum_unit_le_two {p1 p2 q1 q2 : Int}
    (hp : normUnit2 p1 p2 = 1) (hq : normUnit2 q1 q2 = 1) :
    anomNum (dotUnit2 p1 p2 q1 q2) 1 <= anomDen 1 :=
  anomNum_le_den (unit_dot_ge_neg_one hp hq)

theorem dotUnit2_comm (p1 p2 q1 q2 : Int) : dotUnit2 q1 q2 p1 p2 = dotUnit2 p1 p2 q1 q2 := by
  unfold dotUnit2
  rw [Int.mul_comm q1 p1, Int.mul_comm q2 p2]

theorem dotUnit2_self (p1 p2 : Int) : dotUnit2 p1 p2 p1 p2 = normUnit2 p1 p2 := rfl

theorem cosineDiffSq_nonneg (a b : Int) : 0 <= cosineDiffSq a b := tr_sq_nonneg (a - b)

end TraceAnomalyCosineScore

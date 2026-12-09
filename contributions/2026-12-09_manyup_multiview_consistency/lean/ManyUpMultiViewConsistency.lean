/-
  arXiv:2612.10935 — ManyUp Multi-View Convex Fusion & Scale-Normalized Consistency Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ManyUpMultiViewConsistency

def attnMix2 (w1 w2 p1 p2 : Int) : Int := w1 * p1 + w2 * p2

def rangeMargin (rMin rMax eps : Int) : Int := (rMax - rMin) + eps

def featL2Sq2 (a1 a2 b1 b2 : Int) : Int := (a1 - b1) * (a1 - b1) + (a2 - b2) * (a2 - b2)

def cosDefectScaled (a1 a2 b1 b2 : Int) : Int :=
  (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2)

theorem mu_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem attnMix2_ge_min {lo w1 w2 p1 p2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : lo <= p1) (h2 : lo <= p2) :
    (w1 + w2) * lo <= attnMix2 w1 w2 p1 p2 := by
  unfold attnMix2
  rw [Int.add_mul w1 w2 lo]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem attnMix2_le_max {hi w1 w2 p1 p2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : p1 <= hi) (h2 : p2 <= hi) :
    attnMix2 w1 w2 p1 p2 <= (w1 + w2) * hi := by
  unfold attnMix2
  rw [Int.add_mul w1 w2 hi]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem attnMix2_const (w1 w2 p : Int) : attnMix2 w1 w2 p p = (w1 + w2) * p := by
  unfold attnMix2
  rw [<- Int.add_mul w1 w2 p]

theorem attnMix2_comm (w1 w2 p1 p2 : Int) : attnMix2 w2 w1 p2 p1 = attnMix2 w1 w2 p1 p2 := by
  unfold attnMix2
  rw [Int.add_comm (w2 * p2) (w1 * p1)]

theorem attnMix2_shift (w1 w2 p1 p2 c : Int) :
    attnMix2 w1 w2 (p1 + c) (p2 + c) = attnMix2 w1 w2 p1 p2 + (w1 + w2) * c := by
  unfold attnMix2
  rw [Int.mul_add w1 p1 c, Int.mul_add w2 p2 c, Int.add_mul w1 w2 c]
  rw [Int.add_assoc (w1 * p1) (w1 * c) (w2 * p2 + w2 * c)]
  rw [Int.add_comm (w1 * c) (w2 * p2 + w2 * c), Int.add_assoc (w2 * p2) (w2 * c) (w1 * c)]
  rw [Int.add_comm (w2 * c) (w1 * c), <- Int.add_assoc (w1 * p1) (w2 * p2) (w1 * c + w2 * c)]

theorem rangeMargin_ge_eps {rMin rMax : Int} (h : rMin <= rMax) (eps : Int) :
    eps <= rangeMargin rMin rMax eps := by
  unfold rangeMargin
  have hn := Int.add_le_add_right (Int.sub_nonneg_of_le h) eps
  rw [Int.zero_add] at hn
  exact hn

theorem rangeMargin_pos {rMin rMax eps : Int} (h : rMin <= rMax) (he : 0 < eps) :
    0 < rangeMargin rMin rMax eps :=
  Int.lt_of_lt_of_le he (rangeMargin_ge_eps h eps)

theorem rangeMargin_shift (rMin rMax s eps : Int) :
    rangeMargin (rMin + s) (rMax + s) eps = rangeMargin rMin rMax eps := by
  unfold rangeMargin
  have hd : (rMax + s) - (rMin + s) = rMax - rMin := by
    rw [@Int.sub_eq_add_neg (rMax + s) (rMin + s), @Int.neg_add rMin s]
    rw [Int.add_assoc rMax s (-rMin + -s), Int.add_comm s (-rMin + -s)]
    rw [Int.add_assoc (-rMin) (-s) s, Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg rMax rMin]
  rw [hd]

theorem featL2Sq2_nonneg (a1 a2 b1 b2 : Int) : 0 <= featL2Sq2 a1 a2 b1 b2 :=
  Int.add_nonneg (mu_sq_nonneg (a1 - b1)) (mu_sq_nonneg (a2 - b2))

theorem featL2Sq2_self (a1 a2 : Int) : featL2Sq2 a1 a2 a1 a2 = 0 := by
  unfold featL2Sq2
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem featL2Sq2_symm (a1 a2 b1 b2 : Int) : featL2Sq2 b1 b2 a1 a2 = featL2Sq2 a1 a2 b1 b2 := by
  unfold featL2Sq2
  have hflip : forall x y : Int, (y - x) * (y - x) = (x - y) * (x - y) := by
    intro x y
    have hs : y - x = -(x - y) := by
      rw [@Int.sub_eq_add_neg y x, @Int.sub_eq_add_neg x y, @Int.neg_add x (-y), Int.neg_neg]
      rw [Int.add_comm (-x) y]
    rw [hs, Int.neg_mul_neg]
  rw [hflip a1 b1, hflip a2 b2]

theorem featL2Sq2_shift (a1 a2 b1 b2 s1 s2 : Int) :
    featL2Sq2 (a1 + s1) (a2 + s2) (b1 + s1) (b2 + s2) = featL2Sq2 a1 a2 b1 b2 := by
  unfold featL2Sq2
  have hs : forall x y s : Int, (x + s) - (y + s) = x - y := by
    intro x y s
    rw [@Int.sub_eq_add_neg (x + s) (y + s), @Int.neg_add y s]
    rw [Int.add_assoc x s (-y + -s), Int.add_comm s (-y + -s)]
    rw [Int.add_assoc (-y) (-s) s, Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg x y]
  rw [hs a1 b1 s1, hs a2 b2 s2]

theorem featL2Sq2_scale (k a1 a2 b1 b2 : Int) :
    featL2Sq2 (k * a1) (k * a2) (k * b1) (k * b2) = k * k * featL2Sq2 a1 a2 b1 b2 := by
  unfold featL2Sq2
  have hk : forall x y : Int, (k * x - k * y) * (k * x - k * y) = (k * k) * ((x - y) * (x - y)) := by
    intro x y
    rw [<- Int.mul_sub k x y]
    rw [Int.mul_assoc k (x - y) (k * (x - y)), Int.mul_comm (x - y) (k * (x - y))]
    rw [Int.mul_assoc k (x - y) (x - y), <- Int.mul_assoc k k ((x - y) * (x - y))]
  rw [hk a1 b1, hk a2 b2, <- Int.mul_add (k * k) ((a1 - b1) * (a1 - b1)) ((a2 - b2) * (a2 - b2))]

theorem cosDefect_lagrange (a1 a2 b1 b2 : Int) :
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) + (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) =
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  rw [Int.add_mul (a1 * b1) (a2 * b2) (a1 * b1 + a2 * b2)]
  rw [Int.mul_add (a1 * b1) (a1 * b1) (a2 * b2), Int.mul_add (a2 * b2) (a1 * b1) (a2 * b2)]
  have hs : forall x y : Int, (x - y) * (x - y) = x * x + y * y - 2 * (x * y) := by
    intro x y
    rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
    rw [@Int.sub_eq_add_neg (x * x) (x * y), @Int.sub_eq_add_neg (x * y) (y * y)]
    rw [@Int.sub_eq_add_neg (x * x + -(x * y)) (x * y + -(y * y)), @Int.neg_add (x * y) (-(y * y)), Int.neg_neg]
    rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y), <- Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
    rw [Int.add_comm (-(x * y) + -(x * y)) (y * y), <- Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
    rw [<- @Int.neg_add (x * y) (x * y), <- Int.two_mul (x * y), <- @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]
  rw [hs (a1 * b2) (a2 * b1)]
  rw [Int.add_mul (a1 * a1) (a2 * a2) (b1 * b1 + b2 * b2), Int.mul_add (a1 * a1) (b1 * b1) (b2 * b2), Int.mul_add (a2 * a2) (b1 * b1) (b2 * b2)]
  have hf : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  have hcr1 : (a1 * b1) * (a2 * b2) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_comm b1 (a2 * b2), Int.mul_assoc a2 b2 b1, Int.mul_comm b2 b1]
    rw [<- Int.mul_assoc a1 a2 (b1 * b2)]
  have hcr2 : (a2 * b2) * (a1 * b1) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_comm (a2 * b2) (a1 * b1), hcr1]
  have hcr3 : (a1 * b2) * (a2 * b1) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_assoc a1 b2 (a2 * b1), Int.mul_comm b2 (a2 * b1), Int.mul_assoc a2 b1 b2, <- Int.mul_assoc a1 a2 (b1 * b2)]
  rw [hf a1 b1, hf a2 b2, hf a1 b2, hf a2 b1, hcr1, hcr2, hcr3]
  have ha : forall p1 p2 q1 q2 t : Int,
      ((p1 + t) + (t + q2)) + ((p2 + q1) - 2 * t) = (p1 + p2) + (q1 + q2) := by
    intro p1 p2 q1 q2 t
    rw [@Int.sub_eq_add_neg (p2 + q1) (2 * t), Int.two_mul t, @Int.neg_add t t]
    rw [<- Int.add_assoc (p1 + t) t q2, Int.add_assoc p1 t t]
    rw [Int.add_assoc p1 (t + t) q2, Int.add_comm (t + t) q2, <- Int.add_assoc p1 q2 (t + t)]
    rw [Int.add_assoc (p1 + q2) (t + t) (p2 + q1 + (-t + -t)), Int.add_comm (t + t) (p2 + q1 + (-t + -t))]
    rw [Int.add_assoc (p2 + q1) (-t + -t) (t + t), Int.add_assoc (-t) (-t) (t + t)]
    rw [<- Int.add_assoc (-t) t t, Int.add_left_neg, Int.zero_add, Int.add_left_neg, Int.add_zero]
    rw [Int.add_assoc p1 q2 (p2 + q1), Int.add_comm q2 (p2 + q1), Int.add_assoc p2 q1 q2, <- Int.add_assoc p1 p2 (q1 + q2)]
  exact ha (a1 * a1 * (b1 * b1)) (a1 * a1 * (b2 * b2)) (a2 * a2 * (b1 * b1)) (a2 * a2 * (b2 * b2)) (a1 * a2 * (b1 * b2))

theorem cosDefectScaled_eq (a1 a2 b1 b2 : Int) :
    cosDefectScaled a1 a2 b1 b2 = (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
  unfold cosDefectScaled
  rw [<- cosDefect_lagrange a1 a2 b1 b2]
  rw [Int.add_comm ((a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2)) ((a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1))]
  rw [Int.add_sub_cancel]

theorem cosDefectScaled_nonneg (a1 a2 b1 b2 : Int) : 0 <= cosDefectScaled a1 a2 b1 b2 := by
  rw [cosDefectScaled_eq]
  exact mu_sq_nonneg (a1 * b2 - a2 * b1)

theorem cosDefectScaled_self (a1 a2 : Int) : cosDefectScaled a1 a2 a1 a2 = 0 := by
  unfold cosDefectScaled
  exact Int.sub_self ((a1 * a1 + a2 * a2) * (a1 * a1 + a2 * a2))

theorem cosDefectScaled_comm (a1 a2 b1 b2 : Int) :
    cosDefectScaled b1 b2 a1 a2 = cosDefectScaled a1 a2 b1 b2 := by
  unfold cosDefectScaled
  rw [Int.mul_comm (b1 * b1 + b2 * b2) (a1 * a1 + a2 * a2)]
  rw [Int.mul_comm b1 a1, Int.mul_comm b2 a2]

theorem cosDefectScaled_neg_left (a1 a2 b1 b2 : Int) :
    cosDefectScaled (-a1) (-a2) b1 b2 = cosDefectScaled a1 a2 b1 b2 := by
  unfold cosDefectScaled
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul, Int.neg_mul, <- @Int.neg_add (a1 * b1) (a2 * b2), Int.neg_mul_neg]

end ManyUpMultiViewConsistency

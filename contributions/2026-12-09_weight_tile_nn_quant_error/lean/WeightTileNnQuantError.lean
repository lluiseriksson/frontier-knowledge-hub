/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10995
  Yang et al. — Weight-Tile Nearest-Neighbor Quantization & Lagrange Residual Bound
  (20 theorems, Init-only).
-/

namespace WeightTileNnQuantError

def normSq (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

def tileErr (w1 w2 c1 c2 : Int) : Int := (w1 - c1) * (w1 - c1) + (w2 - c2) * (w2 - c2)

def dotProd (w1 w2 c1 c2 : Int) : Int := w1 * c1 + w2 * c2

def crossDet (w1 w2 c1 c2 : Int) : Int := w1 * c2 - w2 * c1

theorem wt_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem wt_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem normSq_nonneg (x1 x2 : Int) : 0 <= normSq x1 x2 :=
  Int.add_nonneg (wt_sq_nonneg x1) (wt_sq_nonneg x2)

theorem tileErr_nonneg (w1 w2 c1 c2 : Int) : 0 <= tileErr w1 w2 c1 c2 :=
  Int.add_nonneg (wt_sq_nonneg (w1 - c1)) (wt_sq_nonneg (w2 - c2))

theorem tileErr_zero_self (w1 w2 : Int) : tileErr w1 w2 w1 w2 = 0 := by
  unfold tileErr
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem tileErr_symm (w1 w2 c1 c2 : Int) : tileErr c1 c2 w1 w2 = tileErr w1 w2 c1 c2 := by
  unfold tileErr
  have hf : forall a b : Int, (b - a) * (b - a) = (a - b) * (a - b) := by
    intro a b
    rw [wt_sqSub_expand b a, wt_sqSub_expand a b, Int.add_comm (b * b) (a * a), Int.mul_comm b a]
  rw [hf w1 c1, hf w2 c2]

theorem tileErr_expand (w1 w2 c1 c2 : Int) :
    tileErr w1 w2 c1 c2 = normSq w1 w2 + normSq c1 c2 - 2 * dotProd w1 w2 c1 c2 := by
  unfold tileErr normSq dotProd
  rw [wt_sqSub_expand w1 c1, wt_sqSub_expand w2 c2, Int.mul_add 2 (w1 * c1) (w2 * c2)]
  have h4 : forall p1 p2 q1 q2 : Int, (p1 - q1) + (p2 - q2) = (p1 + p2) - (q1 + q2) := by
    intro p1 p2 q1 q2
    rw [@Int.sub_eq_add_neg p1 q1, @Int.sub_eq_add_neg p2 q2, @Int.sub_eq_add_neg (p1 + p2) (q1 + q2)]
    rw [@Int.neg_add q1 q2, Int.add_assoc p1 (-q1) (p2 + -q2), Int.add_comm (-q1) (p2 + -q2)]
    rw [Int.add_assoc p2 (-q2) (-q1), Int.add_comm (-q2) (-q1), <- Int.add_assoc p1 p2 (-q1 + -q2)]
  rw [h4 (w1 * w1 + c1 * c1) (w2 * w2 + c2 * c2) (2 * (w1 * c1)) (2 * (w2 * c2))]
  have hswap : (w1 * w1 + c1 * c1) + (w2 * w2 + c2 * c2) = (w1 * w1 + w2 * w2) + (c1 * c1 + c2 * c2) := by
    rw [Int.add_assoc (w1 * w1) (c1 * c1) (w2 * w2 + c2 * c2), Int.add_comm (c1 * c1) (w2 * w2 + c2 * c2)]
    rw [Int.add_assoc (w2 * w2) (c2 * c2) (c1 * c1), Int.add_comm (c2 * c2) (c1 * c1)]
    rw [<- Int.add_assoc (w1 * w1) (w2 * w2) (c1 * c1 + c2 * c2)]
  rw [hswap]

theorem tileErr_zero_center (w1 w2 : Int) : tileErr w1 w2 0 0 = normSq w1 w2 := by
  unfold tileErr normSq
  rw [Int.sub_zero, Int.sub_zero]

theorem tileErr_nn_pair_le {w1 w2 a1 a2 b1 b2 : Int}
    (hle : tileErr w1 w2 a1 a2 <= tileErr w1 w2 b1 b2) :
    0 <= tileErr w1 w2 b1 b2 - tileErr w1 w2 a1 a2 :=
  Int.sub_nonneg_of_le hle

theorem dotProd_comm (w1 w2 c1 c2 : Int) : dotProd c1 c2 w1 w2 = dotProd w1 w2 c1 c2 := by
  unfold dotProd
  rw [Int.mul_comm c1 w1, Int.mul_comm c2 w2]

theorem dotProd_scale_left (k w1 w2 c1 c2 : Int) :
    dotProd (k * w1) (k * w2) c1 c2 = k * dotProd w1 w2 c1 c2 := by
  unfold dotProd
  rw [Int.mul_assoc k w1 c1, Int.mul_assoc k w2 c2, <- Int.mul_add k (w1 * c1) (w2 * c2)]

theorem crossDet_antisymm (w1 w2 c1 c2 : Int) :
    crossDet c1 c2 w1 w2 = -crossDet w1 w2 c1 c2 := by
  unfold crossDet
  rw [Int.mul_comm c1 w2, Int.mul_comm c2 w1]
  rw [@Int.sub_eq_add_neg (w2 * c1) (w1 * c2), @Int.sub_eq_add_neg (w1 * c2) (w2 * c1)]
  rw [@Int.neg_add (w1 * c2) (-(w2 * c1)), Int.neg_neg, Int.add_comm (-(w1 * c2)) (w2 * c1)]

theorem crossDet_collinear (k c1 c2 : Int) : crossDet (k * c1) (k * c2) c1 c2 = 0 := by
  unfold crossDet
  rw [Int.mul_assoc k c1 c2, Int.mul_assoc k c2 c1, Int.mul_comm c2 c1, Int.sub_self]

theorem lagrange_id (w1 w2 c1 c2 : Int) :
    dotProd w1 w2 c1 c2 * dotProd w1 w2 c1 c2 + crossDet w1 w2 c1 c2 * crossDet w1 w2 c1 c2 =
      normSq w1 w2 * normSq c1 c2 := by
  unfold dotProd crossDet normSq
  rw [Int.add_mul (w1 * c1) (w2 * c2) (w1 * c1 + w2 * c2), Int.mul_add (w1 * c1) (w1 * c1) (w2 * c2), Int.mul_add (w2 * c2) (w1 * c1) (w2 * c2)]
  rw [wt_sqSub_expand (w1 * c2) (w2 * c1)]
  rw [Int.add_mul (w1 * w1) (w2 * w2) (c1 * c1 + c2 * c2), Int.mul_add (w1 * w1) (c1 * c1) (c2 * c2), Int.mul_add (w2 * w2) (c1 * c1) (c2 * c2)]
  have hf : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  have hcr1 : (w1 * c1) * (w2 * c2) = w1 * w2 * (c1 * c2) := by
    rw [Int.mul_assoc w1 c1 (w2 * c2), Int.mul_comm c1 (w2 * c2), Int.mul_assoc w2 c2 c1, Int.mul_comm c2 c1]
    rw [<- Int.mul_assoc w1 w2 (c1 * c2)]
  have hcr2 : (w2 * c2) * (w1 * c1) = w1 * w2 * (c1 * c2) := by
    rw [Int.mul_comm (w2 * c2) (w1 * c1), hcr1]
  have hcr3 : (w1 * c2) * (w2 * c1) = w1 * w2 * (c1 * c2) := by
    rw [Int.mul_assoc w1 c2 (w2 * c1), Int.mul_comm c2 (w2 * c1), Int.mul_assoc w2 c1 c2, <- Int.mul_assoc w1 w2 (c1 * c2)]
  rw [hf w1 c1, hf w2 c2, hf w1 c2, hf w2 c1, hcr1, hcr2, hcr3]
  have hfin : ((w1 * w1 * (c1 * c1) + w1 * w2 * (c1 * c2)) + (w1 * w2 * (c1 * c2) + w2 * w2 * (c2 * c2))) +
      ((w1 * w1 * (c2 * c2) + w2 * w2 * (c1 * c1)) - 2 * (w1 * w2 * (c1 * c2))) =
      (w1 * w1 * (c1 * c1) + w1 * w1 * (c2 * c2)) + (w2 * w2 * (c1 * c1) + w2 * w2 * (c2 * c2)) := by
    have ha : forall p1 p2 q1 q2 t : Int,
        ((p1 + t) + (t + q2)) + ((p2 + q1) - 2 * t) = (p1 + p2) + (q1 + q2) := by
      intro p1 p2 q1 q2 t
      rw [@Int.sub_eq_add_neg (p2 + q1) (2 * t), Int.two_mul t, @Int.neg_add t t]
      rw [Int.add_assoc p1 t (t + q2), <- Int.add_assoc t t q2, Int.add_comm (t + t) q2, <- Int.add_assoc p1 q2 (t + t)]
      rw [Int.add_assoc (p1 + q2) (t + t) ((p2 + q1) + (-t + -t)), Int.add_comm (t + t) ((p2 + q1) + (-t + -t))]
      rw [Int.add_assoc (p2 + q1) (-t + -t) (t + t), Int.add_assoc (-t) (-t) (t + t), <- Int.add_assoc (-t) t t, Int.add_left_neg, Int.zero_add, Int.add_left_neg, Int.add_zero]
      rw [Int.add_assoc p1 q2 (p2 + q1), Int.add_comm q2 (p2 + q1), Int.add_assoc p2 q1 q2, <- Int.add_assoc p1 p2 (q1 + q2)]
    exact ha (w1 * w1 * (c1 * c1)) (w1 * w1 * (c2 * c2)) (w2 * w2 * (c1 * c1)) (w2 * w2 * (c2 * c2)) (w1 * w2 * (c1 * c2))
  exact hfin

theorem cauchy_schwarz_tile (w1 w2 c1 c2 : Int) :
    dotProd w1 w2 c1 c2 * dotProd w1 w2 c1 c2 <= normSq w1 w2 * normSq c1 c2 := by
  rw [<- lagrange_id w1 w2 c1 c2]
  have h := Int.add_le_add_left (wt_sq_nonneg (crossDet w1 w2 c1 c2)) (dotProd w1 w2 c1 c2 * dotProd w1 w2 c1 c2)
  rw [Int.add_zero] at h
  exact h

theorem tileErr_scale (k w1 w2 c1 c2 : Int) :
    tileErr (k * w1) (k * w2) (k * c1) (k * c2) = k * k * tileErr w1 w2 c1 c2 := by
  unfold tileErr
  rw [<- Int.mul_sub k w1 c1, <- Int.mul_sub k w2 c2]
  have hf : forall a : Int, (k * a) * (k * a) = k * k * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, <- Int.mul_assoc k k (a * a)]
  rw [hf (w1 - c1), hf (w2 - c2), <- Int.mul_add (k * k) _ _]

theorem normSq_scale (k x1 x2 : Int) : normSq (k * x1) (k * x2) = k * k * normSq x1 x2 := by
  rw [<- tileErr_zero_center (k * x1) (k * x2), <- tileErr_zero_center x1 x2]
  have h := tileErr_scale k x1 x2 0 0
  rw [Int.mul_zero] at h
  exact h

theorem dotProd_sq_collinear (k c1 c2 : Int) :
    dotProd (k * c1) (k * c2) c1 c2 * dotProd (k * c1) (k * c2) c1 c2 =
      normSq (k * c1) (k * c2) * normSq c1 c2 := by
  rw [<- lagrange_id (k * c1) (k * c2) c1 c2, crossDet_collinear, Int.mul_zero, Int.add_zero]

theorem tileErr_ge_sq1 (w1 w2 c1 c2 : Int) :
    (w1 - c1) * (w1 - c1) <= tileErr w1 w2 c1 c2 := by
  unfold tileErr
  have h := Int.add_le_add_left (wt_sq_nonneg (w2 - c2)) ((w1 - c1) * (w1 - c1))
  rw [Int.add_zero] at h
  exact h

theorem tileErr_ge_sq2 (w1 w2 c1 c2 : Int) :
    (w2 - c2) * (w2 - c2) <= tileErr w1 w2 c1 c2 := by
  unfold tileErr
  have h := Int.add_le_add_right (wt_sq_nonneg (w1 - c1)) ((w2 - c2) * (w2 - c2))
  rw [Int.zero_add] at h
  exact h

end WeightTileNnQuantError

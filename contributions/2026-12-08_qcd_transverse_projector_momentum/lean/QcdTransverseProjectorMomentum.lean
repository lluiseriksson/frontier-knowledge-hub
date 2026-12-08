/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11234
  Ferreira & Papavassiliou — Transverse Momentum Projector P(q) Identity
  (20 theorems, Init-only).
-/

namespace QcdTransverseProjectorMomentum

def dot2 (q1 q2 v1 v2 : Int) : Int := q1 * v1 + q2 * v2

def norm2 (q1 q2 : Int) : Int := q1 * q1 + q2 * q2

def pv1 (q1 q2 v1 v2 : Int) : Int := norm2 q1 q2 * v1 - dot2 q1 q2 v1 v2 * q1

def pv2 (q1 q2 v1 v2 : Int) : Int := norm2 q1 q2 * v2 - dot2 q1 q2 v1 v2 * q2

def qcdSwap23 (p q r s : Int) : Int := (p + q) + (r + s)

theorem qcd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem norm2_nonneg (q1 q2 : Int) : 0 <= norm2 q1 q2 :=
  Int.add_nonneg (qcd_sq_nonneg q1) (qcd_sq_nonneg q2)

theorem transv_dot_zero (q1 q2 v1 v2 : Int) :
    dot2 q1 q2 (pv1 q1 q2 v1 v2) (pv2 q1 q2 v1 v2) = 0 := by
  unfold pv1 pv2 norm2 dot2
  rw [Int.mul_sub q1 ((q1 * q1 + q2 * q2) * v1) ((q1 * v1 + q2 * v2) * q1)]
  rw [Int.mul_sub q2 ((q1 * q1 + q2 * q2) * v2) ((q1 * v1 + q2 * v2) * q2)]
  have h1 : q1 * ((q1 * q1 + q2 * q2) * v1) + q2 * ((q1 * q1 + q2 * q2) * v2) =
      (q1 * q1 + q2 * q2) * (q1 * v1 + q2 * v2) := by
    rw [<- Int.mul_assoc q1 (q1 * q1 + q2 * q2) v1, Int.mul_comm q1 (q1 * q1 + q2 * q2)]
    rw [Int.mul_assoc (q1 * q1 + q2 * q2) q1 v1]
    rw [<- Int.mul_assoc q2 (q1 * q1 + q2 * q2) v2, Int.mul_comm q2 (q1 * q1 + q2 * q2)]
    rw [Int.mul_assoc (q1 * q1 + q2 * q2) q2 v2]
    rw [<- Int.mul_add (q1 * q1 + q2 * q2) (q1 * v1) (q2 * v2)]
  have h2 : q1 * ((q1 * v1 + q2 * v2) * q1) + q2 * ((q1 * v1 + q2 * v2) * q2) =
      (q1 * q1 + q2 * q2) * (q1 * v1 + q2 * v2) := by
    rw [<- Int.mul_assoc q1 (q1 * v1 + q2 * v2) q1, Int.mul_comm q1 (q1 * v1 + q2 * v2)]
    rw [Int.mul_assoc (q1 * v1 + q2 * v2) q1 q1]
    rw [<- Int.mul_assoc q2 (q1 * v1 + q2 * v2) q2, Int.mul_comm q2 (q1 * v1 + q2 * v2)]
    rw [Int.mul_assoc (q1 * v1 + q2 * v2) q2 q2]
    rw [<- Int.mul_add (q1 * v1 + q2 * v2) (q1 * q1) (q2 * q2)]
    rw [Int.mul_comm]
  rw [@Int.sub_eq_add_neg (q1 * ((q1 * q1 + q2 * q2) * v1)) (q1 * ((q1 * v1 + q2 * v2) * q1))]
  rw [@Int.sub_eq_add_neg (q2 * ((q1 * q1 + q2 * q2) * v2)) (q2 * ((q1 * v1 + q2 * v2) * q2))]
  rw [Int.add_assoc (q1 * ((q1 * q1 + q2 * q2) * v1)) (-(q1 * ((q1 * v1 + q2 * v2) * q1))) (q2 * ((q1 * q1 + q2 * q2) * v2) + -(q2 * ((q1 * v1 + q2 * v2) * q2)))]
  rw [Int.add_comm (-(q1 * ((q1 * v1 + q2 * v2) * q1))) (q2 * ((q1 * q1 + q2 * q2) * v2) + -(q2 * ((q1 * v1 + q2 * v2) * q2)))]
  rw [Int.add_assoc (q2 * ((q1 * q1 + q2 * q2) * v2)) (-(q2 * ((q1 * v1 + q2 * v2) * q2))) (-(q1 * ((q1 * v1 + q2 * v2) * q1)))]
  rw [<- Int.add_assoc (q1 * ((q1 * q1 + q2 * q2) * v1)) (q2 * ((q1 * q1 + q2 * q2) * v2)) (-(q2 * ((q1 * v1 + q2 * v2) * q2)) + -(q1 * ((q1 * v1 + q2 * v2) * q1)))]
  rw [Int.add_comm (-(q2 * ((q1 * v1 + q2 * v2) * q2))) (-(q1 * ((q1 * v1 + q2 * v2) * q1)))]
  rw [<- @Int.neg_add (q1 * ((q1 * v1 + q2 * v2) * q1)) (q2 * ((q1 * v1 + q2 * v2) * q2))]
  rw [h1, h2, Int.add_right_neg]

private theorem pv1_def (q1 q2 a b : Int) :
    pv1 q1 q2 a b = norm2 q1 q2 * a - dot2 q1 q2 a b * q1 := rfl

private theorem pv2_def (q1 q2 a b : Int) :
    pv2 q1 q2 a b = norm2 q1 q2 * b - dot2 q1 q2 a b * q2 := rfl

theorem proj_idem_1 (q1 q2 v1 v2 : Int) :
    pv1 q1 q2 (pv1 q1 q2 v1 v2) (pv2 q1 q2 v1 v2) = norm2 q1 q2 * pv1 q1 q2 v1 v2 := by
  rw [pv1_def q1 q2 (pv1 q1 q2 v1 v2) (pv2 q1 q2 v1 v2), transv_dot_zero q1 q2 v1 v2, Int.zero_mul, Int.sub_zero]

theorem proj_idem_2 (q1 q2 v1 v2 : Int) :
    pv2 q1 q2 (pv1 q1 q2 v1 v2) (pv2 q1 q2 v1 v2) = norm2 q1 q2 * pv2 q1 q2 v1 v2 := by
  rw [pv2_def q1 q2 (pv1 q1 q2 v1 v2) (pv2 q1 q2 v1 v2), transv_dot_zero q1 q2 v1 v2, Int.zero_mul, Int.sub_zero]

theorem pv1_longitudinal_zero (q1 q2 : Int) : pv1 q1 q2 q1 q2 = 0 := by
  unfold pv1 dot2 norm2
  rw [Int.mul_comm (q1 * q1 + q2 * q2) q1, Int.sub_self]

theorem pv2_longitudinal_zero (q1 q2 : Int) : pv2 q1 q2 q1 q2 = 0 := by
  unfold pv2 dot2 norm2
  rw [Int.mul_comm (q1 * q1 + q2 * q2) q2, Int.sub_self]

theorem pv1_linear_scale (q1 q2 v1 v2 c : Int) :
    pv1 q1 q2 (c * v1) (c * v2) = c * pv1 q1 q2 v1 v2 := by
  unfold pv1 dot2
  rw [<- Int.mul_assoc q1 c v1, Int.mul_comm q1 c, Int.mul_assoc c q1 v1]
  rw [<- Int.mul_assoc q2 c v2, Int.mul_comm q2 c, Int.mul_assoc c q2 v2]
  rw [<- Int.mul_add c (q1 * v1) (q2 * v2)]
  rw [Int.mul_sub c (norm2 q1 q2 * v1) ((q1 * v1 + q2 * v2) * q1)]
  rw [<- Int.mul_assoc c (norm2 q1 q2) v1, Int.mul_comm c (norm2 q1 q2), Int.mul_assoc (norm2 q1 q2) c v1]
  rw [<- Int.mul_assoc c (q1 * v1 + q2 * v2) q1]

theorem pv2_linear_scale (q1 q2 v1 v2 c : Int) :
    pv2 q1 q2 (c * v1) (c * v2) = c * pv2 q1 q2 v1 v2 := by
  unfold pv2 dot2
  rw [<- Int.mul_assoc q1 c v1, Int.mul_comm q1 c, Int.mul_assoc c q1 v1]
  rw [<- Int.mul_assoc q2 c v2, Int.mul_comm q2 c, Int.mul_assoc c q2 v2]
  rw [<- Int.mul_add c (q1 * v1) (q2 * v2)]
  rw [Int.mul_sub c (norm2 q1 q2 * v2) ((q1 * v1 + q2 * v2) * q2)]
  rw [<- Int.mul_assoc c (norm2 q1 q2) v2, Int.mul_comm c (norm2 q1 q2), Int.mul_assoc (norm2 q1 q2) c v2]
  rw [<- Int.mul_assoc c (q1 * v1 + q2 * v2) q2]

theorem pv1_neg_q (q1 q2 v1 v2 : Int) : pv1 (-q1) (-q2) v1 v2 = pv1 q1 q2 v1 v2 := by
  unfold pv1 norm2 dot2
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul, Int.neg_mul, <- @Int.neg_add (q1 * v1) (q2 * v2), Int.neg_mul_neg]

theorem pv2_neg_q (q1 q2 v1 v2 : Int) : pv2 (-q1) (-q2) v1 v2 = pv2 q1 q2 v1 v2 := by
  unfold pv2 norm2 dot2
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul, Int.neg_mul, <- @Int.neg_add (q1 * v1) (q2 * v2), Int.neg_mul_neg]

theorem dot2_symm (a1 a2 b1 b2 : Int) : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
  unfold dot2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem norm2_symm (a b : Int) : norm2 a b = norm2 b a := Int.add_comm (a * a) (b * b)

theorem pv1_zero_vec (q1 q2 : Int) : pv1 q1 q2 0 0 = 0 := by
  unfold pv1 dot2
  rw [Int.mul_zero (norm2 q1 q2), Int.mul_zero q1, Int.mul_zero q2, Int.add_zero, Int.zero_mul, Int.sub_zero]

theorem pv2_zero_vec (q1 q2 : Int) : pv2 q1 q2 0 0 = 0 := by
  unfold pv2 dot2
  rw [Int.mul_zero (norm2 q1 q2), Int.mul_zero q1, Int.mul_zero q2, Int.add_zero, Int.zero_mul, Int.sub_zero]

theorem pv1_ortho_axis (q v2 : Int) : pv1 q 0 0 v2 = 0 := by
  unfold pv1 dot2
  rw [Int.mul_zero (norm2 q 0), Int.mul_zero q, Int.zero_mul v2, Int.add_zero, Int.zero_mul, Int.sub_zero]

theorem pv2_ortho_axis (q v2 : Int) : pv2 q 0 0 v2 = q * q * v2 := by
  unfold pv2 dot2 norm2
  rw [Int.mul_zero 0, Int.add_zero, Int.mul_zero q, Int.zero_mul v2, Int.add_zero, Int.mul_zero 0, Int.sub_zero]

theorem norm2_sample : norm2 3 4 = 25 := rfl

theorem pv1_sample : pv1 1 2 3 (-1) = 14 := rfl

theorem transv_sample : dot2 1 2 (pv1 1 2 3 (-1)) (pv2 1 2 3 (-1)) = 0 := rfl

end QcdTransverseProjectorMomentum

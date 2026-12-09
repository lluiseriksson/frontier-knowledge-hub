/-
  arXiv:2612.10897 — Vision-Language Normal Equation Pythagoras & CKA Residual Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DenseVlPythagoreanAlign

def dot2 (x1 x2 y1 y2 : Int) : Int := x1 * y1 + x2 * y2

def normSq2 (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

def alignRes2 (t1 t2 v1 v2 w : Int) : Int :=
  (w * t1 - v1) * (w * t1 - v1) + (w * t2 - v2) * (w * t2 - v2)

def ckaSurrNum (resSq vSq : Int) : Int := vSq - resSq

theorem vl_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem normSq2_nonneg (x1 x2 : Int) : 0 <= normSq2 x1 x2 :=
  Int.add_nonneg (vl_sq_nonneg x1) (vl_sq_nonneg x2)

theorem normSq2_zero : normSq2 0 0 = 0 := rfl

theorem normSq2_even (x1 x2 : Int) : normSq2 (-x1) (-x2) = normSq2 x1 x2 := by
  unfold normSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem normSq2_comm (x1 x2 : Int) : normSq2 x2 x1 = normSq2 x1 x2 := by
  unfold normSq2
  rw [Int.add_comm (x2 * x2) (x1 * x1)]

theorem normSq2_pythagoras {p1 p2 v1 v2 : Int} (hort : dot2 p1 p2 (p1 - v1) (p2 - v2) = 0) :
    normSq2 v1 v2 = normSq2 p1 p2 + normSq2 (p1 - v1) (p2 - v2) := by
  unfold dot2 at hort
  unfold normSq2
  have hs : forall p v : Int, p * p + (p - v) * (p - v) = v * v + 2 * (p * (p - v)) := by
    intro p v
    have hd : (p - v) * (p - v) = p * p + v * v - 2 * (p * v) := by
      rw [Int.sub_mul p v (p - v), Int.mul_sub p p v, Int.mul_sub v p v, Int.mul_comm v p]
      rw [@Int.sub_eq_add_neg (p * p) (p * v), @Int.sub_eq_add_neg (p * v) (v * v)]
      rw [@Int.sub_eq_add_neg (p * p + -(p * v)) (p * v + -(v * v)), @Int.neg_add (p * v) (-(v * v)), Int.neg_neg]
      rw [Int.add_assoc (p * p) (-(p * v)) (-(p * v) + v * v), <- Int.add_assoc (-(p * v)) (-(p * v)) (v * v)]
      rw [Int.add_comm (-(p * v) + -(p * v)) (v * v), <- Int.add_assoc (p * p) (v * v) (-(p * v) + -(p * v))]
      rw [<- @Int.neg_add (p * v) (p * v), <- Int.two_mul (p * v), <- @Int.sub_eq_add_neg (p * p + v * v) (2 * (p * v))]
    rw [hd, Int.mul_sub p p v, Int.mul_sub 2 (p * p) (p * v)]
    rw [@Int.sub_eq_add_neg (p * p + v * v) (2 * (p * v)), @Int.sub_eq_add_neg (2 * (p * p)) (2 * (p * v))]
    rw [<- Int.add_assoc (p * p) (p * p + v * v) (-(2 * (p * v)))]
    rw [Int.add_comm (p * p) (p * p + v * v), Int.add_assoc (p * p) (v * v) (p * p)]
    rw [Int.add_comm (v * v) (p * p), <- Int.add_assoc (p * p) (p * p) (v * v), <- Int.two_mul (p * p)]
    rw [Int.add_comm (2 * (p * p)) (v * v), Int.add_assoc (v * v) (2 * (p * p)) (-(2 * (p * v)))]
  rw [Int.add_assoc (p1 * p1) (p2 * p2) ((p1 - v1) * (p1 - v1) + (p2 - v2) * (p2 - v2))]
  rw [Int.add_comm (p2 * p2) ((p1 - v1) * (p1 - v1) + (p2 - v2) * (p2 - v2))]
  rw [Int.add_assoc ((p1 - v1) * (p1 - v1)) ((p2 - v2) * (p2 - v2)) (p2 * p2)]
  rw [Int.add_comm ((p2 - v2) * (p2 - v2)) (p2 * p2)]
  rw [<- Int.add_assoc (p1 * p1) ((p1 - v1) * (p1 - v1)) (p2 * p2 + (p2 - v2) * (p2 - v2))]
  rw [hs p1 v1, hs p2 v2]
  rw [Int.add_assoc (v1 * v1) (2 * (p1 * (p1 - v1))) (v2 * v2 + 2 * (p2 * (p2 - v2)))]
  rw [Int.add_comm (2 * (p1 * (p1 - v1))) (v2 * v2 + 2 * (p2 * (p2 - v2)))]
  rw [Int.add_assoc (v2 * v2) (2 * (p2 * (p2 - v2))) (2 * (p1 * (p1 - v1)))]
  rw [<- Int.mul_add 2 (p2 * (p2 - v2)) (p1 * (p1 - v1))]
  rw [Int.add_comm (p2 * (p2 - v2)) (p1 * (p1 - v1)), hort, Int.mul_zero, Int.add_zero]

theorem alignRes2_nonneg (t1 t2 v1 v2 w : Int) : 0 <= alignRes2 t1 t2 v1 v2 w :=
  Int.add_nonneg (vl_sq_nonneg (w * t1 - v1)) (vl_sq_nonneg (w * t2 - v2))

theorem alignRes2_exact (t1 t2 w : Int) : alignRes2 t1 t2 (w * t1) (w * t2) w = 0 := by
  unfold alignRes2
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem alignRes2_zero_w (t1 t2 v1 v2 : Int) : alignRes2 t1 t2 v1 v2 0 = normSq2 v1 v2 := by
  unfold alignRes2 normSq2
  rw [Int.zero_mul, Int.zero_mul, Int.zero_sub, Int.zero_sub, Int.neg_mul_neg, Int.neg_mul_neg]

theorem alignRes2_scale (k t1 t2 v1 v2 w : Int) :
    alignRes2 (k * t1) (k * t2) (k * v1) (k * v2) w = k * k * alignRes2 t1 t2 v1 v2 w := by
  unfold alignRes2
  have hk : forall t v : Int, (w * (k * t) - k * v) * (w * (k * t) - k * v) = (k * k) * ((w * t - v) * (w * t - v)) := by
    intro t v
    rw [<- Int.mul_assoc w k t, Int.mul_comm w k, Int.mul_assoc k w t, <- Int.mul_sub k (w * t) v]
    rw [Int.mul_assoc k (w * t - v) (k * (w * t - v)), Int.mul_comm (w * t - v) (k * (w * t - v))]
    rw [Int.mul_assoc k (w * t - v) (w * t - v), <- Int.mul_assoc k k ((w * t - v) * (w * t - v))]
  rw [hk t1 v1, hk t2 v2, <- Int.mul_add (k * k) ((w * t1 - v1) * (w * t1 - v1)) ((w * t2 - v2) * (w * t2 - v2))]

theorem alignRes2_orth_le {p1 p2 v1 v2 : Int} (hort : dot2 p1 p2 (p1 - v1) (p2 - v2) = 0) :
    normSq2 (p1 - v1) (p2 - v2) <= normSq2 v1 v2 := by
  rw [normSq2_pythagoras hort]
  have h := Int.add_le_add_right (normSq2_nonneg p1 p2) (normSq2 (p1 - v1) (p2 - v2))
  rw [Int.zero_add] at h
  exact h

theorem ckaSurrNum_nonneg_orth {p1 p2 v1 v2 : Int} (hort : dot2 p1 p2 (p1 - v1) (p2 - v2) = 0) :
    0 <= ckaSurrNum (normSq2 (p1 - v1) (p2 - v2)) (normSq2 v1 v2) :=
  Int.sub_nonneg_of_le (alignRes2_orth_le hort)

theorem ckaSurrNum_le_vSq {resSq vSq : Int} (hr : 0 <= resSq) :
    ckaSurrNum resSq vSq <= vSq := by
  unfold ckaSurrNum
  rw [@Int.sub_eq_add_neg vSq resSq]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hr) vSq
  rw [Int.add_zero] at h
  exact h

theorem ckaSurrNum_exact_match (vSq : Int) : ckaSurrNum 0 vSq = vSq :=
  Int.sub_zero vSq

theorem ckaSurrNum_zero_align (vSq : Int) : ckaSurrNum vSq vSq = 0 :=
  Int.sub_self vSq

theorem dot2_comm (x1 x2 y1 y2 : Int) : dot2 y1 y2 x1 x2 = dot2 x1 x2 y1 y2 := by
  unfold dot2
  rw [Int.mul_comm y1 x1, Int.mul_comm y2 x2]

theorem dot2_self (x1 x2 : Int) : dot2 x1 x2 x1 x2 = normSq2 x1 x2 := rfl

theorem dot2_zero_left (y1 y2 : Int) : dot2 0 0 y1 y2 = 0 := by
  unfold dot2
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem dot2_scale_left (k x1 x2 y1 y2 : Int) : dot2 (k * x1) (k * x2) y1 y2 = k * dot2 x1 x2 y1 y2 := by
  unfold dot2
  rw [Int.mul_assoc k x1 y1, Int.mul_assoc k x2 y2, <- Int.mul_add k (x1 * y1) (x2 * y2)]

theorem dot2_neg_left (x1 x2 y1 y2 : Int) : dot2 (-x1) (-x2) y1 y2 = -dot2 x1 x2 y1 y2 := by
  unfold dot2
  rw [Int.neg_mul, Int.neg_mul, <- @Int.neg_add (x1 * y1) (x2 * y2)]

end DenseVlPythagoreanAlign

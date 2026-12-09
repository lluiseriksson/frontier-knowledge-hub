/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11094
  Tang et al. — Quaternion Rotation Matrix Column Norm Conservation & Covariance Trace
  (20 theorems, Init-only).
-/

namespace GvfQuatOrthoCovariance

def qDiag1 (qr qi qj qk : Int) : Int := (qr * qr + qi * qi) - (qj * qj + qk * qk)

def qOff12 (qr qi qj qk : Int) : Int := 2 * (qi * qj + qr * qk)

def qOff13 (qr qi qj qk : Int) : Int := 2 * (qi * qk - qr * qj)

def qNormSq (qr qi qj qk : Int) : Int := (qr * qr + qi * qi) + (qj * qj + qk * qk)

theorem q_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem q_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem q_sqAdd_expand (a b : Int) : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem q_add_sub_bridge (u v : Int) : (u - v) * (u - v) + 4 * (u * v) = (u + v) * (u + v) := by
  rw [q_sqSub_expand u v, q_sqAdd_expand u v]
  rw [@Int.sub_eq_add_neg (u * u + v * v) (2 * (u * v)), Int.add_assoc (u * u + v * v) (-(2 * (u * v))) (4 * (u * v))]
  have h42 : -(2 * (u * v)) + 4 * (u * v) = 2 * (u * v) := by
    have ht : (4 : Int) = 2 + 2 := rfl
    rw [ht, Int.add_mul 2 2 (u * v), <- Int.add_assoc (-(2 * (u * v))) (2 * (u * v)) (2 * (u * v))]
    rw [Int.add_left_neg, Int.zero_add]
  rw [h42]

theorem q_lagrange_sum (qr qi qj qk : Int) :
    (qi * qj + qr * qk) * (qi * qj + qr * qk) + (qi * qk - qr * qj) * (qi * qk - qr * qj) =
      (qr * qr + qi * qi) * (qj * qj + qk * qk) := by
  have hc : (qi * qj) * (qr * qk) = (qi * qk) * (qr * qj) := by
    have h1 : (qi * qj) * (qr * qk) = qi * (qr * (qj * qk)) := by
      rw [Int.mul_assoc qi qj (qr * qk), Int.mul_comm qj (qr * qk), Int.mul_assoc qr qk qj, Int.mul_comm qk qj]
    have h2 : (qi * qk) * (qr * qj) = qi * (qr * (qj * qk)) := by
      rw [Int.mul_assoc qi qk (qr * qj), Int.mul_comm qk (qr * qj), Int.mul_assoc qr qj qk]
    rw [h1, h2]
  rw [q_sqAdd_expand (qi * qj) (qr * qk), q_sqSub_expand (qi * qk) (qr * qj), hc]
  rw [Int.add_assoc ((qi * qj) * (qi * qj) + (qr * qk) * (qr * qk)) (2 * ((qi * qk) * (qr * qj))) _]
  rw [@Int.sub_eq_add_neg ((qi * qk) * (qi * qk) + (qr * qj) * (qr * qj)) (2 * ((qi * qk) * (qr * qj)))]
  rw [Int.add_comm ((qi * qk) * (qi * qk) + (qr * qj) * (qr * qj)) (-(2 * ((qi * qk) * (qr * qj))))]
  rw [<- Int.add_assoc (2 * ((qi * qk) * (qr * qj))) (-(2 * ((qi * qk) * (qr * qj)))) _]
  rw [Int.add_right_neg, Int.zero_add]
  have hsq : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  rw [hsq qi qj, hsq qr qk, hsq qi qk, hsq qr qj]
  rw [Int.add_assoc ((qi * qi) * (qj * qj)) ((qr * qr) * (qk * qk)) ((qi * qi) * (qk * qk) + (qr * qr) * (qj * qj))]
  rw [Int.add_comm ((qr * qr) * (qk * qk)) ((qi * qi) * (qk * qk) + (qr * qr) * (qj * qj))]
  rw [Int.add_assoc ((qi * qi) * (qk * qk)) ((qr * qr) * (qj * qj)) ((qr * qr) * (qk * qk))]
  rw [<- Int.add_assoc ((qi * qi) * (qj * qj)) ((qi * qi) * (qk * qk)) ((qr * qr) * (qj * qj) + (qr * qr) * (qk * qk))]
  rw [<- Int.mul_add (qi * qi) (qj * qj) (qk * qk), <- Int.mul_add (qr * qr) (qj * qj) (qk * qk)]
  rw [<- Int.add_mul (qi * qi) (qr * qr) (qj * qj + qk * qk), Int.add_comm (qi * qi) (qr * qr)]

theorem q_off_sum_sq (qr qi qj qk : Int) :
    qOff12 qr qi qj qk * qOff12 qr qi qj qk + qOff13 qr qi qj qk * qOff13 qr qi qj qk =
      4 * ((qr * qr + qi * qi) * (qj * qj + qk * qk)) := by
  unfold qOff12 qOff13
  have h2 : forall a : Int, (2 * a) * (2 * a) = 4 * (a * a) := by
    intro a
    rw [Int.mul_assoc 2 a (2 * a), Int.mul_comm a (2 * a), Int.mul_assoc 2 a a, <- Int.mul_assoc 2 2 (a * a)]
    rfl
  rw [h2 (qi * qj + qr * qk), h2 (qi * qk - qr * qj), <- Int.mul_add 4 _ _, q_lagrange_sum]

theorem q_col1_norm_conserved (qr qi qj qk : Int) :
    qDiag1 qr qi qj qk * qDiag1 qr qi qj qk +
      qOff12 qr qi qj qk * qOff12 qr qi qj qk +
      qOff13 qr qi qj qk * qOff13 qr qi qj qk =
      qNormSq qr qi qj qk * qNormSq qr qi qj qk := by
  rw [Int.add_assoc (qDiag1 qr qi qj qk * qDiag1 qr qi qj qk) _ _, q_off_sum_sq]
  unfold qDiag1 qNormSq
  exact q_add_sub_bridge (qr * qr + qi * qi) (qj * qj + qk * qk)

theorem qNormSq_nonneg (qr qi qj qk : Int) : 0 <= qNormSq qr qi qj qk :=
  Int.add_nonneg (Int.add_nonneg (q_sq_nonneg qr) (q_sq_nonneg qi))
                 (Int.add_nonneg (q_sq_nonneg qj) (q_sq_nonneg qk))

theorem qDiag1_le_norm (qr qi qj qk : Int) : qDiag1 qr qi qj qk <= qNormSq qr qi qj qk := by
  unfold qDiag1 qNormSq
  have hn : 0 <= qj * qj + qk * qk := Int.add_nonneg (q_sq_nonneg qj) (q_sq_nonneg qk)
  have h1 := Int.sub_le_sub_left hn (qr * qr + qi * qi)
  rw [Int.sub_zero] at h1
  have h2 := Int.add_le_add_left hn (qr * qr + qi * qi)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem qNormSq_neg_conj (qr qi qj qk : Int) :
    qNormSq qr (-qi) (-qj) (-qk) = qNormSq qr qi qj qk := by
  unfold qNormSq
  rw [Int.neg_mul_neg qi qi, Int.neg_mul_neg qj qj, Int.neg_mul_neg qk qk]

theorem qNormSq_even (qr qi qj qk : Int) :
    qNormSq (-qr) (-qi) (-qj) (-qk) = qNormSq qr qi qj qk := by
  unfold qNormSq
  rw [Int.neg_mul_neg qr qr, Int.neg_mul_neg qi qi, Int.neg_mul_neg qj qj, Int.neg_mul_neg qk qk]

theorem qDiag1_even (qr qi qj qk : Int) : qDiag1 (-qr) (-qi) (-qj) (-qk) = qDiag1 qr qi qj qk := by
  unfold qDiag1
  rw [Int.neg_mul_neg qr qr, Int.neg_mul_neg qi qi, Int.neg_mul_neg qj qj, Int.neg_mul_neg qk qk]

theorem qOff12_even (qr qi qj qk : Int) : qOff12 (-qr) (-qi) (-qj) (-qk) = qOff12 qr qi qj qk := by
  unfold qOff12
  rw [Int.neg_mul_neg qi qj, Int.neg_mul_neg qr qk]

theorem qOff13_even (qr qi qj qk : Int) : qOff13 (-qr) (-qi) (-qj) (-qk) = qOff13 qr qi qj qk := by
  unfold qOff13
  rw [Int.neg_mul_neg qi qk, Int.neg_mul_neg qr qj]

theorem qDiag1_zero_rot (qr : Int) : qDiag1 qr 0 0 0 = qr * qr := by
  unfold qDiag1
  rw [Int.mul_zero 0, Int.add_zero, Int.add_zero, Int.sub_zero]

theorem qOff12_zero_rot (qr : Int) : qOff12 qr 0 0 0 = 0 := by
  unfold qOff12
  rw [Int.mul_zero 0, Int.mul_zero qr, Int.add_zero, Int.mul_zero 2]

theorem qOff13_zero_rot (qr : Int) : qOff13 qr 0 0 0 = 0 := by
  unfold qOff13
  rw [Int.mul_zero 0, Int.mul_zero qr, Int.sub_self, Int.mul_zero 2]

theorem qNormSq_scale (c qr qi qj qk : Int) :
    qNormSq (c * qr) (c * qi) (c * qj) (c * qk) = c * c * qNormSq qr qi qj qk := by
  unfold qNormSq
  have hk : forall z : Int, (c * z) * (c * z) = c * c * (z * z) := by
    intro z
    rw [Int.mul_assoc c z (c * z), Int.mul_comm z (c * z), Int.mul_assoc c z z, <- Int.mul_assoc c c (z * z)]
  rw [hk qr, hk qi, hk qj, hk qk]
  rw [<- Int.mul_add (c * c) (qr * qr) (qi * qi), <- Int.mul_add (c * c) (qj * qj) (qk * qk)]
  rw [<- Int.mul_add (c * c) (qr * qr + qi * qi) (qj * qj + qk * qk)]

theorem qDiag1_scale (c qr qi qj qk : Int) :
    qDiag1 (c * qr) (c * qi) (c * qj) (c * qk) = c * c * qDiag1 qr qi qj qk := by
  unfold qDiag1
  have hk : forall z : Int, (c * z) * (c * z) = c * c * (z * z) := by
    intro z
    rw [Int.mul_assoc c z (c * z), Int.mul_comm z (c * z), Int.mul_assoc c z z, <- Int.mul_assoc c c (z * z)]
  rw [hk qr, hk qi, hk qj, hk qk]
  rw [<- Int.mul_add (c * c) (qr * qr) (qi * qi), <- Int.mul_add (c * c) (qj * qj) (qk * qk)]
  rw [<- Int.mul_sub (c * c) (qr * qr + qi * qi) (qj * qj + qk * qk)]

theorem q_col1_sq_le_norm_sq (qr qi qj qk : Int) :
    qDiag1 qr qi qj qk * qDiag1 qr qi qj qk <= qNormSq qr qi qj qk * qNormSq qr qi qj qk := by
  rw [<- q_col1_norm_conserved qr qi qj qk]
  have h1 : 0 <= qOff12 qr qi qj qk * qOff12 qr qi qj qk := q_sq_nonneg (qOff12 qr qi qj qk)
  have h2 : 0 <= qOff13 qr qi qj qk * qOff13 qr qi qj qk := q_sq_nonneg (qOff13 qr qi qj qk)
  have hadd := Int.add_le_add_left (Int.add_nonneg h1 h2) (qDiag1 qr qi qj qk * qDiag1 qr qi qj qk)
  rw [Int.add_zero] at hadd
  rw [Int.add_assoc (qDiag1 qr qi qj qk * qDiag1 qr qi qj qk) _ _]
  exact hadd

end GvfQuatOrthoCovariance

/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11057
  Xiao & Zhang — Cloud Retrieval MBE^2 <= MSE Bias-Variance Identity
  (20 theorems, Init-only).
-/

namespace DayuCloudBiasVariance

def sumErr3 (e1 e2 e3 : Int) : Int := e1 + e2 + e3

def sumSq3 (e1 e2 e3 : Int) : Int := e1 * e1 + e2 * e2 + e3 * e3

def pairVar3 (e1 e2 e3 : Int) : Int :=
  (e1 - e2) * (e1 - e2) + (e2 - e3) * (e2 - e3) + (e1 - e3) * (e1 - e3)

theorem cloud_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem cloud_sqAdd_expand (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem cloud_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem sumErr3_sq_expand (e1 e2 e3 : Int) :
    sumErr3 e1 e2 e3 * sumErr3 e1 e2 e3 =
      sumSq3 e1 e2 e3 + 2 * (e1 * e2 + e2 * e3 + e1 * e3) := by
  unfold sumErr3 sumSq3
  rw [cloud_sqAdd_expand (e1 + e2) e3, cloud_sqAdd_expand e1 e2]
  rw [Int.add_mul e1 e2 e3, Int.mul_add 2 (e1 * e3) (e2 * e3)]
  rw [Int.add_assoc (e1 * e1 + e2 * e2) (2 * (e1 * e2)) (e3 * e3)]
  rw [Int.add_comm (2 * (e1 * e2)) (e3 * e3), <- Int.add_assoc (e1 * e1 + e2 * e2) (e3 * e3) (2 * (e1 * e2))]
  rw [Int.add_assoc (e1 * e1 + e2 * e2 + e3 * e3) (2 * (e1 * e2)) (2 * (e1 * e3) + 2 * (e2 * e3))]
  rw [<- Int.mul_add 2 (e1 * e3) (e2 * e3), Int.add_comm (e1 * e3) (e2 * e3)]
  rw [<- Int.mul_add 2 (e1 * e2) (e2 * e3 + e1 * e3), <- Int.add_assoc (e1 * e2) (e2 * e3) (e1 * e3)]

theorem pairVar3_expand (e1 e2 e3 : Int) :
    pairVar3 e1 e2 e3 = 2 * sumSq3 e1 e2 e3 - 2 * (e1 * e2 + e2 * e3 + e1 * e3) := by
  unfold pairVar3 sumSq3
  rw [cloud_sqSub_expand e1 e2, cloud_sqSub_expand e2 e3, cloud_sqSub_expand e1 e3]
  rw [@Int.sub_eq_add_neg (e1 * e1 + e2 * e2) (2 * (e1 * e2))]
  rw [@Int.sub_eq_add_neg (e2 * e2 + e3 * e3) (2 * (e2 * e3))]
  rw [@Int.sub_eq_add_neg (e1 * e1 + e3 * e3) (2 * (e1 * e3))]
  rw [Int.add_assoc (e1 * e1 + e2 * e2) (-(2 * (e1 * e2))) (e2 * e2 + e3 * e3 + -(2 * (e2 * e3)))]
  rw [Int.add_comm (-(2 * (e1 * e2))) (e2 * e2 + e3 * e3 + -(2 * (e2 * e3)))]
  rw [Int.add_assoc (e2 * e2 + e3 * e3) (-(2 * (e2 * e3))) (-(2 * (e1 * e2)))]
  rw [<- Int.add_assoc (e1 * e1 + e2 * e2) (e2 * e2 + e3 * e3) (-(2 * (e2 * e3)) + -(2 * (e1 * e2)))]
  rw [Int.add_assoc ((e1 * e1 + e2 * e2) + (e2 * e2 + e3 * e3)) (-(2 * (e2 * e3)) + -(2 * (e1 * e2))) ((e1 * e1 + e3 * e3) + -(2 * (e1 * e3)))]
  rw [Int.add_comm (-(2 * (e2 * e3)) + -(2 * (e1 * e2))) ((e1 * e1 + e3 * e3) + -(2 * (e1 * e3)))]
  rw [Int.add_assoc (e1 * e1 + e3 * e3) (-(2 * (e1 * e3))) (-(2 * (e2 * e3)) + -(2 * (e1 * e2)))]
  rw [<- Int.add_assoc ((e1 * e1 + e2 * e2) + (e2 * e2 + e3 * e3)) (e1 * e1 + e3 * e3) _]
  have hL : (e1 * e1 + e2 * e2) + (e2 * e2 + e3 * e3) + (e1 * e1 + e3 * e3) =
      2 * (e1 * e1 + e2 * e2 + e3 * e3) := by
    rw [Int.two_mul (e1 * e1 + e2 * e2 + e3 * e3)]
    rw [Int.add_comm (e2 * e2) (e3 * e3), <- Int.add_assoc (e1 * e1 + e2 * e2) (e3 * e3) (e2 * e2)]
    rw [Int.add_assoc (e1 * e1 + e2 * e2 + e3 * e3) (e2 * e2) (e1 * e1 + e3 * e3)]
    rw [<- Int.add_assoc (e2 * e2) (e1 * e1) (e3 * e3), Int.add_comm (e2 * e2) (e1 * e1)]
  rw [hL]
  rw [Int.add_comm (-(2 * (e2 * e3))) (-(2 * (e1 * e2)))]
  rw [<- Int.add_assoc (-(2 * (e1 * e3))) (-(2 * (e1 * e2))) (-(2 * (e2 * e3)))]
  rw [Int.add_comm (-(2 * (e1 * e3))) (-(2 * (e1 * e2)))]
  rw [Int.add_assoc (-(2 * (e1 * e2))) (-(2 * (e1 * e3))) (-(2 * (e2 * e3)))]
  rw [Int.add_comm (-(2 * (e1 * e3))) (-(2 * (e2 * e3)))]
  rw [<- @Int.neg_add (2 * (e2 * e3)) (2 * (e1 * e3)), <- @Int.neg_add (2 * (e1 * e2)) _]
  rw [<- Int.mul_add 2 (e2 * e3) (e1 * e3), <- Int.mul_add 2 (e1 * e2) (e2 * e3 + e1 * e3)]
  rw [<- Int.add_assoc (e1 * e2) (e2 * e3) (e1 * e3)]
  rw [<- @Int.sub_eq_add_neg (2 * (e1 * e1 + e2 * e2 + e3 * e3)) (2 * (e1 * e2 + e2 * e3 + e1 * e3))]

theorem mbe_mse_split3 (e1 e2 e3 : Int) :
    sumErr3 e1 e2 e3 * sumErr3 e1 e2 e3 + pairVar3 e1 e2 e3 = 3 * sumSq3 e1 e2 e3 := by
  rw [sumErr3_sq_expand, pairVar3_expand]
  rw [@Int.sub_eq_add_neg (2 * sumSq3 e1 e2 e3) (2 * (e1 * e2 + e2 * e3 + e1 * e3))]
  rw [Int.add_comm (2 * sumSq3 e1 e2 e3) (-(2 * (e1 * e2 + e2 * e3 + e1 * e3)))]
  rw [Int.add_assoc (sumSq3 e1 e2 e3) (2 * (e1 * e2 + e2 * e3 + e1 * e3)) (-(2 * (e1 * e2 + e2 * e3 + e1 * e3)) + 2 * sumSq3 e1 e2 e3)]
  rw [<- Int.add_assoc (2 * (e1 * e2 + e2 * e3 + e1 * e3)) (-(2 * (e1 * e2 + e2 * e3 + e1 * e3))) (2 * sumSq3 e1 e2 e3)]
  rw [Int.add_right_neg, Int.zero_add]
  have ht : (3 : Int) = 1 + 2 := rfl
  rw [ht, Int.add_mul 1 2 (sumSq3 e1 e2 e3), Int.one_mul]

theorem pairVar3_nonneg (e1 e2 e3 : Int) : 0 <= pairVar3 e1 e2 e3 := by
  unfold pairVar3
  exact Int.add_nonneg (Int.add_nonneg (cloud_sq_nonneg (e1 - e2)) (cloud_sq_nonneg (e2 - e3))) (cloud_sq_nonneg (e1 - e3))

theorem mbe_sq_le_mse3 (e1 e2 e3 : Int) :
    sumErr3 e1 e2 e3 * sumErr3 e1 e2 e3 <= 3 * sumSq3 e1 e2 e3 := by
  rw [<- mbe_mse_split3 e1 e2 e3]
  have h := Int.add_le_add_left (pairVar3_nonneg e1 e2 e3) (sumErr3 e1 e2 e3 * sumErr3 e1 e2 e3)
  rw [Int.add_zero] at h
  exact h

theorem sumSq3_nonneg (e1 e2 e3 : Int) : 0 <= sumSq3 e1 e2 e3 :=
  Int.add_nonneg (Int.add_nonneg (cloud_sq_nonneg e1) (cloud_sq_nonneg e2)) (cloud_sq_nonneg e3)

theorem sumErr3_sq_nonneg (e1 e2 e3 : Int) : 0 <= sumErr3 e1 e2 e3 * sumErr3 e1 e2 e3 :=
  cloud_sq_nonneg (sumErr3 e1 e2 e3)

theorem pairVar3_const (e : Int) : pairVar3 e e e = 0 := by
  unfold pairVar3
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem mbe_eq_rmse_const (e : Int) :
    sumErr3 e e e * sumErr3 e e e = 3 * sumSq3 e e e := by
  have h := mbe_mse_split3 e e e
  rw [pairVar3_const e, Int.add_zero] at h
  exact h

theorem pairVar3_shift (e1 e2 e3 c : Int) : pairVar3 (e1 + c) (e2 + c) (e3 + c) = pairVar3 e1 e2 e3 := by
  unfold pairVar3
  have hs : forall a b : Int, (a + c) - (b + c) = a - b := by
    intro a b
    rw [@Int.sub_eq_add_neg (a + c) (b + c), @Int.neg_add b c]
    rw [Int.add_assoc a c (-b + -c), Int.add_comm (-b) (-c), <- Int.add_assoc c (-c) (-b)]
    rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg a b]
  rw [hs e1 e2, hs e2 e3, hs e1 e3]

theorem pairVar3_neg (e1 e2 e3 : Int) : pairVar3 (-e1) (-e2) (-e3) = pairVar3 e1 e2 e3 := by
  unfold pairVar3
  have hn : forall a b : Int, (-a - -b) * (-a - -b) = (a - b) * (a - b) := by
    intro a b
    rw [@Int.sub_eq_add_neg (-a) (-b), Int.neg_neg, @Int.sub_eq_add_neg a b, <- Int.neg_mul_neg (-a + b) (-a + b), @Int.neg_add (-a) b, Int.neg_neg]
  rw [hn e1 e2, hn e2 e3, hn e1 e3]

theorem sumErr3_neg (e1 e2 e3 : Int) : sumErr3 (-e1) (-e2) (-e3) = -(sumErr3 e1 e2 e3) := by
  unfold sumErr3
  rw [<- @Int.neg_add e1 e2, <- @Int.neg_add (e1 + e2) e3]

theorem sumSq3_neg (e1 e2 e3 : Int) : sumSq3 (-e1) (-e2) (-e3) = sumSq3 e1 e2 e3 := by
  unfold sumSq3
  rw [Int.neg_mul_neg e1 e1, Int.neg_mul_neg e2 e2, Int.neg_mul_neg e3 e3]

theorem sumSq3_scale (k e1 e2 e3 : Int) : sumSq3 (k * e1) (k * e2) (k * e3) = k * k * sumSq3 e1 e2 e3 := by
  unfold sumSq3
  have hk : forall z : Int, (k * z) * (k * z) = k * k * (z * z) := by
    intro z
    rw [Int.mul_assoc k z (k * z), Int.mul_comm z (k * z), Int.mul_assoc k z z, <- Int.mul_assoc k k (z * z)]
  rw [hk e1, hk e2, hk e3, <- Int.mul_add (k * k) (e1 * e1) (e2 * e2), <- Int.mul_add (k * k) (e1 * e1 + e2 * e2) (e3 * e3)]

theorem sumErr3_scale (k e1 e2 e3 : Int) : sumErr3 (k * e1) (k * e2) (k * e3) = k * sumErr3 e1 e2 e3 := by
  unfold sumErr3
  rw [<- Int.mul_add k e1 e2, <- Int.mul_add k (e1 + e2) e3]

theorem pairVar3_scale (k e1 e2 e3 : Int) :
    pairVar3 (k * e1) (k * e2) (k * e3) = k * k * pairVar3 e1 e2 e3 := by
  unfold pairVar3
  have hk : forall a b : Int, (k * a - k * b) * (k * a - k * b) = k * k * ((a - b) * (a - b)) := by
    intro a b
    rw [<- Int.mul_sub k a b, Int.mul_assoc k (a - b) (k * (a - b)), Int.mul_comm (a - b) (k * (a - b))]
    rw [Int.mul_assoc k (a - b) (a - b), <- Int.mul_assoc k k ((a - b) * (a - b))]
  rw [hk e1 e2, hk e2 e3, hk e1 e3]
  rw [<- Int.mul_add (k * k) _ _, <- Int.mul_add (k * k) _ _]

theorem sumErr3_perm_23 (e1 e2 e3 : Int) : sumErr3 e1 e3 e2 = sumErr3 e1 e2 e3 := by
  unfold sumErr3
  rw [Int.add_assoc e1 e3 e2, Int.add_comm e3 e2, <- Int.add_assoc e1 e2 e3]

end DayuCloudBiasVariance

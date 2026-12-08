/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11223
  Chen et al. — StructGeo Spatial Relation Bias & Joint Logit Bounds
  (20 theorems, Init-only).
-/

namespace StructgeoSpatialBiasKernel

def pairDist2 (x1 y1 x2 y2 : Int) : Int := (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2)

def jointLogitNum (sem dMax gamma d2 : Int) : Int := sem * dMax - gamma * d2

theorem sg_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem pairDist2_nonneg (x1 y1 x2 y2 : Int) : 0 <= pairDist2 x1 y1 x2 y2 :=
  Int.add_nonneg (sg_sq_nonneg (x1 - x2)) (sg_sq_nonneg (y1 - y2))

theorem pairDist2_self (x y : Int) : pairDist2 x y x y = 0 := by
  unfold pairDist2
  rw [Int.sub_self x, Int.sub_self y, Int.mul_zero 0, Int.add_zero]

theorem pairDist2_symm (x1 y1 x2 y2 : Int) : pairDist2 x1 y1 x2 y2 = pairDist2 x2 y2 x1 y1 := by
  unfold pairDist2
  rw [<- Int.neg_sub x2 x1, Int.neg_mul_neg, <- Int.neg_sub y2 y1, Int.neg_mul_neg]

theorem pairDist2_shift (x1 y1 x2 y2 dx dy : Int) :
    pairDist2 (x1 + dx) (y1 + dy) (x2 + dx) (y2 + dy) = pairDist2 x1 y1 x2 y2 := by
  unfold pairDist2
  rw [Int.add_sub_add_right, Int.add_sub_add_right]

theorem pairDist2_scale (k x1 y1 x2 y2 : Int) :
    pairDist2 (k * x1) (k * y1) (k * x2) (k * y2) = k * k * pairDist2 x1 y1 x2 y2 := by
  unfold pairDist2
  rw [<- Int.mul_sub k x1 x2, <- Int.mul_sub k y1 y2]
  have hx : k * (x1 - x2) * (k * (x1 - x2)) = k * k * ((x1 - x2) * (x1 - x2)) := by
    rw [Int.mul_assoc k (x1 - x2) (k * (x1 - x2)), Int.mul_comm (x1 - x2) (k * (x1 - x2))]
    rw [Int.mul_assoc k (x1 - x2) (x1 - x2), <- Int.mul_assoc k k ((x1 - x2) * (x1 - x2))]
  have hy : k * (y1 - y2) * (k * (y1 - y2)) = k * k * ((y1 - y2) * (y1 - y2)) := by
    rw [Int.mul_assoc k (y1 - y2) (k * (y1 - y2)), Int.mul_comm (y1 - y2) (k * (y1 - y2))]
    rw [Int.mul_assoc k (y1 - y2) (y1 - y2), <- Int.mul_assoc k k ((y1 - y2) * (y1 - y2))]
  rw [hx, hy, <- Int.mul_add (k * k)]

theorem pairDist2_neg (x1 y1 x2 y2 : Int) :
    pairDist2 (-x1) (-y1) (-x2) (-y2) = pairDist2 x1 y1 x2 y2 := by
  unfold pairDist2
  rw [@Int.sub_eq_add_neg (-x1) (-x2), <- @Int.neg_add x1 (-x2), Int.neg_mul_neg, <- @Int.sub_eq_add_neg x1 x2]
  rw [@Int.sub_eq_add_neg (-y1) (-y2), <- @Int.neg_add y1 (-y2), Int.neg_mul_neg, <- @Int.sub_eq_add_neg y1 y2]

theorem jointLogitNum_self_bias (sem dMax gamma : Int) :
    jointLogitNum sem dMax gamma 0 = sem * dMax := by
  unfold jointLogitNum
  rw [Int.mul_zero gamma, Int.sub_zero]

theorem jointLogitNum_max_bias (sem dMax gamma : Int) :
    jointLogitNum sem dMax gamma dMax = (sem - gamma) * dMax := by
  unfold jointLogitNum
  rw [Int.sub_mul sem gamma dMax]

theorem jointLogitNum_le_sem {sem dMax gamma d2 : Int} (hg : 0 <= gamma) (hd : 0 <= d2) :
    jointLogitNum sem dMax gamma d2 <= sem * dMax := by
  unfold jointLogitNum
  have h1 := Int.sub_le_sub_left (Int.mul_nonneg hg hd) (sem * dMax)
  rw [Int.sub_zero] at h1
  exact h1

theorem jointLogitNum_ge_floor {sem dMax gamma d2 : Int} (hg : 0 <= gamma) (hbd : d2 <= dMax) :
    (sem - gamma) * dMax <= jointLogitNum sem dMax gamma d2 := by
  rw [<- jointLogitNum_max_bias sem dMax gamma]
  unfold jointLogitNum
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hbd hg) (sem * dMax)

theorem jointLogitNum_mono_sem {s1 s2 dMax gamma d2 : Int} (hd : 0 <= dMax) (hs : s1 <= s2) :
    jointLogitNum s1 dMax gamma d2 <= jointLogitNum s2 dMax gamma d2 := by
  unfold jointLogitNum
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hs hd) (gamma * d2)

theorem jointLogitNum_anti_dist {sem dMax gamma d1 d2 : Int} (hg : 0 <= gamma) (hd : d1 <= d2) :
    jointLogitNum sem dMax gamma d2 <= jointLogitNum sem dMax gamma d1 := by
  unfold jointLogitNum
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hd hg) (sem * dMax)

theorem jointLogitNum_anti_gamma {sem dMax g1 g2 d2 : Int} (hd : 0 <= d2) (hg : g1 <= g2) :
    jointLogitNum sem dMax g2 d2 <= jointLogitNum sem dMax g1 d2 := by
  unfold jointLogitNum
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hg hd) (sem * dMax)

theorem jointLogitNum_zero_sem (dMax gamma d2 : Int) :
    jointLogitNum 0 dMax gamma d2 = -(gamma * d2) := by
  unfold jointLogitNum
  rw [Int.zero_mul, Int.zero_sub]

theorem jointLogitNum_scale_d (sem dMax gamma d2 k : Int) :
    jointLogitNum sem (k * dMax) gamma (k * d2) = k * jointLogitNum sem dMax gamma d2 := by
  unfold jointLogitNum
  rw [<- Int.mul_assoc sem k dMax, Int.mul_comm sem k, Int.mul_assoc k sem dMax]
  rw [<- Int.mul_assoc gamma k d2, Int.mul_comm gamma k, Int.mul_assoc k gamma d2]
  rw [<- Int.mul_sub k (sem * dMax) (gamma * d2)]

theorem pairDist2_sample : pairDist2 0 0 3 4 = 25 := rfl

theorem pairDist2_self_sample : pairDist2 5 7 5 7 = 0 := rfl

theorem jointLogitNum_sample : jointLogitNum 4 100 3 25 = 325 := rfl

theorem jointLogitNum_floor_sample : jointLogitNum 4 100 3 100 = 100 := rfl

end StructgeoSpatialBiasKernel

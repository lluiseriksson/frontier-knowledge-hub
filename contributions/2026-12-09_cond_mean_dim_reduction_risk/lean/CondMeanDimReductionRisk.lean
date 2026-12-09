/-
  arXiv:2612.10869 — Conditional-Mean Dimension Reduction Risk & Bayes-Optimal Decomposition
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CondMeanDimReductionRisk

def sqErr2 (y1 y2 h : Int) : Int := (y1 - h) * (y1 - h) + (y2 - h) * (y2 - h)

def riskDiff2 (y m h : Int) : Int := (y - m) * (y - m) + (m - h) * (m - h)

def excessVar2 (m h : Int) : Int := 2 * ((m - h) * (m - h))

def clusterVarScaled (y1 y2 : Int) : Int := (y1 - y2) * (y1 - y2)

theorem cm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem sq_diff_id (a b : Int) : (a - b) * (a - b) = a * a + b * b - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem cond_mean_orth_cross (y1 y2 m h : Int) (hm : y1 + y2 = 2 * m) :
    (y1 - m) * (m - h) + (y2 - m) * (m - h) = 0 := by
  rw [<- Int.add_mul (y1 - m) (y2 - m) (m - h)]
  have hz : (y1 - m) + (y2 - m) = 0 := by
    rw [@Int.sub_eq_add_neg y1 m, @Int.sub_eq_add_neg y2 m]
    rw [Int.add_assoc y1 (-m) (y2 + -m), Int.add_comm (-m) (y2 + -m)]
    rw [Int.add_assoc y2 (-m) (-m), <- @Int.neg_add m m, <- Int.two_mul m]
    rw [<- Int.add_assoc y1 y2 (-(2 * m)), hm, Int.add_right_neg]
  rw [hz, Int.zero_mul]

theorem sqErr2_nonneg (y1 y2 h : Int) : 0 <= sqErr2 y1 y2 h :=
  Int.add_nonneg (cm_sq_nonneg (y1 - h)) (cm_sq_nonneg (y2 - h))

theorem sqErr2_decompose (y1 y2 m h : Int) (hm : y1 + y2 = 2 * m) :
    sqErr2 y1 y2 h = (y1 - m) * (y1 - m) + (y2 - m) * (y2 - m) + excessVar2 m h := by
  unfold sqErr2 excessVar2
  have hsplit : forall y : Int, (y - h) * (y - h) = (y - m) * (y - m) + (m - h) * (m - h) + 2 * ((y - m) * (m - h)) := by
    intro y
    have hs : y - h = (y - m) + (m - h) := by
      rw [@Int.sub_eq_add_neg y h, @Int.sub_eq_add_neg y m, @Int.sub_eq_add_neg m h]
      rw [Int.add_assoc y (-m) (m + -h), <- Int.add_assoc (-m) m (-h), Int.add_left_neg, Int.zero_add]
    rw [hs, Int.add_mul (y - m) (m - h) ((y - m) + (m - h))]
    rw [Int.mul_add (y - m) (y - m) (m - h), Int.mul_add (m - h) (y - m) (m - h), Int.mul_comm (m - h) (y - m)]
    rw [Int.add_assoc ((y - m) * (y - m)) ((y - m) * (m - h)) ((y - m) * (m - h) + (m - h) * (m - h))]
    rw [<- Int.add_assoc ((y - m) * (m - h)) ((y - m) * (m - h)) ((m - h) * (m - h)), <- Int.two_mul ((y - m) * (m - h))]
    rw [Int.add_comm (2 * ((y - m) * (m - h))) ((m - h) * (m - h))]
    rw [<- Int.add_assoc ((y - m) * (y - m)) ((m - h) * (m - h)) (2 * ((y - m) * (m - h)))]
  rw [hsplit y1, hsplit y2]
  rw [Int.add_assoc ((y1 - m) * (y1 - m) + (m - h) * (m - h)) (2 * ((y1 - m) * (m - h))) (((y2 - m) * (y2 - m) + (m - h) * (m - h)) + 2 * ((y2 - m) * (m - h)))]
  rw [Int.add_comm (2 * ((y1 - m) * (m - h))) (((y2 - m) * (y2 - m) + (m - h) * (m - h)) + 2 * ((y2 - m) * (m - h)))]
  rw [Int.add_assoc ((y2 - m) * (y2 - m) + (m - h) * (m - h)) (2 * ((y2 - m) * (m - h))) (2 * ((y1 - m) * (m - h)))]
  rw [<- Int.mul_add 2 ((y2 - m) * (m - h)) ((y1 - m) * (m - h))]
  rw [Int.add_comm ((y2 - m) * (m - h)) ((y1 - m) * (m - h)), cond_mean_orth_cross y1 y2 m h hm, Int.mul_zero, Int.add_zero]
  rw [Int.two_mul ((m - h) * (m - h))]
  rw [Int.add_assoc ((y1 - m) * (y1 - m)) ((m - h) * (m - h)) ((y2 - m) * (y2 - m) + (m - h) * (m - h))]
  rw [Int.add_comm ((m - h) * (m - h)) ((y2 - m) * (y2 - m) + (m - h) * (m - h))]
  rw [Int.add_assoc ((y2 - m) * (y2 - m)) ((m - h) * (m - h)) ((m - h) * (m - h))]
  rw [<- Int.add_assoc ((y1 - m) * (y1 - m)) ((y2 - m) * (y2 - m)) ((m - h) * (m - h) + (m - h) * (m - h))]

theorem sqErr2_bayes_lower_bound {y1 y2 m h : Int} (hm : y1 + y2 = 2 * m) :
    sqErr2 y1 y2 m <= sqErr2 y1 y2 h := by
  rw [sqErr2_decompose y1 y2 m h hm]
  unfold sqErr2 excessVar2
  have hx := Int.mul_nonneg (by decide : (0 : Int) <= 2) (cm_sq_nonneg (m - h))
  have ha := Int.add_le_add_left hx ((y1 - m) * (y1 - m) + (y2 - m) * (y2 - m))
  rw [Int.add_zero] at ha
  exact ha

theorem sqErr2_bayes_opt_identity (y1 y2 m : Int) (_hm : y1 + y2 = 2 * m) :
    sqErr2 y1 y2 m = (y1 - m) * (y1 - m) + (y2 - m) * (y2 - m) := rfl

theorem sqErr2_comm (y1 y2 h : Int) : sqErr2 y2 y1 h = sqErr2 y1 y2 h :=
  Int.add_comm ((y2 - h) * (y2 - h)) ((y1 - h) * (y1 - h))

theorem sqErr2_shift (y1 y2 h c : Int) : sqErr2 (y1 + c) (y2 + c) (h + c) = sqErr2 y1 y2 h := by
  unfold sqErr2
  have hs : forall a b : Int, (a + c) - (b + c) = a - b := by
    intro a b
    rw [@Int.sub_eq_add_neg (a + c) (b + c), @Int.neg_add b c, Int.add_assoc a c (-b + -c), Int.add_comm c (-b + -c)]
    rw [Int.add_assoc (-b) (-c) c, Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg a b]
  rw [hs y1 h, hs y2 h]

theorem sqErr2_scale (k y1 y2 h : Int) : sqErr2 (k * y1) (k * y2) (k * h) = k * k * sqErr2 y1 y2 h := by
  unfold sqErr2
  have hk : forall y : Int, (k * y - k * h) * (k * y - k * h) = (k * k) * ((y - h) * (y - h)) := by
    intro y
    rw [<- Int.mul_sub k y h, Int.mul_assoc k (y - h) (k * (y - h)), Int.mul_comm (y - h) (k * (y - h))]
    rw [Int.mul_assoc k (y - h) (y - h), <- Int.mul_assoc k k ((y - h) * (y - h))]
  rw [hk y1, hk y2, <- Int.mul_add (k * k) ((y1 - h) * (y1 - h)) ((y2 - h) * (y2 - h))]

theorem sqErr2_const_zero (c : Int) : sqErr2 c c c = 0 := by
  unfold sqErr2
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem clusterVarScaled_nonneg (y1 y2 : Int) : 0 <= clusterVarScaled y1 y2 :=
  cm_sq_nonneg (y1 - y2)

theorem clusterVarScaled_symm (y1 y2 : Int) : clusterVarScaled y2 y1 = clusterVarScaled y1 y2 := by
  unfold clusterVarScaled
  have hs : y2 - y1 = -(y1 - y2) := by
    rw [@Int.sub_eq_add_neg y2 y1, @Int.sub_eq_add_neg y1 y2, @Int.neg_add y1 (-y2), Int.neg_neg, Int.add_comm (-y1) y2]
  rw [hs, Int.neg_mul_neg]

theorem clusterVarScaled_twice_bayes (y1 y2 m : Int) (hm : y1 + y2 = 2 * m) :
    2 * sqErr2 y1 y2 m = clusterVarScaled y1 y2 := by
  unfold sqErr2 clusterVarScaled
  have hs1 : 2 * (y1 - m) = y1 - y2 := by
    rw [Int.mul_sub 2 y1 m, Int.two_mul y1, <- hm]
    rw [@Int.sub_eq_add_neg (y1 + y1) (y1 + y2), @Int.neg_add y1 y2, Int.add_assoc y1 y1 (-y1 + -y2)]
    rw [<- Int.add_assoc y1 (-y1) (-y2), Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg y1 y2]
  have hsym : y2 - m = -(y1 - m) := by
    rw [@Int.sub_eq_add_neg y2 m, @Int.sub_eq_add_neg y1 m, @Int.neg_add y1 (-m), Int.neg_neg]
    have hm' : -y1 + m + m = y2 := by
      rw [Int.add_assoc (-y1) m m, <- Int.two_mul m, <- hm, Int.add_comm y1 y2, Int.add_comm (-y1) (y2 + y1)]
      rw [Int.add_assoc y2 y1 (-y1), Int.add_right_neg, Int.add_zero]
    rw [<- hm', Int.add_assoc (-y1) m m, Int.add_assoc (-y1) (m + m) (-m), Int.add_assoc m m (-m), Int.add_right_neg, Int.add_zero]
  rw [hsym, Int.neg_mul_neg, <- Int.two_mul ((y1 - m) * (y1 - m))]
  have h4 : 2 * (2 * ((y1 - m) * (y1 - m))) = (2 * (y1 - m)) * (2 * (y1 - m)) := by
    rw [Int.mul_assoc 2 (y1 - m) (2 * (y1 - m)), Int.mul_comm (y1 - m) (2 * (y1 - m))]
    rw [Int.mul_assoc 2 (y1 - m) (y1 - m), <- Int.mul_assoc 2 2 ((y1 - m) * (y1 - m))]
  rw [h4, hs1]

theorem excessVar2_nonneg (m h : Int) : 0 <= excessVar2 m h :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (cm_sq_nonneg (m - h))

theorem excessVar2_zero (m : Int) : excessVar2 m m = 0 := by
  unfold excessVar2
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem excessVar2_symm (m h : Int) : excessVar2 h m = excessVar2 m h := by
  unfold excessVar2
  have hs : h - m = -(m - h) := by
    rw [@Int.sub_eq_add_neg h m, @Int.sub_eq_add_neg m h, @Int.neg_add m (-h), Int.neg_neg, Int.add_comm (-m) h]
  rw [hs, Int.neg_mul_neg]

theorem riskDiff2_nonneg (y m h : Int) : 0 <= riskDiff2 y m h :=
  Int.add_nonneg (cm_sq_nonneg (y - m)) (cm_sq_nonneg (m - h))

theorem riskDiff2_ge_bayes (y m h : Int) : (y - m) * (y - m) <= riskDiff2 y m h := by
  unfold riskDiff2
  have ha := Int.add_le_add_left (cm_sq_nonneg (m - h)) ((y - m) * (y - m))
  rw [Int.add_zero] at ha
  exact ha


theorem riskDiff2_exact (y m : Int) : riskDiff2 y m m = (y - m) * (y - m) := by
  unfold riskDiff2
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

end CondMeanDimReductionRisk

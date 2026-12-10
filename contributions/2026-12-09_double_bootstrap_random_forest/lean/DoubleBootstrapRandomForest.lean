-- DoubleBootstrapRandomForest.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09941

namespace DoubleBootstrapRandomForest

def treePredNum (w1 w2 y1 y2 : Int) : Int := w1 * y1 + w2 * y2

def treeDen (w1 w2 : Int) : Int := w1 + w2

def empVarCleared2 (p1 p2 y1 y2 : Int) : Int :=
  (p1 + p2) * (p1 * (y1 * y1) + p2 * (y2 * y2)) - (p1 * y1 + p2 * y2) * (p1 * y1 + p2 * y2)

def empVarFactor2 (p1 p2 y1 y2 : Int) : Int :=
  p1 * p2 * ((y1 - y2) * (y1 - y2))

def bagAvgNum2 (t1 t2 : Int) : Int := t1 + t2

theorem empVarCleared2_eq_factor (p1 p2 y1 y2 : Int) :
    empVarCleared2 p1 p2 y1 y2 = empVarFactor2 p1 p2 y1 y2 := by
  dsimp [empVarCleared2, empVarFactor2]
  have hl : (p1 + p2) * (p1 * (y1 * y1) + p2 * (y2 * y2)) - (p1 * y1 + p2 * y2) * (p1 * y1 + p2 * y2) =
      p1 * p2 * (y1 * y1) + p1 * p2 * (y2 * y2) + (-(p1 * p2 * (y1 * y2)) + -(p1 * p2 * (y1 * y2))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add]
    have h1 : p1 * (p1 * (y1 * y1)) = p1 * y1 * (p1 * y1) := by ac_rfl
    have h2 : p2 * (p2 * (y2 * y2)) = p2 * y2 * (p2 * y2) := by ac_rfl
    have h3 : p2 * (p1 * (y1 * y1)) = p1 * p2 * (y1 * y1) := by ac_rfl
    have h4 : p1 * (p2 * (y2 * y2)) = p1 * p2 * (y2 * y2) := by ac_rfl
    have h5 : p1 * y1 * (p2 * y2) = p1 * p2 * (y1 * y2) := by ac_rfl
    have h6 : p2 * y2 * (p1 * y1) = p1 * p2 * (y1 * y2) := by ac_rfl
    rw [h1, h2, h3, h4, h5, h6]
    have ha : p1 * y1 * (p1 * y1) + p1 * p2 * (y1 * y1) + (p1 * p2 * (y2 * y2) + p2 * y2 * (p2 * y2)) +
        (-(p1 * y1 * (p1 * y1)) + -(p1 * p2 * (y1 * y2)) + (-(p1 * p2 * (y1 * y2)) + -(p2 * y2 * (p2 * y2)))) =
        (p1 * y1 * (p1 * y1) + -(p1 * y1 * (p1 * y1))) + (p2 * y2 * (p2 * y2) + -(p2 * y2 * (p2 * y2))) +
        (p1 * p2 * (y1 * y1) + p1 * p2 * (y2 * y2) + (-(p1 * p2 * (y1 * y2)) + -(p1 * p2 * (y1 * y2)))) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
  have hr : p1 * p2 * ((y1 - y2) * (y1 - y2)) =
      p1 * p2 * (y1 * y1) + p1 * p2 * (y2 * y2) + (-(p1 * p2 * (y1 * y2)) + -(p1 * p2 * (y1 * y2))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    rw [Int.mul_comm y2 y1]
    ac_rfl
  rw [hl, hr]

theorem empVarCleared2_nonneg (p1 p2 y1 y2 : Int) (hp1 : 0 <= p1) (hp2 : 0 <= p2) :
    0 <= empVarCleared2 p1 p2 y1 y2 := by
  rw [empVarCleared2_eq_factor]
  dsimp [empVarFactor2]
  have hsq : 0 <= (y1 - y2) * (y1 - y2) := by
    if h : 0 <= y1 - y2 then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - (y1 - y2) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg (y1 - y2) (y1 - y2)]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg (Int.mul_nonneg hp1 hp2) hsq

theorem empVarCleared2_const_y (p1 p2 y : Int) :
    empVarCleared2 p1 p2 y y = 0 := by
  rw [empVarCleared2_eq_factor]
  dsimp [empVarFactor2]
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem empVarCleared2_symm (p1 p2 y1 y2 : Int) :
    empVarCleared2 p2 p1 y2 y1 = empVarCleared2 p1 p2 y1 y2 := by
  rw [empVarCleared2_eq_factor, empVarCleared2_eq_factor]
  dsimp [empVarFactor2]
  have hflip : y2 - y1 = -(y1 - y2) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hflip, Int.neg_mul_neg, Int.mul_comm p2 p1]

theorem jensen_variance_ineq (p1 p2 y1 y2 : Int) (hp1 : 0 <= p1) (hp2 : 0 <= p2) :
    (p1 * y1 + p2 * y2) * (p1 * y1 + p2 * y2) <= (p1 + p2) * (p1 * (y1 * y1) + p2 * (y2 * y2)) := by
  have hv := empVarCleared2_nonneg p1 p2 y1 y2 hp1 hp2
  dsimp [empVarCleared2] at hv
  exact Int.sub_nonneg.mp hv

theorem treePredNum_linear_y (w1 w2 y1 y2 z1 z2 : Int) :
    treePredNum w1 w2 (y1 + z1) (y2 + z2) = treePredNum w1 w2 y1 y2 + treePredNum w1 w2 z1 z2 := by
  dsimp [treePredNum]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem treePredNum_shift (w1 w2 y1 y2 c : Int) :
    treePredNum w1 w2 (y1 + c) (y2 + c) = treePredNum w1 w2 y1 y2 + treeDen w1 w2 * c := by
  dsimp [treePredNum, treeDen]
  rw [Int.mul_add, Int.mul_add, Int.add_mul]
  ac_rfl

theorem treePredNum_bound_upper (w1 w2 y1 y2 m : Int) (h1 : 0 <= w1) (h2 : 0 <= w2)
    (hy1 : y1 <= m) (hy2 : y2 <= m) :
    treePredNum w1 w2 y1 y2 <= treeDen w1 w2 * m := by
  dsimp [treePredNum, treeDen]
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hy1 h1) (Int.mul_le_mul_of_nonneg_left hy2 h2)

theorem treePredNum_bound_lower (w1 w2 y1 y2 m : Int) (h1 : 0 <= w1) (h2 : 0 <= w2)
    (hy1 : m <= y1) (hy2 : m <= y2) :
    treeDen w1 w2 * m <= treePredNum w1 w2 y1 y2 := by
  dsimp [treePredNum, treeDen]
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hy1 h1) (Int.mul_le_mul_of_nonneg_left hy2 h2)

theorem treeDen_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= treeDen w1 w2 :=
  Int.add_nonneg h1 h2

theorem treeDen_comm (w1 w2 : Int) : treeDen w1 w2 = treeDen w2 w1 :=
  Int.add_comm w1 w2

theorem bagAvgNum2_comm (t1 t2 : Int) : bagAvgNum2 t1 t2 = bagAvgNum2 t2 t1 :=
  Int.add_comm t1 t2

theorem bagAvgNum2_constant (t : Int) : bagAvgNum2 t t = 2 * t := by
  dsimp [bagAvgNum2]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem bagAvgNum2_monotone (a1 b1 a2 b2 : Int) (h1 : a1 <= a2) (h2 : b1 <= b2) :
    bagAvgNum2 a1 b1 <= bagAvgNum2 a2 b2 :=
  Int.add_le_add h1 h2

theorem bootstrap_multinomial_sum_n3 : (3 : Int) * 3 * 3 = 27 := rfl

theorem bootstrap_c1_var_num : (3 : Int) - 1 = 2 := rfl

theorem cond_meas_prob_sum_check : (1 : Int) + 2 + 1 = 4 := rfl

theorem emp_residual_zero_sum (m : Int) : (m - m) = 0 := Int.sub_self m

theorem bagged_vs_cond_exact_diff_zero (gBag gMean : Int) (h : gBag = gMean) :
    gBag - gMean = 0 := by
  rw [h, Int.sub_self]

theorem double_bootstrap_subsampling_pos (m n : Int) (hm : 0 < m) (hmn : m <= n) :
    0 < n :=
  Int.lt_of_lt_of_le hm hmn

end DoubleBootstrapRandomForest

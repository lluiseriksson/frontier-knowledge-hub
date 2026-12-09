/-
  arXiv:2612.10411 — Tolerance-Aware Reservoir Property Prediction from Wireline Logs
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ReservoirToleranceUtility

def portfolioScore (uPor uPerm uSw : Int) : Int := 30 * uPor + 35 * uPerm + 35 * uSw
def truncatedUtil (tol err : Int) : Int := max 0 (tol - err)
def mseSum3 (m1 m2 m3 : Int) : Int := m1 + m2 + m3

theorem portfolio_weights_unit_hundred : (30 : Int) + 35 + 35 = 100 := by decide

theorem portfolio_score_upper {uPor uPerm uSw cap : Int}
    (h1 : uPor <= cap) (h2 : uPerm <= cap) (h3 : uSw <= cap) :
    portfolioScore uPor uPerm uSw <= 100 * cap := by
  unfold portfolioScore
  have s1 : 30 * uPor <= 30 * cap := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 30)
  have s2 : 35 * uPerm <= 35 * cap := Int.mul_le_mul_of_nonneg_left h2 (by decide : (0 : Int) <= 35)
  have s3 : 35 * uSw <= 35 * cap := Int.mul_le_mul_of_nonneg_left h3 (by decide : (0 : Int) <= 35)
  have hsum := Int.add_le_add (Int.add_le_add s1 s2) s3
  have h100 : (30 : Int) * cap + 35 * cap + 35 * cap = 100 * cap := by
    have hsum100 : ((30 : Int) + 35) + 35 = 100 := rfl
    rw [← Int.add_mul 30 35 cap, ← Int.add_mul (30 + 35) 35 cap, hsum100]
  rw [h100] at hsum
  exact hsum

theorem portfolio_score_nonneg {uPor uPerm uSw : Int}
    (h1 : 0 <= uPor) (h2 : 0 <= uPerm) (h3 : 0 <= uSw) :
    0 <= portfolioScore uPor uPerm uSw := by
  unfold portfolioScore
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 30) h1)
      (Int.mul_nonneg (by decide : (0 : Int) <= 35) h2))
    (Int.mul_nonneg (by decide : (0 : Int) <= 35) h3)

theorem truncated_util_nonneg (tol err : Int) : 0 <= truncatedUtil tol err :=
  Int.le_max_left 0 (tol - err)

theorem truncated_util_exact {tol : Int} (ht : 0 <= tol) : truncatedUtil tol 0 = tol := by
  unfold truncatedUtil
  rw [Int.sub_zero]
  exact Int.max_eq_right ht

theorem mse_sum3_nonneg {m1 m2 m3 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) (h3 : 0 <= m3) :
    0 <= mseSum3 m1 m2 m3 := Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem log_depth_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem reservoir_err_shift (a1 a2 c : Int) : (a1 + c) - (a2 + c) = a1 - a2 := by
  have ha : (a1 + c) - (a2 + c) = (a1 + c) + -(a2 + c) := Int.sub_eq_add_neg
  have hb : a1 - a2 = a1 + -a2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a1 c (-a2 + -c)]
  rw [Int.add_comm (-a2) (-c), ← Int.add_assoc c (-c) (-a2), Int.add_right_neg, Int.zero_add]

theorem residual_sq_even (r : Int) : (-r) * (-r) = r * r := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem saturation_partition_split (w o tot : Int) (h : w + o = tot) (ho : 0 <= o) : w <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right ho

theorem utility_weight_scale {u1 u2 w : Int} (hu : u1 <= u2) (hw : 0 <= w) :
    u1 * w <= u2 * w := Int.mul_le_mul_of_nonneg_right hu hw

theorem zero_utility_weight (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem decision_cand_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem permeability_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem porosity_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem prediction_bias_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem tolerance_slack_pos {t e : Int} (h : e < t) : 0 < t - e := Int.sub_pos.mpr h

theorem lithology_norm_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem borehole_signal_add {s1 s2 : Int} (h1 : 0 < s1) (h2 : 0 < s2) : 0 < s1 + s2 :=
  Int.add_pos h1 h2

theorem reservoir_decision_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end ReservoirToleranceUtility

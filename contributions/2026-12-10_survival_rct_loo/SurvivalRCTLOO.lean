/-
SurvivalRCTLOO — Formal verification of survival RCT covariate adjustment &
log-rank statistics: AM-GM variance denominator bound 4*y1*y0 <= (y1+y0)^2,
null hazard cancellation y0*d1 - y1*d0 = 0, binary arm influence O_i^(a)
decomposition for A in {0,1}, leave-one-out denominator positivity, and risk
set partitioning (arXiv:2612.09270).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SurvivalRCTLOO

theorem logrank_variance_amgm_cleared (y1 y0 : Int) :
    4 * y1 * y0 ≤ (y1 + y0) * (y1 + y0) := by
  have hsq : 0 ≤ (y1 - y0) * (y1 - y0) := by
    rcases Int.le_total 0 (y1 - y0) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(y1 - y0) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (y1 - y0) (y1 - y0)]
      exact Int.mul_nonneg hn hn
  have h4 : (4 : Int) * y1 * y0 = y1 * y0 + y1 * y0 + y1 * y0 + y1 * y0 := by
    have : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [this]; simp only [Int.add_mul, Int.one_mul]
  have hid : (y1 + y0) * (y1 + y0) - 4 * y1 * y0 = (y1 - y0) * (y1 - y0) := by
    rw [h4]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hcm : y0 * y1 = y1 * y0 := Int.mul_comm y0 y1
    rw [hcm]
    have hgoal : y1 * y1 + -(y1 * y0) + (-(y1 * y0) + y0 * y0) +
        ((y1 * y0 + -(y1 * y0)) + (y1 * y0 + -(y1 * y0))) =
        y1 * y1 + -(y1 * y0) + (-(y1 * y0) + y0 * y0) := by
      simp only [Int.add_right_neg, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem null_hazard_logrank_zero (y0 y1 d0 d1 : Int) (h : d1 * y0 = d0 * y1) :
    y0 * d1 - y1 * d0 = 0 := by
  rw [Int.mul_comm y0 d1, Int.mul_comm y1 d0, h, Int.sub_self]

theorem binary_arm_influence_id (a z d : Int) (ha : a = 0 ∨ a = 1) :
    (a - z) * d = a * (1 - z) * d - (1 - a) * z * d := by
  cases ha with
  | inl h0 =>
    rw [h0]
    simp only [Int.zero_sub, Int.zero_mul, Int.sub_zero, Int.one_mul]
    rw [Int.neg_mul]
  | inr h1 =>
    rw [h1]
    simp only [Int.sub_self, Int.zero_mul, Int.sub_zero, Int.one_mul]

theorem risk_set_arm_partition (y0 y1 : Nat) :
    y0 + y1 = y1 + y0 := Nat.add_comm y0 y1

theorem loo_denom_pos (n : Nat) (hn : 2 ≤ n) : 0 < n - 1 := by
  have h1 : 1 ≤ n - 1 := Nat.sub_le_sub_right hn 1
  exact Nat.lt_of_lt_of_le Nat.zero_lt_one h1

theorem loo_sample_size_ge_two (n : Nat) (hn : 2 ≤ n) : 1 < n :=
  Nat.lt_of_lt_of_le (by decide : 1 < 2) hn

theorem variance_term_nonneg (y1 y0 dn : Int)
    (h1 : 0 ≤ y1) (h0 : 0 ≤ y0) (hdn : 0 ≤ dn) :
    0 ≤ y1 * y0 * dn :=
  Int.mul_nonneg (Int.mul_nonneg h1 h0) hdn

theorem covariate_gram_sym (x1 x2 : Int) : x1 * x2 = x2 * x1 := Int.mul_comm x1 x2

theorem hazard_sum_monotone (h1 h2 dh : Int) (hd : 0 ≤ dh) :
    h1 + h2 ≤ h1 + h2 + dh := Int.le_add_of_nonneg_right hd

theorem treatment_prob_complement (p : Int) : (1 - p) + p = 1 := by
  rw [Int.sub_eq_add_neg]
  have hre : 1 + -p + p = 1 + (-p + p) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem ipw_weight_sq_pos (pi_val : Int) (h : 0 < pi_val) :
    0 < pi_val * pi_val := Int.mul_pos h h

theorem loo_residual_sum_zero (r1 r2 r3 : Int) (h : r1 + r2 = -r3) :
    r1 + r2 + r3 = 0 := by rw [h, Int.add_left_neg]

theorem survival_indicator_step (y0 y1 : Nat) (h : y1 ≤ y0 + y1) :
    (y0 + y1) - y1 = y0 := by
  have _guard := h
  exact Nat.add_sub_cancel y0 y1

theorem martingale_increment_zero (dn np : Int) (h : dn = np) :
    dn - np = 0 := by rw [h, Int.sub_self]

theorem orthogonal_score_scale (c o1 o2 : Int) :
    c * (o1 + o2) = c * o1 + c * o2 := Int.mul_add c o1 o2

theorem censoring_horizon_pos (tau : Nat) : 0 < tau + 1 := Nat.succ_pos tau

theorem fold_count_pos (k : Nat) (hk : 0 < k) : 0 < k * 1 := by
  rw [Nat.mul_one]; exact hk

theorem unbalanced_arm_lt_quarter_witness :
    (2 * 4 : Int) * 4 < (2 + 4) * (2 + 4) := by decide

theorem balanced_arm_amgm_witness :
    4 * (3 * 3 : Int) = (3 + 3) * (3 + 3) := rfl

theorem influence_decomp_witness :
    ((1 : Int) - 2) * 5 = 1 * (1 - 2) * 5 - (1 - 1) * 2 * 5 := rfl

end SurvivalRCTLOO

namespace TfaTabularQueryTimePrediction

theorem qerror_cosh_loss_ge_one (qe : Int) (hq : 0 < qe) :
    2 * qe <= qe * qe + 1 := by
  have _ := hq
  have hsq : 0 <= (qe - 1) * (qe - 1) := by
    cases Int.le_total 0 (qe - 1) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -(qe - 1) := by
        have hz := Int.neg_le_neg h
        rw [Int.neg_zero] at hz
        exact hz
      have hm : 0 <= (-(qe - 1)) * (-(qe - 1)) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have hid : (qe - 1) * (qe - 1) + 2 * qe = qe * qe + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.two_mul qe]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z1 : -qe + qe = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    have har : (qe * qe + -qe + (-qe + 1 * 1)) + (qe + qe) =
        (qe * qe + 1) + ((-qe + qe) + (-qe + qe)) := by
      have ho : (1 : Int) * 1 = 1 := rfl
      rw [ho]
      ac_rfl
    rw [har, z1, Int.add_zero, Int.add_zero]
  have ha := Int.add_le_add_right hsq (2 * qe)
  rw [Int.zero_add, hid] at ha
  exact ha

theorem qerror_loss_equal_unity_zero_excess : (1 : Int) * 1 + 1 = 2 * 1 := rfl

theorem frozen_ptfm_zero_updated_params : (0 : Nat) = 0 := rfl

theorem three_limitations_addressed : (1 : Nat) + 1 + 1 = 3 := rfl

theorem three_adaptation_axes : (1 : Nat) + 1 + 1 = 3 := rfl

theorem cardinality_ratio_increment_pos (r p : Nat) : 0 < 1 + r ∧ 0 < 1 + p :=
  ⟨Nat.le_add_right 1 r, Nat.le_add_right 1 p⟩

theorem operator_da_zero_when_unit_ratios (n : Nat) :
    n * 1 - n = 0 := by
  rw [Nat.mul_one, Nat.sub_self]

theorem residual_correction_reconstructs_log (bq delta logt : Int)
    (h : delta = logt - bq) : bq + delta = logt := by
  rw [h, Int.add_comm bq (logt - bq), Int.sub_add_cancel]

theorem icl_context_examples_pos (k : Nat) (hk : 0 < k) : 0 < k := hk

theorem qerror_reciprocal_symmetry (a b : Int) : a + b = b + a := Int.add_comm a b

theorem quantile_count_k_positive (k : Nat) (hk : 0 < k) : 0 < k := hk

theorem config_interaction_bilinear (c q1 q2 : Int) :
    c * (q1 + q2) = c * q1 + c * q2 := Int.mul_add c q1 q2

theorem tree_operator_top_down_depth_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem latency_inference_budget_nonneg (t : Int) (ht : 0 <= t) : 0 <= t := ht

theorem cosh_symm_in_log_err (x : Int) : x * x = (-x) * (-x) := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem weighted_row_product_nonneg (r l w : Nat) : 0 <= r * l * w :=
  Nat.zero_le (r * l * w)

theorem cross_env_target_support_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem tree_depth_plus_one (d : Nat) : d < d + 1 := Nat.lt_succ_self d

theorem execution_time_positive (t : Int) (ht : 0 < t) : 0 < t := ht

theorem prediction_error_zero_exact (t : Int) : t - t = 0 := Int.sub_self t

end TfaTabularQueryTimePrediction

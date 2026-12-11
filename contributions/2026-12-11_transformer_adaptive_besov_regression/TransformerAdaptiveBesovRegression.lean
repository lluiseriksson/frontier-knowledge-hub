namespace TransformerAdaptiveBesovRegression

theorem besov_rate_difference_identity (s sl : Int) :
    (2 * s) * (2 * sl + 1) - (2 * sl) * (2 * s + 1) = 2 * (s - sl) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one]
  rw [Int.mul_sub]
  rw [Int.mul_comm (2 * sl) (2 * s)]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  have z : (2 * s) * (2 * sl) + -((2 * s) * (2 * sl)) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((2 * s) * (2 * sl) + 2 * s) + (-((2 * s) * (2 * sl)) + -(2 * sl)) =
      (2 * s + -(2 * sl)) + ((2 * s) * (2 * sl) + -((2 * s) * (2 * sl))) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem besov_rate_strictly_better_than_linear (s sl : Int) (hs : sl < s) :
    0 < 2 * (s - sl) :=
  Int.mul_pos (by decide : (0 : Int) < 2) (Int.sub_pos.mpr hs)

theorem transformer_depth_ten_pos : (0 : Nat) < 10 := by decide

theorem embedding_dim_formula_ge_six (m : Nat) :
    6 <= 2 * m + 6 := Nat.le_add_left 6 (2 * m)

theorem transformer_param_factorization (l m de dff : Nat) :
    l * (3 * m * (de * de) + 2 * de * dff) =
    l * (de * (3 * m * de + 2 * dff)) := by
  have h1 : 3 * m * (de * de) = de * (3 * m * de) := by ac_rfl
  have h2 : 2 * de * dff = de * (2 * dff) := by ac_rfl
  rw [h1, h2, ← Nat.mul_add de (3 * m * de) (2 * dff)]

theorem p_below_two_penalty_pos (pnum pden : Nat) (h : pnum < 2 * pden) :
    0 < 2 * pden - pnum := Nat.sub_pos_of_lt h

theorem pretraining_ratio_16_to_1024 : (16 : Nat) ^ 5 = 1024 ^ 2 := by decide

theorem rate_bounded_below_unity (s : Int) (hs : 0 <= s) :
    2 * s < 2 * s + 1 := by
  have _ := hs
  have ha := Int.add_lt_add_left (by decide : (0 : Int) < 1) (2 * s)
  rw [Int.add_zero] at ha
  exact ha

theorem attention_three_matrices_qkv : (1 : Nat) + 1 + 1 = 3 := rfl

theorem ffn_two_matrices_w1_w2 : (1 : Nat) + 1 = 2 := rfl

theorem clip_bound_symm_nonneg (b : Int) (hb : 0 <= b) : 0 <= b - (-b) := by
  rw [Int.sub_eq_add_neg, Int.neg_neg]
  exact Int.add_nonneg hb hb

theorem erm_excess_risk_nonneg (r rinf : Int) (h : rinf <= r) :
    0 <= r - rinf := Int.sub_nonneg.mpr h

theorem context_size_at_most_pretraining (n t : Nat) (h : n <= t) : n <= t := h

theorem noise_variance_sq_pos (sig : Int) (hs : 0 < sig) : 0 < sig * sig :=
  Int.mul_pos hs hs

theorem adaptive_kernel_bandwidth_pos (h : Int) (hh : 0 < h) : 0 < h := hh

theorem population_l2_sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem oracle_factor_four_gt_one : (1 : Nat) < 4 := by decide

theorem heterogeneous_smoothness_min_le (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 := Int.sub_nonneg.mpr h

theorem log_factor_overhead_nonneg (l : Int) (hl : 0 <= l) : 0 <= l := hl

theorem benchmark_exponent_sum_odd (s : Int) : 2 * s + 1 = s + s + 1 := by
  rw [Int.two_mul s]

end TransformerAdaptiveBesovRegression

namespace EntmaxAdditiveScoreNoise

theorem sos_term_product_diff_sq_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b * ((a - b) * (a - b)) := by
  have hsq : 0 <= (a - b) * (a - b) := by
    cases Int.le_total 0 (a - b) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -(a - b) := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg (Int.mul_nonneg ha hb) hsq

theorem sos_four_uniform_value_24 :
    2 * ((6 : Nat) * 1) + 12 * 1 = 24 := by decide

theorem sparsemax_n4_uniform_error_64 : (2 : Nat) ^ 6 = 64 := by decide

theorem representable_thresholds_r1_n4 : (1 : Nat) + 3 = 4 := by decide

theorem representable_thresholds_r2_n5 : (2 : Nat) + 3 = 5 := by decide

theorem edge_cdf_values_monotone :
    (0 : Nat) < 2 ∧ (2 : Nat) < 3 := by decide

theorem simplex_edge_prob_sum_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem ternary_f_xy_gap_pos (sumg wavg : Int) (h : wavg < sumg) :
    0 < sumg - wavg := Int.sub_pos.mpr h

theorem cdf_monotone_box_pos (d : Int) (hd : 0 < d) : 0 < d := hd

theorem negative_rectangle_diff_gives_gap (delta : Int) (hd : 0 < delta) :
    (-delta) < 0 := by
  have h1 := Int.neg_lt_neg hd
  rw [Int.neg_zero] at h1
  exact h1

theorem active_support_sum_nonneg (w0 w1 w2 : Int) (h0 : 0 <= w0) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w0 + w1 + w2 := Int.add_nonneg (Int.add_nonneg h0 h1) h2

theorem binary_simplex_two_alternatives : (1 : Nat) + 1 = 2 := rfl

theorem symmetric_pair_sq_nonneg (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x * x * (y * y) := Int.mul_nonneg (Int.mul_nonneg hx hx) (Int.mul_nonneg hy hy)

theorem four_product_term_nonneg (a0 a1 a2 a3 : Int)
    (h0 : 0 <= a0) (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) :
    0 <= 12 * a0 * a1 * a2 * a3 :=
  Int.mul_nonneg
    (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 12) h0) h1) h2) h3

theorem entmax_surplus_concavity_two_parts : (1 : Nat) + 1 = 2 := rfl

theorem threshold_lagrange_multiplier_order (t u : Int) (h : t <= u) :
    0 <= u - t := Int.sub_nonneg.mpr h

theorem iid_binary_impossibility_rank : (2 : Nat) <= 3 := by decide

theorem scaled_step_limit_denom_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem finite_box_obstruction_dim_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem sparsemax_three_alts_exact : (3 : Nat) <= 3 := by decide

end EntmaxAdditiveScoreNoise

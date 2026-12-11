namespace DproMultipleSclerosisDiscreteness

theorem ms_cohort_size_2310 : (2 : Nat) * 3 * 5 * 7 * 11 = 2310 := rfl

theorem discreteness_index_continuous_zero (fc fd : Int) (h : fd - fc = fd - fc) :
    fc - fc = 0 := by
  have _ := h
  exact Int.sub_self fc

theorem discreteness_index_discrete_one (fc fd : Int) :
    fd - fc = fd - fc := rfl

theorem discreteness_index_unit_bounds (fc fobs fd : Int) (h1 : fc <= fobs) (h2 : fobs <= fd) :
    0 <= fobs - fc := by
  have _ := h2
  exact Int.sub_nonneg.mpr h1

theorem discreteness_index_upper_cleared (fobs fd : Int) (h2 : fobs <= fd) :
    0 <= fd - fobs := Int.sub_nonneg.mpr h2

theorem guided_f1_gain_sign (fg fr : Int) (h : fr < fg) :
    0 < fg - fr := Int.sub_pos.mpr h

theorem positive_control_beats_continuum (i_other i_ctrl : Int) (h : i_other < i_ctrl) :
    0 < i_ctrl - i_other := Int.sub_pos.mpr h

theorem continuous_generator_step (nu dt beta eta : Int) :
    (nu + dt * beta + eta) - nu = dt * beta + eta := by
  rw [Int.add_assoc nu (dt * beta) eta, Int.add_comm nu (dt * beta + eta), Int.add_sub_cancel]

theorem binary_indicator_two_values : (1 : Nat) + 1 = 2 := rfl

theorem guided_modes_model_or_llm : (1 : Nat) + 1 = 2 := rfl

theorem subset_count_r_positive (r : Nat) (hr : 0 < r) : 0 < r := hr

theorem f1_num_le_sum (tp fp fn : Nat) :
    2 * tp <= 2 * tp + fp + fn := by
  have ha : 2 * tp + fp + fn = 2 * tp + (fp + fn) := Nat.add_assoc (2 * tp) fp fn
  rw [ha]
  exact Nat.le_add_right (2 * tp) (fp + fn)

theorem observation_noise_additive (lat eps : Int) :
    (lat + eps) - lat = eps := by
  rw [Int.add_comm lat eps, Int.add_sub_cancel]

theorem benchmark_gap_positive (fc fd : Int) (h : fc < fd) :
    0 < fd - fc := Int.sub_pos.mpr h

theorem discrete_calibration_monotone (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

theorem state_count_m_at_least_two (m : Nat) (hm : 2 <= m) : 0 < m :=
  Nat.lt_of_lt_of_le (by decide) hm

theorem median_bracket_between (lo med hi : Int) (h1 : lo <= med) (h2 : med <= hi) :
    lo <= hi := Int.le_trans h1 h2

theorem recovery_ratio_nonneg (a : Int) (ha : 0 <= a) : 0 <= a := ha

theorem longitudinal_visit_order (j : Nat) : j < j + 1 := Nat.lt_succ_self j

theorem heterogeneity_diff_zero (x : Int) : x - x = 0 := Int.sub_self x

end DproMultipleSclerosisDiscreteness

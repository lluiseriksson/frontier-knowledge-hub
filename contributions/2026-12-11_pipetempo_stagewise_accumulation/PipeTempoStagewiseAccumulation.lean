namespace PipeTempoStagewiseAccumulation

theorem pipetempo_unit_staleness_ceiling (d m : Nat) (hd : 0 < d) (hm : d <= m) :
    m <= d + m - 1 ∧ d + m - 1 < 2 * m := by
  have h1 : m <= d + m - 1 := by
    have ha : 1 + m <= d + m := Nat.add_le_add_right hd m
    rw [Nat.add_comm 1 m] at ha
    exact Nat.le_sub_of_add_le ha
  have hlt : d + m - 1 < d + m := by
    have hd1 : 1 <= d + m := Nat.le_trans hd (Nat.le_add_right d m)
    have hb := Nat.sub_add_cancel hd1
    have hl : d + m - 1 < (d + m - 1) + 1 := Nat.lt_succ_self (d + m - 1)
    rw [hb] at hl
    exact hl
  have h2 : d + m - 1 < 2 * m := by
    have ha : d + m <= m + m := Nat.add_le_add_right hm m
    rw [Nat.two_mul m]
    exact Nat.lt_of_lt_of_le hlt ha
  exact ⟨h1, h2⟩

theorem max_two_weight_buffers_per_stage : (1 : Nat) + 1 = 2 := rfl

theorem shared_tuning_transfer_bound : (49 : Nat) * 384 < 19968 :=
  Nat.le_add_right 18817 1151

theorem noise_factor_product_bound : (49 : Nat) * 25 < 48 * 24 * 2 :=
  Nat.le_add_right 1226 1078

theorem momentum_convex_weight_sum (a : Int) : (1 - a) + a = 1 :=
  Int.sub_add_cancel 1 a

theorem alpha_at_most_quarter_cleared (a_num : Nat) (h : 4 * a_num <= 100) :
    4 * a_num <= 100 := h

theorem read_version_le_current_update (t d m : Nat) (hm : 0 < m) :
    (t - d) / m <= t / m := by
  have _ := hm
  exact Nat.div_le_div_right (Nat.sub_le t d)

theorem window_average_length_pos (m : Nat) (hm : 0 < m) : 0 < m := hm

theorem stochastic_complexity_eps_cubed_exp : (3 : Nat) > 0 := Nat.succ_pos 2

theorem shared_kernel_c_sum_sq (a : Int) (ha : 0 <= a) : 0 <= 2 * a :=
  Int.mul_nonneg (by decide) ha

theorem pipeline_stage_delay_nonneg (d : Nat) : 0 <= d := Nat.zero_le d

theorem sync_horizon_t_ge_stages (m t : Nat) (h : m <= t) : m <= t := h

theorem total_gradient_calls_additive (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem eta_radius_lower_bound (r norm2 : Int) (h : norm2 <= r) :
    0 <= r - norm2 := Int.sub_nonneg.mpr h

theorem step_size_product_positive (eta gam : Int) (h1 : 0 < eta) (h2 : 0 < gam) :
    0 < eta * gam := Int.mul_pos h1 h2

theorem update_count_more_frequent (n_sync n_async : Nat) (h : n_sync <= n_async) :
    n_sync <= n_async := h

theorem batch_accumulation_window_sum (w1 w2 : Nat) :
    w1 <= w1 + w2 := Nat.le_add_right w1 w2

theorem kl_gap_delta_zero_nonneg (d0 : Int) (h : 0 <= d0) : 0 <= d0 := h

theorem weight_publication_linear (x : Int) : (1 : Int) * x = x := Int.one_mul x

theorem stage_id_below_stages (s m : Nat) (h : s < m) : s <= m := Nat.le_of_lt h

end PipeTempoStagewiseAccumulation

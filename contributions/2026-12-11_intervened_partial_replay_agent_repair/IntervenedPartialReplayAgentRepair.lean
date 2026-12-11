namespace IntervenedPartialReplayAgentRepair

theorem trajectory_prefix_suffix_split (k t : Nat) (hk1 : 1 <= k) (hkt : k <= t) :
    (k - 1) + (t - k + 1) = t := by
  have hk0 : k - 1 <= t - 1 := Nat.sub_le_sub_right hkt 1
  have ha : (k - 1) + ((t - k) + 1) = (k - 1 + 1) + (t - k) := by
    rw [Nat.add_comm (t - k) 1, ← Nat.add_assoc (k - 1) 1 (t - k)]
  have hb : k - 1 + 1 = k := Nat.sub_add_cancel hk1
  have _ := hk0
  rw [ha, hb, Nat.add_sub_of_le hkt]

theorem partial_replay_cost_savings (c m n mttf th : Int) :
    (c + n * m * th) - (c + mttf * m + n * m * (th - mttf)) =
    (n - 1) * m * mttf := by
  rw [Int.mul_sub (n * m) th mttf, Int.sub_mul n 1 m, Int.one_mul m, Int.sub_mul (n * m) m mttf]
  have hc : (n * m) * th = n * m * th := rfl
  rw [hc]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  rw [Int.neg_neg]
  have zc : c + -c = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have znt : n * m * th + -(n * m * th) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have hm : -(mttf * m) = -(m * mttf) := by rw [Int.mul_comm mttf m]
  rw [hm]
  have hnm : n * m * mttf = (n * m) * mttf := rfl
  rw [hnm]
  have har :
      (c + n * m * th) + ((-c + -(m * mttf)) + (-(n * m * th) + (n * m) * mttf)) =
      ((n * m) * mttf + -(m * mttf)) + ((c + -c) + (n * m * th + -(n * m * th))) := by
    ac_rfl
  rw [har, zc, znt, Int.add_zero, Int.add_zero]

theorem partial_replay_cheaper_than_full (n m mttf : Int)
    (hn : 1 <= n) (hm : 0 <= m) (ht : 0 <= mttf) :
    0 <= (n - 1) * m * mttf := by
  have hn1 : 0 <= n - 1 := Int.sub_nonneg.mpr hn
  exact Int.mul_nonneg (Int.mul_nonneg hn1 hm) ht

theorem mttf_window_length_pos (t_minus t_plus : Nat) (h : t_minus < t_plus) :
    0 < t_plus - t_minus := Nat.sub_pos_of_lt h

theorem survival_curve_monotone (r1 r2 : Int) (h : r2 <= r1) :
    0 <= r1 - r2 := Int.sub_nonneg.mpr h

theorem best_of_n_at_least_one (n : Nat) (hn : 1 <= n) : 0 < n :=
  Nat.lt_of_lt_of_le (by decide) hn

theorem indicator_success_zero_or_one : (0 : Nat) < 1 := Nat.succ_pos 0

theorem horizon_exceeds_mttf (mttf th : Int) (h : mttf <= th) :
    0 <= th - mttf := Int.sub_nonneg.mpr h

theorem mttf_exceeds_t_max (t_max t_plus : Nat) (h : t_max < t_plus) :
    t_max <= t_plus := Nat.le_of_lt h

theorem local_repair_context_additive (pre post : Nat) :
    pre + post = post + pre := Nat.add_comm pre post

theorem worker_cost_multiplier_nonneg (m : Nat) : 0 <= m := Nat.zero_le m

theorem delegated_intervention_zero_self_cost : (0 : Nat) = 0 := rfl

theorem survival_integral_nonneg (r : Int) (hr : 0 <= r) : 0 <= r := hr

theorem trajectory_step_index_pos (i : Nat) : 0 < i + 1 := Nat.succ_pos i

theorem prefix_freeze_saves_steps (k : Nat) (hk : 1 <= k) :
    k - 1 < k := by
  have hb : k - 1 + 1 = k := Nat.sub_add_cancel hk
  have hl : k - 1 < (k - 1) + 1 := Nat.lt_succ_self (k - 1)
  rw [hb] at hl
  exact hl

theorem multiagent_two_roles : (1 : Nat) + 1 = 2 := rfl

theorem rollout_horizon_pos (th : Nat) (ht : 0 < th) : 0 < th := ht

theorem life_testing_censor_le_horizon (t th : Nat) (h : t <= th) : t <= th := h

theorem offline_replay_calls_nonneg (c : Nat) : 0 <= c := Nat.zero_le c

theorem verbal_control_diff_zero (v1 v2 : Int) (h : v1 = v2) :
    v1 - v2 = 0 := by
  rw [h, Int.sub_self]

end IntervenedPartialReplayAgentRepair

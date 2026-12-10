namespace ReplayConsistencyRobot

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem replay_dof_eight : (4 : Nat) + 4 = 8 := rfl

theorem metric_step_sq_nonneg (pt ph : Int) :
    0 <= (pt - ph) * (pt - ph) :=
  sq_nonneg (pt - ph)

theorem exact_replay_zero_error (p : Int) :
    (p - p) * (p - p) = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem trace_so3_interval (tr : Int) (_h1 : -1 <= tr) (h2 : tr <= 3) :
    tr - 1 <= 2 :=
  Int.sub_le_sub_right h2 1

theorem curated_cutoff_monotone (m n : Nat) (h : m <= n) :
    0 <= n - m := by
  have _h := h
  exact Nat.zero_le (n - m)

theorem open_loop_chunk_step (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem rollout_horizon_pos (h : Nat) (hh : 1 <= h) :
    0 < h :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hh

theorem discrepancy_rank_trans (e1 e2 e3 : Int)
    (h1 : e1 <= e2) (h2 : e2 <= e3) :
    e1 <= e3 :=
  Int.le_trans h1 h2

theorem rotation_trace_identity_self : ((3 : Int) - 1) / 2 = 1 := rfl

theorem position_error_norm_nonneg (x y z : Int) :
    0 <= x * x + y * y + z * z :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg x) (sq_nonneg y)) (sq_nonneg z)

theorem scale_sigma_pos (s : Int) (hs : 0 < s) :
    0 < s * s :=
  Int.mul_pos hs hs

theorem gripper_dim_sum (dg : Nat) : dg <= dg + 1 := Nat.le_succ dg

theorem synthetic_filter_partition (m rem tot : Nat) (h : m + rem = tot) :
    tot - m = rem := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem inverse_dynamics_match (a1 a2 : Int) (h : a1 = a2) :
    a1 - a2 = 0 := by
  rw [h, Int.sub_self]

theorem flow_matching_residual_sq (g e x : Int) :
    0 <= (g - (e - x)) * (g - (e - x)) :=
  sq_nonneg (g - (e - x))

theorem trajectory_time_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem cycle_error_assoc (e1 e2 e3 : Int) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Int.add_assoc e1 e2 e3

theorem zero_noise_action : (0 : Int) * 1 = 0 := rfl

theorem replay_sym_metric (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) := by
  have g : a - b = -(b - a) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [g]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem boundary_reset_step : (0 : Nat) < 1 := Nat.zero_lt_succ 0

end ReplayConsistencyRobot

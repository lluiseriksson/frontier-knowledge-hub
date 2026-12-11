namespace GenerativeActionSynthesis

theorem action_residual_reconstructs (s a : Int) :
    s + (a - s) = a := by
  rw [Int.sub_eq_add_neg]
  have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : s + (a + -s) = a + (s + -s) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem freespace_zero_residual_equiv (s a : Int) (h : a = s) :
    a - s = 0 := by
  rw [h, Int.sub_self]

theorem residual_uniqueness (s r1 r2 : Int) (h : s + r1 = s + r2) :
    r1 = r2 :=
  Int.add_left_cancel h

theorem fm_path_start (x0 x1 : Int) : (1 - 0) * x0 + 0 * x1 = x0 := by
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem fm_path_end (x0 x1 : Int) : (1 - 1) * x0 + 1 * x1 = x1 := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem fm_path_secant (l1 l2 x0 x1 : Int) :
    ((1 - l2) * x0 + l2 * x1) - ((1 - l1) * x0 + l1 * x1) =
      (l2 - l1) * (x1 - x0) := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]
  rw [Int.one_mul, Int.mul_sub, Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have zx : x0 + -x0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((x0 + -(l2 * x0)) + l2 * x1) + ((-x0 + l1 * x0) + -(l1 * x1)) =
      ((l2 * x1 + -(l2 * x0)) + (-(l1 * x1) + l1 * x0)) + (x0 + -x0) := by ac_rfl
  rw [har, zx, Int.add_zero]

theorem progress_ge_success_episode (k s : Nat) (h : 1 * k <= s) :
    1 * k <= s := h

theorem progress_sum_bounded_two (s1 s2 k : Nat) (h1 : s1 <= k) (h2 : s2 <= k) :
    s1 + s2 <= 2 * k := by
  have h2k : k + k = 2 * k := (Nat.two_mul k).symm
  rw [← h2k]
  exact Nat.add_le_add h1 h2

theorem bayesian_posterior_mean_pos (s f : Nat) :
    0 < s + 1 ∧ s + 1 < s + f + 2 := by
  refine And.intro (Nat.succ_pos s) ?_
  have h : s + 1 < (s + 1) + (f + 1) := by
    exact Nat.lt_add_of_pos_right (Nat.succ_pos f)
  have har : (s + 1) + (f + 1) = s + f + 2 := by
    rw [Nat.add_assoc s 1 (f + 1), Nat.add_comm 1 (f + 1), Nat.add_assoc f 1 1, ← Nat.add_assoc s f 2]
  rw [← har]
  exact h

theorem ik_objective_four_terms_nonneg (wp wr wu wt lp lr lu lt : Int)
    (hwp : 0 <= wp) (hwr : 0 <= wr) (hwu : 0 <= wu) (hwt : 0 <= wt)
    (hlp : 0 <= lp) (hlr : 0 <= lr) (hlu : 0 <= lu) (hlt : 0 <= lt) :
    0 <= wp * lp + wr * lr + wu * lu + wt * lt :=
  Int.add_nonneg
    (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hwp hlp) (Int.mul_nonneg hwr hlr))
      (Int.mul_nonneg hwu hlu))
    (Int.mul_nonneg hwt hlt)

theorem beta_trial_total_count (s f : Nat) :
    (s + 1) + (f + 1) = s + f + 2 := by
  rw [Nat.add_assoc s 1 (f + 1), Nat.add_comm 1 (f + 1), Nat.add_assoc f 1 1, ← Nat.add_assoc s f 2]

theorem contact_force_gap_nonzero (a s : Int) (h : s < a) : 0 < a - s :=
  Int.sub_pos.mpr h

theorem pip_mcp_joint_coupling_diff (q1 q2 : Int) :
    q1 - q2 = -(q2 - q1) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem fm_velocity_target_zero_err (x0 x1 : Int) :
    (x1 - x0) - (x1 - x0) = 0 := Int.sub_self (x1 - x0)

theorem smoothness_regularization_nonneg (q1 q2 : Int) :
    0 <= (q2 - q1) * (q2 - q1) :=
  match Int.le_total 0 (q2 - q1) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (q2 - q1) (q2 - q1)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem six_zero_shot_tasks_count : (4 : Nat) + 2 = 6 := rfl

theorem heuristic_offset_error_strict (e_gas e_heur : Int) (h : e_gas < e_heur) :
    0 < e_heur - e_gas := Int.sub_pos.mpr h

theorem multi_frame_context_span (past fut : Nat) : past + 1 + fut = 1 + past + fut := by
  rw [Nat.add_comm past 1]

theorem teleop_action_bounded_within_limits (qmin q qmax : Int)
    (h1 : qmin <= q) (h2 : q <= qmax) : qmin <= qmax :=
  Int.le_trans h1 h2

theorem episode_success_partition (s f n : Nat) (h : s + f = n) :
    s <= n := by
  rw [← h]
  exact Nat.le_add_right s f

end GenerativeActionSynthesis

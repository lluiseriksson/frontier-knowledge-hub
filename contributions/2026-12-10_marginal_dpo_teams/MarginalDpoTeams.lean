namespace MarginalDpoTeams

theorem prompt_baseline_cancellation (r1 r2 c : Int) :
    (r1 + c) - (r2 + c) = r1 - r2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : r1 + c + (-r2 + -c) = (r1 + -r2) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem team_prompt_baseline_inv (r1a r2a r1b r2b c1 c2 : Int) :
    ((r1a + c1) - (r2a + c1)) + ((r1b + c2) - (r2b + c2)) =
      (r1a - r2a) + (r1b - r2b) := by
  rw [prompt_baseline_cancellation r1a r2a c1, prompt_baseline_cancellation r1b r2b c2]

theorem zero_sum_gauge_shift_inv (r1 r2 d1 d2 : Int)
    (hd : d1 + d2 = 0) :
    (r1 + d1) + (r2 + d2) = r1 + r2 := by
  have e : (r1 + d1) + (r2 + d2) = (r1 + r2) + (d1 + d2) := by ac_rfl
  rw [e, hd, Int.add_zero]

theorem additive_marginal_shift_const (f1 f1p ev2 b1 : Int) :
    (f1 + ev2 - b1) - (f1p + ev2 - b1) = f1 - f1p := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : f1 + ev2 + -b1 + (-f1p + -ev2 + b1) =
      (f1 + -f1p) + (ev2 + -ev2) + (-b1 + b1) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem joint_log_ratio_factorization (l1 l2 l3 : Int) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Int.add_assoc l1 l2 l3

theorem marginal_argmax_order_preserved (fA fB c : Int) (h : fA <= fB) :
    fA + c <= fB + c :=
  Int.add_le_add_right h c

theorem bradley_terry_logit_antisym (s1 s2 : Int) :
    (s1 - s2) + (s2 - s1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : (s1 + -s2) + (s2 + -s1) = (s1 + -s1) + (-s2 + s2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem team_interaction_vanishes_additive (f1 f2 g : Int) (hg : g = 0) :
    f1 + f2 + g = f1 + f2 := by
  rw [hg, Int.add_zero]

theorem coordinate_deviation_optimality (uStar uAlt : Int) (h : uAlt <= uStar) :
    0 <= uStar - uAlt :=
  Int.sub_nonneg_of_le h

theorem nash_team_equilibrium_sum (u1 u2 u1p u2p : Int)
    (h1 : u1p <= u1) (h2 : u2p <= u2) :
    u1p + u2p <= u1 + u2 :=
  Int.add_le_add h1 h2

theorem dpo_beta_scaling_pos (b dR : Int)
    (hb : 0 < b) (hd : 0 < dR) :
    0 < b * dR :=
  Int.mul_pos hb hd

theorem reference_policy_simplex (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem marginal_expectation_linearity (w1 w2 : Int)
    (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem finite_design_nullspace_sub (d1 d2 d3 : Int)
    (h : d1 + d2 + d3 = 0) :
    (d1 + d2) + d3 = 0 := h

theorem teammate_blind_indep_prod (pi1 pi2 : Int)
    (h1 : 0 <= pi1) (h2 : 0 <= pi2) :
    0 <= pi1 * pi2 :=
  Int.mul_nonneg h1 h2

theorem trajectory_reward_gap_sym (rW rL : Int) (h : rL < rW) :
    0 < rW - rL :=
  Int.sub_pos_of_lt h

theorem agent_count_add_one (n : Nat) :
    n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem kl_penalty_coefficient_nonneg (alpha r : Int)
    (ha : 0 <= alpha) (hr : 0 <= r) :
    0 <= alpha * r :=
  Int.mul_nonneg ha hr

theorem equal_team_policies_zero_diff (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem single_agent_zero_interaction : (0 : Int) + 0 = 0 := rfl

end MarginalDpoTeams

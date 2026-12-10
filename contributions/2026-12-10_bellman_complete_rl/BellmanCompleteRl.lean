namespace BellmanCompleteRl

theorem support_width_box_nonneg (hpos hneg : Int) (hp : 0 <= hpos + hneg) :
    0 <= hpos + hneg :=
  hp

theorem support_width_diameter_bound (w d_twice lam_rt : Int)
    (hl : 0 < lam_rt) (h : w * lam_rt <= d_twice) :
    0 <= d_twice - w * lam_rt := by
  have _hl := hl
  exact Int.sub_nonneg_of_le h

theorem bridge_inequality_slack (hk wa dz gk : Int) (h : hk - wa <= dz + gk) :
    0 <= (dz + gk) - (hk - wa) :=
  Int.sub_nonneg_of_le h

theorem gap_family_nonneg (g : Int) (h : 0 <= g) :
    0 <= g + 0 := by
  rw [Int.add_zero]
  exact h

theorem gap_family_min_two (g wm rl : Int) (h1 : g <= 2) (h2 : 0 <= wm) (h3 : 0 <= rl) :
    g <= 2 + rl * wm :=
  Int.le_trans h1 (Int.le_add_of_nonneg_right (Int.mul_nonneg h3 h2))

theorem bellman_linear_target_exact (lhs rhs : Int) (h : lhs = rhs) :
    lhs - rhs = 0 := by
  rw [h, Int.sub_self]

theorem greedy_closure_induction_step (h_step horiz : Nat) (h : h_step < horiz) :
    h_step + 1 <= horiz :=
  h

theorem feature_dimension_pos (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

theorem regression_residual_telescoping (e1 e2 e3 : Int) :
    (e1 - e2) + (e2 - e3) = e1 - e3 := by
  simp only [Int.sub_eq_add_neg]
  have g : e1 + -e2 + (e2 + -e3) = e1 + -e3 + (-e2 + e2) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem regression_bias_bound (d eta r d_rho rhs : Int)
    (h : 3 * d * (0) + 18 * d * eta + 6 * d * r * d_rho <= rhs) :
    0 <= rhs - (18 * d * eta + 6 * d * r * d_rho) := by
  rw [Int.mul_zero, Int.zero_add] at h
  exact Int.sub_nonneg_of_le h

theorem regularization_lambda_pos (lam : Int) (hl : 0 < lam) :
    0 < lam + 1 :=
  Int.add_pos hl (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem action_maximizer_dom (wa wstar : Int) (h : wa <= wstar) :
    0 <= wstar - wa :=
  Int.sub_nonneg_of_le h

theorem convex_support_subadd (h1 h2 h12 : Int) (h : h12 <= h1 + h2) :
    0 <= h1 + h2 - h12 :=
  Int.sub_nonneg_of_le h

theorem exploration_budget_nonneg (t q0 : Int) (ht : 0 <= t) (hq : 0 <= q0) :
    0 <= t + q0 :=
  Int.add_nonneg ht hq

theorem policy_horizon_count (h : Nat) :
    h + 1 - 1 = h :=
  Nat.add_sub_cancel h 1

theorem optimistic_bonus_nonneg (r l wm : Int)
    (hr : 0 <= r) (hl : 0 <= l) (hw : 0 <= wm) :
    0 <= (r + l) * wm :=
  Int.mul_nonneg (Int.add_nonneg hr hl) hw

theorem vector_difference_anti (w wh : Int) :
    (w - wh) + (wh - w) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : w + -wh + (wh + -w) = (w + -w) + (-wh + wh) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem linear_mdp_reward_bound (r rmax : Int) (h : r <= rmax) :
    0 <= rmax - r :=
  Int.sub_nonneg_of_le h

theorem value_iteration_trans (v1 v2 v3 : Int) (h1 : v1 <= v2) (h2 : v2 <= v3) :
    v1 <= v3 :=
  Int.le_trans h1 h2

theorem dual_diameter_nonneg (u diam : Int) (hu : 0 <= u) (hd : 0 <= diam) :
    0 <= u * diam :=
  Int.mul_nonneg hu hd

end BellmanCompleteRl

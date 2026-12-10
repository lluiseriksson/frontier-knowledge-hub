namespace DeltaPlanTracking

theorem exact_one_step_tracking_cleared (h aM r mZ mDZ c : Int)
    (hr : r = h * aM + mZ + c) :
    h * aM - (r + mDZ) = -(mZ + mDZ + c) := by
  rw [hr]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : h * aM + (-(h * aM) + -mZ + -c + -mDZ) =
      (-mZ + -mDZ + -c) + (h * aM + -(h * aM)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem optimal_newton_damping_unit (h d r : Int)
    (hhd : h * d = r) (hd : 0 < d) (hr : 0 < r) :
    r * d = d * (h * d) ∧ 0 < d * r := by
  rw [hhd]
  exact ⟨Int.mul_comm r d, Int.mul_pos hd hr⟩

theorem kkt_stationarity_zero_gradient (h aStar b : Int)
    (hkkt : h * aStar + b = 0) :
    h * aStar = -b := by
  apply Int.add_left_cancel (a := b)
  rw [Int.add_comm b (h * aStar), hkkt, Int.add_right_neg]

theorem spd_hessian_2x2_det_pos (h00 h11 h01 : Int)
    (h : h01 * h01 < h00 * h11) :
    0 < h00 * h11 - h01 * h01 :=
  Int.sub_pos_of_lt h

theorem sensitivity_linear_perturbation (a0 m dz : Int) :
    (a0 - m * dz) - a0 = -(m * dz) := by
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_comm a0 (-(m * dz)), Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem quadratic_cost_decrease (r d : Int) (hr : 0 <= r) (hd : r = d) :
    0 <= r * d := by
  rw [← hd]
  exact Int.mul_nonneg hr hr

theorem stage_plus_terminal_cost_nonneg (s v : Int)
    (hs : 0 <= s) (hv : 0 <= v) :
    0 <= s + v :=
  Int.add_nonneg hs hv

theorem warm_start_shift_preserves_horizon (t : Nat) (ht : 1 <= t) :
    (t - 1) + 1 = t :=
  Nat.sub_add_cancel ht

theorem mpc_horizon_action_dim (t da : Nat) :
    t * da = da * t :=
  Nat.mul_comm t da

theorem exact_taylor_remainder_zero_quad (dz : Int) (h : dz = 0) :
    dz * dz = 0 := by
  rw [h, Int.mul_zero]

theorem residual_norm_monotone_shrink (r0 r1 : Int) (h : r1 <= r0) :
    0 <= r0 - r1 :=
  Int.sub_nonneg_of_le h

theorem line_search_interval_nonempty : (0 : Int) < 1 := Int.le.intro 0 rfl

theorem cross_hessian_bilinear_sym (a m dz : Int) :
    a * (m * dz) = (a * m) * dz :=
  (Int.mul_assoc a m dz).symm

theorem inverse_hessian_scaling (h invH x : Int) (hi : h * invH = 1) :
    (h * invH) * x = x := by
  rw [hi, Int.one_mul]

theorem zero_state_shift_no_correction (r : Int) :
    r + 0 = r :=
  Int.add_zero r

theorem goal_tracking_error_sq_nonneg (z zGoal : Int) :
    0 <= (z - zGoal) * (z - zGoal) := by
  match Int.le_total 0 (z - zGoal) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(z - zGoal) := by
      have ht := Int.add_le_add_right h (-(z - zGoal))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(z - zGoal)) * (-(z - zGoal)) = (z - zGoal) * (z - zGoal) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem frame_budget_latency_bound (tComp tFrame : Int) (h : tComp <= tFrame) :
    0 <= tFrame - tComp :=
  Int.sub_nonneg_of_le h

theorem nominal_rollout_cost_add (c1 c2 c3 : Int) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Int.add_assoc c1 c2 c3

theorem convex_objective_lower_bound (jMin jCur : Int) (h : jMin <= jCur) :
    0 <= jCur - jMin :=
  Int.sub_nonneg_of_le h

theorem zero_step_zero_update : (0 : Int) * 0 = 0 := rfl

end DeltaPlanTracking

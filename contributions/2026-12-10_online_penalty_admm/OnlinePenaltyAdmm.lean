namespace OnlinePenaltyAdmm

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem lyapunov_term_nonneg (l1 l2 b1 b2 rho : Int) (hr : 0 <= rho) :
    0 <= (l1 * l1 + l2 * l2) + rho * (b1 * b1 + b2 * b2) :=
  Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg l1) (int_sq_nonneg l2))
    (Int.mul_nonneg hr (Int.add_nonneg (int_sq_nonneg b1) (int_sq_nonneg b2)))

theorem path_length_add_nonneg (p s : Int) (hp : 0 <= p) (hs : 0 <= s) :
    0 <= p + s :=
  Int.add_nonneg hp hs

theorem residual_bound_numerator_nonneg (v0 c0 c1 pk : Int)
    (hv : 0 <= v0) (hc0 : 0 <= c0) (hc1 : 0 <= c1) (hpk : 0 <= pk) :
    0 <= v0 + c0 + c1 * pk :=
  Int.add_nonneg (Int.add_nonneg hv hc0) (Int.mul_nonneg hc1 hpk)

theorem residual_denominator_pos (rmin : Int) (km1 : Int)
    (hr : 0 < rmin) (hk : 0 < km1) :
    0 < rmin * km1 :=
  Int.mul_pos hr hk

theorem penalty_range_sandwich (rmin r rmax : Int)
    (h1 : rmin <= r) (h2 : r <= rmax) :
    rmin <= rmax :=
  Int.le_trans h1 h2

theorem admm_merit_sub_nonneg (fk fstar : Int) (h : fstar <= fk) :
    0 <= fk - fstar :=
  Int.sub_nonneg_of_le h

theorem merit_max_dom_sub (sub viol merit : Int)
    (hs : sub <= merit) (hv : viol <= merit) :
    sub + viol <= merit + merit :=
  Int.add_le_add hs hv

theorem ogd_regret_terms_nonneg (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

theorem dual_multiplier_update (lam rho r : Int) :
    lam + rho * r - lam = rho * r := by
  rw [Int.add_comm lam (rho * r), Int.add_sub_cancel]

theorem primal_residual_sq_sum (r1 r2 d1 d2 : Int) :
    0 <= (r1 * r1 + r2 * r2) + (d1 * d1 + d2 * d2) :=
  Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg r1) (int_sq_nonneg r2))
    (Int.add_nonneg (int_sq_nonneg d1) (int_sq_nonneg d2))

theorem grouped_penalty_blocks (q : Nat) :
    0 < q + 1 :=
  Nat.succ_pos q

theorem step_count_ge_two (k : Nat) (h : 2 <= k) :
    1 <= k - 1 := by
  have hk : k = (k - 2) + 2 := (Nat.sub_add_cancel h).symm
  rw [hk]
  exact Nat.succ_le_succ (Nat.zero_le (k - 2))

theorem penalty_variation_telescope (u0 u1 u2 : Int) :
    (u2 - u1) + (u1 - u0) = u2 - u0 := by
  have hu1 : u1 + -u1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-u1) u1 (-u0), Int.add_comm (-u1) u1, hu1, Int.zero_add]

theorem convexity_saddle_diff (f_new f_star r : Int)
    (h : f_new + r <= f_star) :
    f_new - f_star <= -r := by
  have h1 := Int.add_le_add_right h (-f_star)
  have hf : f_star + -f_star = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [hf] at h1
  have h2 := Int.add_le_add_right h1 (-r)
  rw [Int.zero_add] at h2
  have hr : r + -r = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (f_new + r) + -f_star + -r = f_new + -f_star := by
    have hassoc : (f_new + r) + -f_star + -r = (f_new + -f_star) + (r + -r) := by ac_rfl
    rw [hassoc, hr, Int.add_zero]
  rw [heq, ← Int.sub_eq_add_neg] at h2
  exact h2

theorem frozen_regret_eta_pos (e : Int) (he : 0 < e) :
    0 < 2 * e :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) he

theorem constraint_slack_nonneg (a b : Int) (h : b <= a) :
    0 <= a - b :=
  Int.sub_nonneg_of_le h

theorem monotone_min_residual (r1 r2 : Int) (h : r1 <= r2) :
    r1 <= r2 + 0 := by
  rw [Int.add_zero]
  exact h

theorem clipped_gradient_norm_bound (g gmax : Int) (h : g <= gmax) :
    0 <= gmax - g :=
  Int.sub_nonneg_of_le h

theorem zero_path_stationary (u : Int) :
    u - u = 0 :=
  Int.sub_self u

end OnlinePenaltyAdmm

namespace LlmStatespaceGovernance

theorem quadratic_central_diff_exact (a z e : Int) :
    (a * ((z + e) * (z + e)) - a * ((z - e) * (z - e))) =
      4 * a * z * e := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have eez : e * z = z * e := Int.mul_comm e z
  rw [eez]
  simp only [Int.neg_add, Int.neg_neg]
  have ec : a * (z * z) + a * (z * e) + (a * (z * e) + a * (e * e)) +
      (-(a * (z * z)) + a * (z * e) + (a * (z * e) + -(a * (e * e)))) =
      (a * (z * e) + a * (z * e) + (a * (z * e) + a * (z * e))) +
        ((a * (z * z) + -(a * (z * z))) + (a * (e * e) + -(a * (e * e)))) := by ac_rfl
  have c4 : 4 * a * z * e = a * (z * e) + a * (z * e) + (a * (z * e) + a * (z * e)) := by
    rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl]
    simp only [Int.add_mul, Int.one_mul, Int.mul_assoc]
    ac_rfl
  rw [ec, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, c4]

theorem mahalanobis_2x2_spd_form (x y : Int) :
    3 * (x * x) + 2 * (x * y) + 2 * (y * y) =
      (x + y) * (x + y) + 2 * (x * x) + y * y := by
  simp only [Int.add_mul, Int.mul_add]
  have eyx : y * x = x * y := Int.mul_comm y x
  rw [eyx, Int.two_mul (x * y), Int.two_mul (x * x), Int.two_mul (y * y)]
  have e3 : 3 * (x * x) = x * x + x * x + x * x := by
    rw [show (3 : Int) = 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [e3]
  ac_rfl

theorem pareto_convex_simplex_two (l1 l2 : Int) (h : l1 + l2 = 1) :
    1 - l1 = l2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem state_drift_nonneg (a h b kl : Int)
    (ha : 0 <= a) (hh : 0 <= h) (hb : 0 <= b) (hk : 0 <= kl) :
    0 <= a * h + b * kl :=
  Int.add_nonneg (Int.mul_nonneg ha hh) (Int.mul_nonneg hb hk)

theorem compliance_odds_safe (pc pv : Int) (h : pv <= pc) :
    0 <= pc - pv :=
  Int.sub_nonneg_of_le h

theorem hull_x_envelope_bound (x hx : Int) (h : hx <= x) :
    0 <= x - hx :=
  Int.sub_nonneg_of_le h

theorem hull_y_envelope_bound (y hy : Int) (h : y <= hy) :
    0 <= hy - y :=
  Int.sub_nonneg_of_le h

theorem eps_perturbation_pos (eps : Int) (h : 1 <= eps) :
    0 < 2 * eps :=
  Int.mul_pos (Int.le.intro 1 rfl) (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h)

theorem affine_shift_invariant (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem state_space_horizon_pos (t : Nat) :
    1 <= t + 1 :=
  Nat.succ_le_succ (Nat.zero_le t)

theorem trajectory_step_monotone (b1 b2 : Int) (h : b2 <= b1) :
    0 <= b1 - b2 :=
  Int.sub_nonneg_of_le h

theorem spd_determinant_five : (3 : Int) * 2 - 1 * 1 = 5 := rfl

theorem steering_gain_nonneg (k g : Int) (hk : 0 <= k) (hg : 0 <= g) :
    0 <= k * g :=
  Int.mul_nonneg hk hg

theorem compliance_prob_sum_one (p1 p2 : Int) (h : p1 + p2 = 1) :
    p2 + p1 = 1 := by
  rw [Int.add_comm, h]

theorem entropy_nonneg_margin (h1 h2 : Int) (h : h1 <= h2) :
    h1 + 1 <= h2 + 1 :=
  Int.add_le_add_right h 1

theorem kl_divergence_zero_match (z : Int) :
    z - z = 0 :=
  Int.sub_self z

theorem linear_coeff_central_diff (b z e : Int) :
    (b * (z + e) - b * (z - e)) = 2 * b * e := by
  rw [← Int.mul_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ex : z + e + (-z + e) = (e + e) + (z + -z) := by ac_rfl
  rw [ex, Int.add_right_neg, Int.add_zero, ← Int.two_mul e, ← Int.mul_assoc, Int.mul_comm b 2]

theorem envelope_midpoint_x : (1 : Nat) + 3 = 2 * 2 := rfl

theorem envelope_midpoint_y : (5 : Nat) + 7 = 2 * 6 := rfl

theorem zero_violation_hull_zero : (0 : Int) * 18 = 0 := rfl

end LlmStatespaceGovernance

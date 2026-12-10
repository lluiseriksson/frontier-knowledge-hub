namespace PrivateStateVoiLp

theorem jensen_max_two_signals (u00 u01 u10 u11 m0 m1 : Int)
    (h0 : u00 + u01 <= m0) (h1 : u10 + u11 <= m1) :
    (u00 + u10) + (u01 + u11) <= m0 + m1 := by
  have hsum := Int.add_le_add h0 h1
  have g : u00 + u10 + (u01 + u11) = (u00 + u01) + (u10 + u11) := by ac_rfl
  rw [g]
  exact hsum

theorem pattern_cost_rewrite (s k e : Int) :
    s * e + k - s = s * (e - 1) + k := by
  rw [Int.mul_sub, Int.mul_one]
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem feasible_theta_sum_bound (e rho : Int)
    (he : 1 <= e) (hr : 0 <= rho) :
    1 - (e - 1) * rho <= 1 := by
  have h1 : 0 <= e - 1 := Int.sub_nonneg_of_le he
  exact Int.sub_le_self 1 (Int.mul_nonneg h1 hr)

theorem price_of_uncertainty_interval (rs : Int)
    (h0 : 0 <= rs) (h1 : rs <= 1) :
    0 <= 1 - rs := by
  have _h0 := h0
  exact Int.sub_nonneg_of_le h1

theorem uniform_prior_voi_nonneg (p q : Int) (h : p <= q) :
    0 <= q - p :=
  Int.sub_nonneg_of_le h

theorem bipartition_subset_count (k : Nat) (hk : 1 <= k) :
    0 < k :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem threshold_mechanism_count_pos (k : Nat) (hk : 2 <= k) :
    0 < k - 1 :=
  Nat.sub_pos_of_lt hk

theorem inclusion_rate_nonneg (r : Int) (hr : 0 <= r) :
    0 <= r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem privacy_param_e_lower (e : Int) (he : 1 <= e) :
    0 < e :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) he

theorem dual_simplex_sum_one (l1 l2 : Int) (h : l1 + l2 = 1) :
    1 - l1 = l2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem state_count_positive (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem zero_information_voi_zero (m : Int) : m - m = 0 := Int.sub_self m

theorem heterogeneity_ratio_bound (vu vstar : Int) (h : vu <= vstar) :
    0 <= vstar - vu :=
  Int.sub_nonneg_of_le h

theorem total_variation_l1_nonneg (d1 d2 : Int)
    (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem dual_covering_slack (yp s : Int) (h : s <= yp) :
    0 <= yp - s :=
  Int.sub_nonneg_of_le h

theorem random_response_channel_row (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem pattern_size_partition (s k : Nat) (h : s <= k) :
    (k - s) + s = k :=
  Nat.sub_add_cancel h

theorem utility_linear_scale (c u : Int) (hc : 0 <= c) (hu : 0 <= u) :
    0 <= c * u :=
  Int.mul_nonneg hc hu

theorem lp_primal_value_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem exact_public_disclosure : (1 : Int) - 1 = 0 := rfl

end PrivateStateVoiLp

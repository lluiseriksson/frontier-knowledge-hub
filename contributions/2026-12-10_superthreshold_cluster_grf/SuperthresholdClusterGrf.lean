namespace SuperthresholdClusterGrf

theorem mills_ratio_lower_gap (u2 : Int) :
    (u2 + 2) * (u2 + 1) - u2 * (u2 + 3) = 2 := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_one, Int.sub_eq_add_neg]
  rw [show (3 : Int) = 1 + 2 by rfl, Int.mul_add, Int.mul_one, Int.neg_add, Int.neg_add, Int.mul_comm u2 2]
  have e : u2 * u2 + 2 * u2 + (u2 + 2) + (-(u2 * u2) + (-u2 + -(2 * u2))) =
      2 + (u2 * u2 + -(u2 * u2)) + (2 * u2 + -(2 * u2)) + (u2 + -u2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem mills_ratio_upper_gap (u2 : Int) :
    (u2 + 3) - (u2 + 2) = 1 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : u2 + 3 + (-u2 + -2) = (3 + -2) + (u2 + -u2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]
  rfl

theorem hw_complement_sum (pa pac : Int) (h : pa + pac = 1) :
    1 - pa = pac := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem hw_inclusion_monotone (pa pb : Int) (h : pa <= pb) :
    0 <= pb - pa :=
  Int.sub_nonneg_of_le h

theorem hw_inclusion_exclusion (pa pc pai : Int) (hi : 0 <= pai) :
    pa + pc - pai <= pa + pc := by
  rw [Int.sub_eq_add_neg]
  have ht := Int.add_le_add_left hi (-pai)
  rw [Int.add_zero, Int.add_left_neg] at ht
  have ht2 := Int.add_le_add_left ht (pa + pc)
  rw [Int.add_zero] at ht2
  exact ht2

theorem local_max_hessian_drop (h1 h2 x1 x2 : Int)
    (hh1 : 0 <= h1) (hh2 : 0 <= h2) (hx1 : 0 <= x1) (hx2 : 0 <= x2) :
    0 <= h1 * x1 + h2 * x2 :=
  Int.add_nonneg (Int.mul_nonneg hh1 hx1) (Int.mul_nonneg hh2 hx2)

theorem exponential_exceedance_scale (u e : Int) (hu : 0 <= u) (he : 0 <= e) :
    0 <= u * u + e :=
  Int.add_nonneg (Int.mul_nonneg hu hu) he

theorem ellipsoid_semi_axis_prod (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 * r2 :=
  Int.mul_nonneg h1 h2

theorem cluster_radius_monotone (e1 e2 : Int) (h : e1 <= e2) :
    2 * e1 <= 2 * e2 :=
  Int.mul_le_mul_of_nonneg_left h (Int.le.intro 2 rfl)

theorem det_two_by_two_psd (l1 l2 : Int) (h1 : 0 < l1) (h2 : 0 < l2) :
    0 < l1 * l2 :=
  Int.mul_pos h1 h2

theorem exceedance_threshold_pos (u : Int) (hu : 1 <= u) :
    0 < u :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hu

theorem covariance_symmetry_eq (c12 c21 : Int) (h : c12 = c21) :
    c12 - c21 = 0 := by
  rw [h, Int.sub_self]

theorem normalized_variance_unit : (1 : Int) * 1 = 1 := rfl

theorem tail_shift_monotone (u x : Int) (hx : 0 <= x) :
    u <= u + x := by
  have ht := Int.add_le_add_left hx u
  rw [Int.add_zero] at ht
  exact ht

theorem gradient_critical_zero (g : Int) (h : g = 0) :
    g * g = 0 := by
  rw [h, Int.mul_zero]

theorem excursion_volume_dim_pos (d : Nat) (hd : 1 <= d) :
    0 < d :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hd

theorem sde_variance_nonneg (v : Int) :
    0 <= v * v := by
  match Int.le_total 0 v with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -v := by
      have ht := Int.add_le_add_right h (-v)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-v) * (-v) = v * v := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem cheng_schwartz_scale : (2 : Int) * 5 = 10 := rfl

theorem additive_field_mean_zero (m : Int) (h : m = 0) :
    m + 0 = 0 := by
  rw [h]
  rfl

theorem trivial_zero_cluster : (0 : Int) + 0 = 0 := rfl

end SuperthresholdClusterGrf

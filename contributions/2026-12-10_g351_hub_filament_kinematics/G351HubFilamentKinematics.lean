namespace G351HubFilamentKinematics

theorem scousepy_kin_excess_nonneg (w d2 s2 : Int) (hw : 0 <= w) (hd : 0 <= d2) :
    w * s2 <= w * (d2 + s2) := by
  rw [Int.mul_add]
  exact Int.le_add_of_nonneg_left (Int.mul_nonneg hw hd)

theorem scousepy_intercomponent_sq_nonneg (v vbar : Int) :
    0 <= (v - vbar) * (v - vbar) :=
  match Int.le_total 0 (v - vbar) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (v - vbar) (v - vbar)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem cauchy_schwarz_two_comp_weights (w1 w2 s1 s2 : Int) (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) <= (w1 + w2) * (w1 * (s1 * s1) + w2 * (s2 * s2)) := by
  have hid : (w1 + w2) * (w1 * (s1 * s1) + w2 * (s2 * s2)) =
      (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) + w1 * w2 * ((s1 - s2) * (s1 - s2)) := by
    have hl : (w1 + w2) * (w1 * (s1 * s1) + w2 * (s2 * s2)) =
        (w1 * w1) * (s1 * s1) + w1 * w2 * (s1 * s1 + s2 * s2) + (w2 * w2) * (s2 * s2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
      ac_rfl
    have hr : (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) =
        (w1 * w1) * (s1 * s1) + w1 * w2 * (2 * (s1 * s2)) + (w2 * w2) * (s2 * s2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.two_mul (s1 * s2), Int.mul_add]
      ac_rfl
    have hsq : w1 * w2 * ((s1 - s2) * (s1 - s2)) + w1 * w2 * (2 * (s1 * s2)) =
        w1 * w2 * (s1 * s1 + s2 * s2) := by
      rw [← Int.mul_add]
      have hs : (s1 - s2) * (s1 - s2) + 2 * (s1 * s2) = s1 * s1 + s2 * s2 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm s2 s1]
        rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
        rw [Int.two_mul (s1 * s2)]
        have z1 : s1 * s2 + -(s1 * s2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
        have har : (s1 * s1 + -(s1 * s2) + (-(s1 * s2) + s2 * s2)) + (s1 * s2 + s1 * s2) =
            (s1 * s2 + -(s1 * s2)) + (s1 * s2 + -(s1 * s2)) + (s1 * s1 + s2 * s2) := by ac_rfl
        rw [har, z1, Int.zero_add, Int.zero_add]
      rw [hs]
    rw [hl, hr, ← hsq]
    ac_rfl
  have hsq_nn : 0 <= (s1 - s2) * (s1 - s2) := scousepy_intercomponent_sq_nonneg s1 s2
  have hrhs : 0 <= w1 * w2 * ((s1 - s2) * (s1 - s2)) :=
    Int.mul_nonneg (Int.mul_nonneg hw1 hw2) hsq_nn
  rw [hid]
  exact Int.le_add_of_nonneg_right hrhs

theorem weighted_mean_center_zero (w1 w2 v1 v2 : Int) :
    w1 * ((w1 + w2) * v1 - (w1 * v1 + w2 * v2)) +
    w2 * ((w1 + w2) * v2 - (w1 * v1 + w2 * v2)) = 0 := by
  have h1 : (w1 + w2) * v1 - (w1 * v1 + w2 * v2) = w2 * (v1 - v2) := by
    rw [Int.add_mul, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    have z : w1 * v1 + -(w1 * v1) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (w1 * v1 + w2 * v1) + (-(w1 * v1) + -(w2 * v2)) =
        (w1 * v1 + -(w1 * v1)) + (w2 * v1 + -(w2 * v2)) := by ac_rfl
    rw [har, z, Int.zero_add, ← Int.sub_eq_add_neg]
  have h2 : (w1 + w2) * v2 - (w1 * v1 + w2 * v2) = w1 * (v2 - v1) := by
    rw [Int.add_mul, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    have z : w2 * v2 + -(w2 * v2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (w1 * v2 + w2 * v2) + (-(w1 * v1) + -(w2 * v2)) =
        (w2 * v2 + -(w2 * v2)) + (w1 * v2 + -(w1 * v1)) := by ac_rfl
    rw [har, z, Int.zero_add, ← Int.sub_eq_add_neg]
  rw [h1, h2]
  have heq : w1 * (w2 * (v1 - v2)) + w2 * (w1 * (v2 - v1)) =
      w1 * w2 * ((v1 - v2) + (v2 - v1)) := by
    rw [Int.mul_add]
    ac_rfl
  rw [heq]
  have hzc : (v1 - v2) + (v2 - v1) = 0 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have z1 : v1 + -v1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have z2 : v2 + -v2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (v1 + -v2) + (v2 + -v1) = (v1 + -v1) + (v2 + -v2) := by ac_rfl
    rw [har, z1, z2, Int.add_zero]
  rw [hzc, Int.mul_zero]

theorem kp_threshold_1pc : (870 : Nat) < 1000 := Nat.le_add_right 871 129

theorem kp_exponent_numerator : (133 : Nat) > 100 := Nat.le_add_right 101 32

theorem yso_surface_density_positive (n : Nat) (h : 1 < n) : 0 < n - 1 :=
  Nat.sub_pos_of_lt h

theorem surface_density_quarter_radius_ratio : (4 : Nat) * 4 = 16 := rfl

theorem hub_velocity_dispersion_gt_outer (so sh : Int) (h : so < sh) : 0 < sh - so :=
  Int.sub_pos.mpr h

theorem clump_mass_above_threshold (m m_kp : Int) (h : m_kp < m) : m_kp + 1 <= m := h

theorem weight_sum_pos (w1 w2 : Int) (h1 : 0 < w1) (h2 : 0 <= w2) : 0 < w1 + w2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem dust_mass_flux_monotone (f1 f2 c : Int) (hf : f1 <= f2) (hc : 0 <= c) :
    f1 * c <= f2 * c :=
  Int.mul_le_mul_of_nonneg_right hf hc

theorem critical_line_mass_ratio (m_line m_crit : Int) (hc : 0 < m_crit) (h : m_crit <= m_line) :
    0 < m_line :=
  Int.lt_of_lt_of_le hc h

theorem alma_velocity_components_inc (n1 n2 : Nat) (h : n1 <= n2) : n1 + 1 <= n2 + 1 :=
  Nat.add_le_add_right h 1

theorem hub_filament_intersections_nonneg (k : Nat) : 0 <= k := Nat.zero_le k

theorem massive_clump_star_efficiency_gap (e1 e2 : Nat) (h : e1 < e2) : e1 + 1 <= e2 := h

theorem radius_inversion_monotone (r1 r2 : Int) (hr1 : 0 < r1) (hle : r1 <= r2) :
    r1 * r1 <= r2 * r2 := by
  have hr2 : 0 <= r2 := Int.le_of_lt (Int.lt_of_lt_of_le hr1 hle)
  exact Int.mul_le_mul hle hle (Int.le_of_lt hr1) hr2

theorem gas_flow_scale_one_pc : (1 : Nat) * 1 = 1 := rfl

theorem sample_kp_8pc_bound : (870 : Nat) * 16 < 15000 := Nat.le_add_right 13921 1079

theorem yso_sample_count_eleven : (11 : Nat) - 1 = 10 := rfl

end G351HubFilamentKinematics

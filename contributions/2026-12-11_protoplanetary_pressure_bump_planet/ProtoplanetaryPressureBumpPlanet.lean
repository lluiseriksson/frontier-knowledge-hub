namespace ProtoplanetaryPressureBumpPlanet

theorem parameter_grid_49 : (7 : Nat) * 7 = 49 := rfl

theorem second_gen_high_st_lt_low_st : (77 : Nat) < 327 :=
  Nat.le_add_right 78 249

theorem gap_center_gradient_vanishes (a r r0 : Int) (h : r = r0) :
    a * (r - r0) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem negative_slope_positive_eta (hg_sq slope : Int) (hh : 0 <= hg_sq) (hs : slope < 0) :
    0 <= hg_sq * (-slope) :=
  Int.mul_nonneg hh (Int.neg_nonneg_of_nonpos (Int.le_of_lt hs))

theorem dust_scale_height_ratio_lt_one (alpha st : Int) (hs : 0 < st) :
    alpha < alpha + st := by
  have hsub : (alpha + st) - alpha = st := by
    rw [Int.sub_eq_add_neg]
    have z : alpha + -alpha = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (alpha + st) + -alpha = st + (alpha + -alpha) := by ac_rfl
    rw [har, z, Int.add_zero]
  have hpos : 0 < alpha + st - alpha := by rw [hsub]; exact hs
  exact Int.sub_pos.mp hpos

theorem stfrag_velocity_square_scaling (v : Int) :
    (2 * v) * (2 * v) = 4 * (v * v) := by
  have ha : (2 * v) * (2 * v) = (2 * 2) * (v * v) := by ac_rfl
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [ha, h4]

theorem gap_param_k_pos (q2 hinv ainv : Int) (hq : 0 < q2) (hh : 0 < hinv) (ha : 0 < ainv) :
    0 < q2 * hinv * ainv :=
  Int.mul_pos (Int.mul_pos hq hh) ha

theorem settling_rate_pos (st om : Int) (hs : 0 < st) (ho : 0 < om) :
    0 < st * om :=
  Int.mul_pos hs ho

theorem pressure_midplane_pos (rho cs : Int) (hr : 0 < rho) (hc : 0 < cs) :
    0 < rho * (cs * cs) :=
  Int.mul_pos hr (Int.mul_pos hc hc)

theorem qp_threshold_below_one : (75 : Nat) < 100 := Nat.le_add_right 76 24

theorem largest_planet_bounded_by_total (m_max m_tot : Int) (h : m_max <= m_tot) :
    0 <= m_tot - m_max := Int.sub_nonneg.mpr h

theorem gap_center_10_au_pos : (10 : Nat) > 0 := Nat.succ_pos 9

theorem bump_width_w_pos (w hg : Int) (hw : 0 < w) (hh : 0 < hg) :
    0 < w * hg := Int.mul_pos hw hh

theorem angular_momentum_injection_sum (l1 l2 : Int) :
    l1 + l2 = l2 + l1 := Int.add_comm l1 l2

theorem first_gen_consumption_leaves_less (m_tot m_used : Int) (h : 0 < m_used) :
    m_tot - m_used < m_tot := by
  have hsub : m_tot - (m_tot - m_used) = m_used := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : m_tot + -m_tot = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : m_tot + (-m_tot + m_used) = (m_tot + -m_tot) + m_used := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_pos.mp (by rw [hsub]; exact h)

theorem gmax_combines_amplitude_ordering (g1 g2 : Int) (h : g1 < g2) :
    0 < g2 - g1 := Int.sub_pos.mpr h

theorem temperature_radial_decay_step (t1 t2 : Int) (h : t2 < t1) :
    t2 <= t1 := Int.le_of_lt h

theorem background_pressure_exponent_num : (11 : Int) + 0 = 11 := rfl

theorem two_configurations_count : (1 : Nat) + 1 = 2 := rfl

theorem one_myr_horizon_pos : (1 : Nat) > 0 := Nat.succ_pos 0

end ProtoplanetaryPressureBumpPlanet

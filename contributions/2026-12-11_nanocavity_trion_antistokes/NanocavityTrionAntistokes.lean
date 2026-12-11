namespace NanocavityTrionAntistokes

theorem antistokes_energy_deficit_identity (e_exc e_pump delta : Int)
    (h : e_exc = e_pump + delta) :
    e_exc - e_pump = delta := by
  rw [h]
  repeat rw [Int.sub_eq_add_neg]
  have z : e_pump + -e_pump = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (e_pump + delta) + -e_pump = (e_pump + -e_pump) + delta := by ac_rfl
  rw [har, z, Int.zero_add]

theorem resonance_within_max_detuning : (360 : Nat) < 400 :=
  Nat.le_add_right 361 39

theorem stokes_lt_pump_lt_antistokes (es ep ea : Int)
    (h1 : es < ep) (h2 : ep < ea) : es < ea :=
  Int.lt_trans h1 h2

theorem upconversion_gain_pos (e_pump e_emit : Int) (h : e_pump < e_emit) :
    0 < e_emit - e_pump :=
  Int.sub_pos.mpr h

theorem linear_power_scaling_additive (k p1 p2 : Int) :
    k * (p1 + p2) = k * p1 + k * p2 :=
  Int.mul_add k p1 p2

theorem linear_power_doubling (k p : Int) :
    k * (2 * p) = 2 * (k * p) := by
  have h1 : k * (2 * p) = (k * 2) * p := (Int.mul_assoc k 2 p).symm
  have h2 : k * 2 = 2 * k := Int.mul_comm k 2
  rw [h1, h2, Int.mul_assoc]

theorem quadratic_vs_linear_doubling_gap (p : Int) (hp : 0 < p) :
    2 * (p * p) < (2 * p) * (2 * p) := by
  have h4 : (2 * p) * (2 * p) = 4 * (p * p) := by
    have ha : (2 * p) * (2 * p) = (2 * 2) * (p * p) := by ac_rfl
    have h22 : (2 : Int) * 2 = 4 := rfl
    rw [ha, h22]
  have hsub : 4 * (p * p) - 2 * (p * p) = 2 * (p * p) := by
    rw [← Int.sub_mul]
    have h42 : (4 : Int) - 2 = 2 := rfl
    rw [h42]
  rw [h4]
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos (by decide) (Int.mul_pos hp hp))

theorem thermal_bridge_closes_detuning (ep dth eexc : Int)
    (h : ep + dth = eexc) : eexc - dth = ep := by
  rw [← h]
  rw [Int.sub_eq_add_neg]
  have z : dth + -dth = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.add_assoc, z, Int.add_zero]

theorem charge_primed_cycle_conserves_energy (epump d_inter eemit : Int)
    (hc : epump + d_inter = eemit) (hd : 0 < d_inter) :
    epump < eemit := by
  rw [← hc]
  have hsub : (epump + d_inter) - epump = d_inter := by
    rw [Int.sub_eq_add_neg]
    have z : epump + -epump = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (epump + d_inter) + -epump = (epump + -epump) + d_inter := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_pos.mp (by rw [hsub]; exact hd)

theorem shorter_decay_implies_faster_rate (t1 t2 : Nat)
    (ht1 : 0 < t1) (h : t1 < t2) : 0 < t2 - t1 ∧ 0 < t1 := by
  exact And.intro (Nat.sub_pos_of_lt h) ht1

theorem access_gating_intensity_gap (p_dim p_bright i0 : Int)
    (hp : p_dim < p_bright) (hi : 0 < i0) :
    p_dim * i0 < p_bright * i0 := by
  have hsub : p_bright * i0 - p_dim * i0 = (p_bright - p_dim) * i0 :=
    (Int.sub_mul p_bright p_dim i0).symm
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos (Int.sub_pos.mpr hp) hi)

theorem bright_dim_probability_complement (p_b : Int) :
    p_b + (1 - p_b) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : p_b + -p_b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : p_b + (1 + -p_b) = 1 + (p_b + -p_b) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem raman_antistokes_correlation_nonneg (g_as g_ram : Int)
    (h1 : 0 <= g_as) (h2 : 0 <= g_ram) : 0 <= g_as * g_ram :=
  Int.mul_nonneg h1 h2

theorem defect_state_gap_below_exciton (d_surf d_max : Int)
    (h : d_surf <= d_max) (hmax : d_max < 1000) : d_surf < 1000 :=
  Int.lt_of_le_of_lt h hmax

theorem repeated_cycle_count_additive (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 := Nat.add_comm n1 n2

theorem trion_net_charge_minus_one : (1 : Int) - 2 = -1 := rfl

theorem nanocavity_purcell_factor_boosts_rate (fp g0 : Int)
    (hf : 1 <= fp) (hg : 0 < g0) : g0 <= fp * g0 := by
  have hsub : fp * g0 - g0 = (fp - 1) * g0 := by
    have h1 : g0 = 1 * g0 := (Int.one_mul g0).symm
    have hs : fp * g0 - 1 * g0 = (fp - 1) * g0 := (Int.sub_mul fp 1 g0).symm
    rw [← h1] at hs
    exact hs
  exact Int.sub_nonneg.mp (by rw [hsub]; exact Int.mul_nonneg (Int.sub_nonneg.mpr hf) (Int.le_of_lt hg))

theorem two_photon_requires_strict_superlinear (p : Int) (hp : 1 < p) :
    p < p * p := by
  have hsub : p * p - p = (p - 1) * p := by
    have h1 : p = 1 * p := (Int.one_mul p).symm
    have hs : p * p - 1 * p = (p - 1) * p := (Int.sub_mul p 1 p).symm
    rw [← h1] at hs
    exact hs
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos (Int.sub_pos.mpr hp) (Int.lt_trans (by decide) hp))

theorem exciton_polariton_rabi_split_pos (om_upper om_lower : Int)
    (h : om_lower < om_upper) : 0 < om_upper - om_lower :=
  Int.sub_pos.mpr h

theorem mean_delay_symmetry (m1 m2 : Int) : m1 - m2 = -(m2 - m1) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

end NanocavityTrionAntistokes

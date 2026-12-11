namespace PseudostreamerSolarWindDynamics

theorem propagating_disturbance_range (v : Nat) (h1 : 27 <= v) (h2 : v <= 250) :
    0 < v ∧ v <= 250 :=
  ⟨Nat.lt_of_lt_of_le (by decide) h1, h2⟩

theorem average_period_bracket (p : Nat) (_h1 : 92 <= p) (h2 : p <= 140) :
    p <= 140 :=
  h2

theorem cusp_downflow_interval_disjoint (u v : Nat)
    (hu : 66 <= u ∧ u <= 88) (hv : 140 <= v ∧ v <= 240) :
    u < v :=
  Nat.lt_of_le_of_lt hu.2 (Nat.lt_of_lt_of_le (by decide) hv.1)

theorem fip_ratio_cleared_exact (i_lf i_hf a_lf a_hf c_lf c_hf f_lf f_hf : Nat)
    (h : f_lf * i_hf * a_lf * c_lf = f_hf * i_lf * a_hf * c_hf) :
    f_lf * (i_hf * a_lf * c_lf) = f_hf * (i_lf * a_hf * c_hf) := by
  simpa [Nat.mul_assoc] using h

theorem fip_enhancement_strict {f_lf f_hf : Nat} (h : f_hf < f_lf) :
    f_hf + 1 <= f_lf :=
  h

theorem inclination_corrected_downflow (v_los v_true : Nat) (h : v_los <= v_true) :
    v_los <= v_true :=
  h

theorem los_emission_integral_nonneg (a_z dem_sum : Nat) :
    0 <= a_z * dem_sum :=
  Nat.zero_le _

theorem spice_doppler_shift_sign (v_obs v_ref : Nat) (h : v_obs < v_ref) :
    0 < v_ref - v_obs :=
  Nat.sub_pos_of_lt h

theorem reconnection_energy_release (e_init e_final q_rel : Nat)
    (h : e_init = e_final + q_rel) :
    q_rel <= e_init := by
  subst h; exact Nat.le_add_left q_rel e_final

theorem base_and_cusp_source_sum (f_base f_cusp f_tot : Nat)
    (h : f_tot = f_base + f_cusp) :
    f_base <= f_tot ∧ f_cusp <= f_tot :=
  ⟨by subst h; exact Nat.le_add_right f_base f_cusp,
   by subst h; exact Nat.le_add_left f_cusp f_base⟩

theorem velocity_upper_tier (v1 v2 : Nat) (h1 : v1 = 88) (h2 : v2 = 140) :
    v1 < v2 := by
  subst h1; subst h2; decide

theorem period_error_symmetry :
    116 - 24 = 92 ∧ 116 + 24 = 140 := by
  constructor <;> decide

theorem cusp_downflow_means :
    (66 + 88) / 2 = 77 ∧ (140 + 240) / 2 = 190 := by
  constructor <;> decide

theorem solar_orbiter_co_obs_three (fsi hri spice : Nat)
    (h1 : fsi = 1) (h2 : hri = 1) (h3 : spice = 1) :
    fsi + hri + spice = 3 := by
  subst h1; subst h2; subst h3; decide

theorem open_closed_flux_partition (phi_c phi_o phi_tot : Nat) (h : phi_tot = phi_c + phi_o) :
    phi_o <= phi_tot := by
  subst h; exact Nat.le_add_left phi_o phi_c

theorem abundance_monotonicity {a1 a2 dem : Nat} (h : a1 <= a2) :
    a1 * dem <= a2 * dem :=
  Nat.mul_le_mul_right dem h

theorem corona_layer_coupling_depth (d_in d_mid : Nat) (h : 0 < d_in) :
    0 < d_in + d_mid :=
  Nat.lt_of_lt_of_le h (Nat.le_add_right d_in d_mid)

theorem wave_period_cadence_ratio (p dt k : Nat) (h : k * dt <= p) :
    k * dt <= p :=
  h

theorem density_dem_positivity {n_e dem : Nat} (hn : 0 < n_e) (hd : 0 < dem) :
    0 < n_e * dem :=
  Nat.mul_pos hn hd

theorem slow_solar_wind_flux_positivity {f_base f_cusp : Nat} (hb : 0 < f_base) :
    0 < f_base + f_cusp :=
  Nat.lt_of_lt_of_le hb (Nat.le_add_right f_base f_cusp)

end PseudostreamerSolarWindDynamics

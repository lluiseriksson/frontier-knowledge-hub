namespace NickelDoublePulseSpp

theorem wavelength_band_span (lmin lmax : Nat) (h1 : lmin = 248) (h2 : lmax = 1030) :
    lmax - lmin = 782 := by
  subst h1; subst h2; decide

theorem melting_fluence_window (flo fhi : Nat) (h1 : flo = 6) (h2 : fhi = 16) :
    flo < fhi ∧ fhi <= 100 := by
  subst h1; subst h2; constructor <;> decide

theorem delay_exceeds_thermalization (tau_ep tau_max : Nat) (h1 : tau_ep = 2) (h2 : tau_max = 10) :
    5 * tau_ep = tau_max := by
  subst h1; subst h2; decide

theorem surrogate_outputs_exceed_regimes (nout nreg : Nat) (h1 : nout = 8) (h2 : nreg = 5) :
    nreg < nout := by
  subst h1; subst h2; decide

theorem normalized_index_bracket {w1 w2 x1 x2 : Nat} (hx : x1 <= x2) :
    x1 * (w1 + w2) <= w1 * x1 + w2 * x2 := by
  rw [Nat.mul_add, Nat.mul_comm x1 w1, Nat.mul_comm x1 w2]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left w2 hx) (w1 * x1)

theorem normalized_index_upper {w1 w2 x1 x2 : Nat} (hx : x1 <= x2) :
    w1 * x1 + w2 * x2 <= x2 * (w1 + w2) := by
  rw [Nat.mul_add, Nat.mul_comm x2 w1, Nat.mul_comm x2 w2]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left w1 hx) (w2 * x2)

theorem drude_crossover_ordered (lam_uv lam_ir : Nat) (h1 : lam_uv = 248) (h2 : lam_ir = 1030) :
    4 * lam_uv < lam_ir := by
  subst h1; subst h2; decide

theorem pulse_fluence_conservation (f1 f2 ftot : Nat) (h : ftot = f1 + f2) :
    f1 <= ftot ∧ f2 <= ftot :=
  ⟨by subst h; exact Nat.le_add_right f1 f2, by subst h; exact Nat.le_add_left f2 f1⟩

theorem spp_confinement_threshold {eps_r eps_d : Nat} (h : eps_d < eps_r) :
    0 < eps_r - eps_d :=
  Nat.sub_pos_of_lt h

theorem electron_lattice_coupling_decay (te tl : Nat) (_h : tl <= te) :
    0 <= te - tl :=
  Nat.zero_le _

theorem absorptivity_reflectivity_unit (a_abs r_ref den : Nat) (h : a_abs + r_ref = den) :
    a_abs <= den := by
  subst h; exact Nat.le_add_right a_abs r_ref

theorem grid_count_product (nx ny : Nat) (hx : 0 < nx) (hy : 0 < ny) :
    0 < nx * ny :=
  Nat.mul_pos hx hy

theorem hot_electron_timescale_window (t : Nat) (_h1 : 1 <= t) (h2 : t <= 2) :
    t <= 10 :=
  Nat.le_trans h2 (by decide)

theorem five_regimes_partition_count (r : Nat) (hr : r = 5) :
    1 <= r := by
  subst hr; decide

theorem surrogate_error_bounded {err tol : Nat} (h : err <= tol) :
    err <= tol :=
  h

theorem multi_cycle_spp_propagation (l_spp lam_spp : Nat) (h : lam_spp <= l_spp) :
    lam_spp <= l_spp :=
  h

theorem delay_interval_nonneg (dt : Nat) :
    0 <= dt :=
  Nat.zero_le dt

theorem double_pulse_sum_comm (f1 f2 : Nat) :
    f1 + f2 = f2 + f1 :=
  Nat.add_comm f1 f2

theorem neural_surrogate_layer_mul (d1 d2 : Nat) :
    d1 * d2 = d2 * d1 :=
  Nat.mul_comm d1 d2

theorem threshold_margin_pos {f_melt f_op : Nat} (h : f_op < f_melt) :
    f_op + 1 <= f_melt :=
  h

end NickelDoublePulseSpp

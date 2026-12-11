namespace AuSi775RefacetingPlasmons

theorem facet_775_squared_norm :
    7 * 7 + 7 * 7 + 5 * 5 = 123 := by
  decide

theorem facet_332_squared_norm :
    3 * 3 + 3 * 3 + 2 * 2 = 22 := by
  decide

theorem facet_553_squared_norm :
    5 * 5 + 5 * 5 + 3 * 3 = 59 := by
  decide

theorem facet_331_squared_norm :
    3 * 3 + 3 * 3 + 1 * 1 = 19 := by
  decide

theorem miscut_chain_775_gt_332 :
    64 * 369 < 361 * 66 := by
  decide

theorem miscut_chain_332_gt_553 :
    169 * 66 < 64 * 177 := by
  decide

theorem miscut_chain_553_gt_331 :
    49 * 177 < 169 * 57 := by
  decide

theorem miscut_111_exceeds_775 :
    361 < 369 := by
  decide

theorem facet_111_dot_square :
    (1 + 1 + 1) * (1 + 1 + 1) = 3 * (1 * 1 + 1 * 1 + 1 * 1) := by
  decide

theorem coexistence_threshold_below_one_ml (tc tn : Nat) (h1 : tc = 40) (h2 : tn = 100) :
    5 * tc = 2 * tn ∧ tc < tn := by
  subst h1; subst h2; constructor <;> decide

theorem fano_denominator_positive (x_sq : Nat) :
    0 < x_sq + 1 :=
  Nat.succ_pos x_sq

theorem plasmon_peak_positivity {i0 imax : Nat} (h : 0 < imax) :
    0 < i0 + imax :=
  Nat.lt_of_lt_of_le h (Nat.le_add_left imax i0)

theorem fano_profile_cleared (i_out i0 imax num den : Nat)
    (h : i_out * den = i0 * den + imax * num) :
    i_out * den = (i0 * den + imax * num) :=
  h

theorem facet_orientation_conservation (f_1 f_2 f_tot : Nat) (h : f_tot = f_1 + f_2) :
    f_1 <= f_tot ∧ f_2 <= f_tot :=
  ⟨by subst h; exact Nat.le_add_right f_1 f_2, by subst h; exact Nat.le_add_left f_2 f_1⟩

theorem terrace_step_density_monotone {n1 n2 len : Nat} (h : n1 <= n2) :
    n1 * len <= n2 * len :=
  Nat.mul_le_mul_right len h

theorem sqrt3_superstructure_cell_area :
    3 = 1 * 3 := by
  decide

theorem insulating_111_zero_plasmon (w_111 p_111 : Nat) (hp : p_111 = 0) :
    w_111 * p_111 = 0 := by
  subst hp; exact Nat.mul_zero w_111

theorem plasmon_decay_rate_sum (g_eh g_dis g_tot : Nat) (h : g_tot = g_eh + g_dis) :
    g_eh <= g_tot := by
  subst h; exact Nat.le_add_right g_eh g_dis

theorem dispersion_anisotropy_gap {w_para w_perp : Nat} (h : w_perp < w_para) :
    0 < w_para - w_perp :=
  Nat.sub_pos_of_lt h

theorem wire_chain_symmetry (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

end AuSi775RefacetingPlasmons

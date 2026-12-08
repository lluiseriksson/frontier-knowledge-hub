namespace CommonShockMultivariateHawkes

def leontiefDet2 (k11 k22 k12 k21 : Int) : Int :=
  (1 - k11) * (1 - k22) - k12 * k21

def eppsNumSmall (delta _b : Int) : Int := delta

def eppsDenSmall (b : Int) : Int := 2 * b

def eppsGapLarge (delta b : Int) : Int := 2 * delta - b

theorem leontief_diag_self_det : leontiefDet2 0 0 0 0 = 1 := by rfl

theorem leontief_diag_product (a b : Int) :
    leontiefDet2 a b 0 0 = (1 - a) * (1 - b) := by
  unfold leontiefDet2
  rw [Int.mul_zero, Int.sub_zero]

theorem leontief_diag_positive (a b : Int) (ha : a < 1) (hb : b < 1) :
    0 < leontiefDet2 a b 0 0 := by
  rw [leontief_diag_product]
  exact Int.mul_pos (Int.sub_pos.mpr ha) (Int.sub_pos.mpr hb)

theorem leontief_symm_off_diag (k11 k22 a b : Int) :
    leontiefDet2 k11 k22 a b = leontiefDet2 k11 k22 b a := by
  unfold leontiefDet2
  rw [Int.mul_comm a b]

theorem epps_small_nonneg (delta b : Int) (hd : 0 ≤ delta) :
    0 ≤ eppsNumSmall delta b := by
  exact hd

theorem epps_small_le_one (delta b : Int) (hd : delta ≤ b) (hb : 0 ≤ b) :
    delta ≤ eppsDenSmall b := by
  unfold eppsDenSmall
  rw [Int.two_mul b]
  exact Int.le_trans hd (Int.le_add_of_nonneg_right hb)

theorem epps_large_gap_pos (delta b : Int) (h : b < delta) (hb : 0 ≤ b) :
    0 < eppsGapLarge delta b := by
  unfold eppsGapLarge
  have h2 : b < 2 * delta := by
    rw [Int.two_mul delta]
    have hd0 : 0 ≤ delta := Int.le_trans hb (Int.le_of_lt h)
    exact Int.lt_of_lt_of_le h (Int.le_add_of_nonneg_right hd0)
  exact Int.sub_pos.mpr h2

theorem epps_boundary_match (b : Int) :
    eppsGapLarge b b = eppsNumSmall b b := by
  unfold eppsGapLarge eppsNumSmall
  rw [Int.two_mul b, Int.add_sub_cancel]

theorem epps_curve_monotone_small (d1 d2 : Int) (h : d1 ≤ d2) :
    eppsNumSmall d1 2 ≤ eppsNumSmall d2 2 := by
  exact h

theorem epps_curve_monotone_large (d1 d2 b : Int) (h : d1 ≤ d2) :
    eppsGapLarge d1 b ≤ eppsGapLarge d2 b := by
  unfold eppsGapLarge
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 2)) b

theorem epps_at_zero_vanishes : eppsNumSmall 0 2 = 0 := by rfl

theorem common_shock_loading_binary (q1 q2 : Nat) (h1 : q1 ≤ 1) (h2 : q2 ≤ 1) :
    q1 * q2 ≤ 1 := by
  have := Nat.mul_le_mul h1 h2
  exact this

theorem marginal_hawkes_offdiag_zero : (0 : Int) * 1 = 0 := by rfl

theorem sample_scale_ratio_small (delta t : Nat) (h : delta < t) : 0 < t - delta := by
  exact Nat.sub_pos_of_lt h

theorem lag_ratio_small (tau t : Nat) (h : tau < t) : 0 < t - tau := by
  exact Nat.sub_pos_of_lt h

theorem variance_split_add_nonneg (vh vcs : Int) (h1 : 0 ≤ vh) (h2 : 0 ≤ vcs) :
    0 ≤ vh + vcs := by
  exact Int.add_nonneg h1 h2

theorem linear_kernel_matrix_entry_nonneg (phi y2 : Int) (hp : 0 ≤ phi) (hy : 0 ≤ y2) :
    0 ≤ phi * y2 := by
  exact Int.mul_nonneg hp hy

theorem branching_self_excite_scale_3_2 : 3 - 1 = (2 : Int) := by rfl

theorem branching_self_excite_scale_4_3 : 4 - 1 = (3 : Int) := by rfl

theorem common_shock_total_variance_dom (vh vcs : Int) (h : 0 ≤ vcs) :
    vh ≤ vh + vcs := by
  exact Int.le_add_of_nonneg_right h

end CommonShockMultivariateHawkes

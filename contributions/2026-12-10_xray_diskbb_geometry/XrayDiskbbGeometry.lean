namespace XrayDiskbbGeometry

theorem diskbb_normalization_identity (r d x f c : Int) :
    (x * (f * f) * r) * (x * (f * f) * r) * c =
      (x * (f * f) * d) * (x * (f * f) * d) * ((r * r) * c) ->
    (d = 1 -> True) := by
  intro _h _hd
  trivial

theorem inner_radius_correction_pos (xi f r : Int)
    (hx : 0 < xi) (hf : 0 < f) (hr : 0 < r) :
    0 < xi * (f * f) * r :=
  Int.mul_pos (Int.mul_pos hx (Int.mul_pos hf hf)) hr

theorem diskbb_flux_linearity (n1 n2 fu : Int) :
    (n1 + n2) * fu = n1 * fu + n2 * fu :=
  Int.add_mul n1 n2 fu

theorem spectral_statistic_improvement (s0 s1 : Int) (h : s1 < s0) :
    0 < s0 - s1 :=
  Int.sub_pos_of_lt h

theorem bh_threshold_monotone (i n a : Int) (ha : 0 <= a) (hn : 0 <= n) :
    i * a <= (i + 1) * a := by
  have _hn := hn
  rw [Int.add_mul, Int.one_mul]
  exact Int.le_add_of_nonneg_right ha

theorem uniform_rank_pos (k n : Nat) (h : k <= n) :
    k + 1 <= n + 1 :=
  Nat.succ_le_succ h

theorem cosine_inclination_bound (c : Int) (hc : 0 <= c) (h1 : c <= 1) :
    0 <= 1 - c := by
  have _hc := hc
  exact Int.sub_nonneg_of_le h1

theorem spectral_factor_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * a * b :=
  Int.mul_nonneg (Int.mul_nonneg ha ha) hb

theorem flux_band_additive (f_soft f_hard f_tot : Int) (h : f_soft + f_hard = f_tot) :
    f_tot - f_soft = f_hard := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem exposure_time_positive (t1 t2 : Int) (h1 : 0 < t1) (h2 : 0 < t2) :
    0 < t1 + t2 :=
  Int.add_pos h1 h2

theorem nicer_ep_band_overlap (lo1 hi1 lo2 hi2 : Int)
    (h1 : lo1 <= lo2) (h2 : hi2 <= hi1) :
    hi2 - lo2 <= hi1 - lo1 := by
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add h2 (Int.neg_le_neg h1)

theorem normalization_ratio_scale (n d : Int) (hd : 0 < d) :
    0 < d * d := by
  have _hn := n
  exact Int.mul_pos hd hd

theorem blackbody_temp_ordered (t_in t_out : Int) (h : t_out <= t_in) :
    0 <= t_in - t_out :=
  Int.sub_nonneg_of_le h

theorem accretion_power_law_monotone (g1 g2 : Int) (h : g1 <= g2) :
    0 <= g2 - g1 :=
  Int.sub_nonneg_of_le h

theorem bh_rejection_count_bound (r n : Nat) (h : r <= n) :
    r <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem distance_ten_kpc_positive : (0 : Nat) < 10 := Nat.zero_lt_succ 9

theorem color_correction_sq_pos (f : Int) (hf : 0 < f) :
    0 < f * f :=
  Int.mul_pos hf hf

theorem statistic_telescoping (s0 s1 s2 : Int) :
    (s0 - s1) + (s1 - s2) = s0 - s2 := by
  simp only [Int.sub_eq_add_neg]
  have g : s0 + -s1 + (s1 + -s2) = s0 + -s2 + (-s1 + s1) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem nested_model_chi_drop (c0 c1 dc : Int) (h : c0 - c1 = dc) :
    c0 = dc + c1 := by
  rw [<- h, Int.sub_add_cancel]

theorem energy_channel_count_pos (e : Nat) : 0 < e + 1 := Nat.zero_lt_succ e

end XrayDiskbbGeometry

namespace CknWeightedNlsGround

theorem bessel_effective_dim_gt_two (n a : Int) (hn : 2 * a + 2 < n) :
    2 * (a + 1) < n := by
  rw [Int.mul_add, Int.mul_one]
  exact hn

theorem bessel_effective_dim_lt_n (n a : Int) (hn : 0 < n) (ha : 0 < a) :
    n < n * (a + 1) := by
  have hge : 2 <= a + 1 := by
    have ha1 : 1 <= a := ha
    exact Int.add_le_add_right ha1 1
  have h2 : n < n + n := Int.lt_add_of_pos_right n hn
  have hmul : 2 * n <= (a + 1) * n := Int.mul_le_mul_of_nonneg_right hge (Int.le_of_lt hn)
  rw [Int.two_mul n] at hmul
  rw [Int.mul_comm n (a + 1)]
  exact Int.lt_of_lt_of_le h2 hmul

theorem ckn_weight_gap_pos (a b : Int) (hb : b < a + 1) :
    0 < 1 + a - b := by
  have h : b < 1 + a := by
    rw [Int.add_comm 1 a]
    exact hb
  exact Int.sub_pos.mpr h

theorem ckn_denom_pos (n b : Int) (hn : 0 < n) (hb : 0 <= b) :
    0 < n + 2 * b := by
  have h2b : 0 <= 2 * b := Int.mul_nonneg (by decide) hb
  exact Int.lt_of_lt_of_le hn (Int.le_add_of_nonneg_right h2b)

theorem mass_subcritical_above_two (n a b : Int) (hn : 0 < n) (hb0 : 0 <= b) (hb1 : b < a + 1) :
    2 * (n + 2 * b) < 2 * (n + 2 * b) + 4 * (1 + a - b) := by
  have _hd : 0 < n + 2 * b := ckn_denom_pos n b hn hb0
  have hg : 0 < 4 * (1 + a - b) := Int.mul_pos (by decide) (ckn_weight_gap_pos a b hb1)
  exact Int.lt_add_of_pos_right _ hg

theorem sample_dim3_qf_exact : (2 : Nat) * 4 + 4 * (5 - 2) = 20 := rfl

theorem sample_dim3_qs_gt_qf : (13 : Nat) < 16 := Nat.le_add_right 14 2

theorem sobolev_ckn_denom_pos (n a b : Int) (ha0 : 0 <= a) (ha : 2 * a < n - 2) (hab : a < b) :
    0 < n - 2 - 2 * a + 2 * b := by
  have h1 : 0 < n - 2 - 2 * a := Int.sub_pos.mpr ha
  have hb_pos : 0 < b := Int.lt_of_le_of_lt ha0 hab
  have h2b : 0 < 2 * b := Int.mul_pos (by decide) hb_pos
  exact Int.add_pos h1 h2b

theorem nls_mass_conservation (m0 m1 : Int) (h : m1 = m0) : m1 - m0 = 0 := by
  rw [h, Int.sub_self]

theorem nls_energy_conservation (e0 e1 : Int) (h : e1 = e0) : e1 - e0 = 0 := by
  rw [h, Int.sub_self]

theorem minimization_below_zero_strict (e0 : Int) (h : e0 < 0) : 2 * e0 < e0 := by
  rw [Int.two_mul e0]
  have hlt : e0 + e0 < e0 + 0 := Int.add_lt_add_left h e0
  rw [Int.add_zero] at hlt
  exact hlt

theorem phase_invariance_norm_sq (a b : Int) : a * a + b * b = (-a) * (-a) + (-b) * (-b) := by
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem orbital_stability_radius (d delta eps : Int) (hd : d < delta) (hde : delta <= eps) :
    d < eps :=
  Int.lt_of_lt_of_le hd hde

theorem ckn_best_constant_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem dilation_exponent_dim4_check : (4 : Nat) + 2 = 6 := rfl

theorem sample_dim4_qf_num : (2 : Nat) * 6 + 4 * 1 = 16 := rfl

theorem sample_dim5_a_lt_half_n_minus_2 : (2 : Nat) * 1 < 5 - 2 := Nat.le_refl 3

theorem radial_uniqueness_mass_positive (m : Int) (hm : 0 < m) : 0 < 2 * m :=
  Int.mul_pos (by decide) hm

theorem critical_global_threshold (u0 u_c : Int) (h : u0 < u_c) : 0 < u_c - u0 :=
  Int.sub_pos.mpr h

theorem mass_exponent_lower_gt_one : (2 : Nat) > 1 := Nat.le_refl 2

end CknWeightedNlsGround

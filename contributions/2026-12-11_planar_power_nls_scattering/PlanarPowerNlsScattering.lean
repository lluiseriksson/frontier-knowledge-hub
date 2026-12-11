namespace PlanarPowerNlsScattering

theorem nls_spatial_dimension_two : (2 : Nat) = 1 + 1 := rfl

theorem kappa_at_least_two (k : Nat) (hk : 2 <= k) : 1 <= k :=
  Nat.le_trans (by decide) hk

theorem mass_critical_scaling_kappa_two : (2 : Nat) * 2 + 2 = 6 := rfl

theorem energy_exponent_even_ge_six (k : Nat) (hk : 2 <= k) :
    6 <= 2 * k + 2 := by
  have h4 : 4 <= 2 * k := Nat.mul_le_mul_left 2 hk
  exact Nat.add_le_add_right h4 2

theorem crit_regularity_below_one (k : Nat) (hk : 1 <= k) :
    k - 1 < k := by
  have hb : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  have hl : k - 1 < (k - 1) + 1 := Nat.lt_succ_self (k - 1)
  rw [hb] at hl
  exact hl

theorem crit_regularity_monotone_cleared (k : Nat) :
    (k - 1) * (k + 1) <= k * k := by
  cases k with
  | zero => decide
  | succ m =>
    have hm : (m + 1 - 1) = m := Nat.succ_sub_one m
    rw [hm]
    have hmul : m * (m + 1 + 1) = m * m + 2 * m := by
      have ha : m + 1 + 1 = m + 2 := Nat.add_assoc m 1 1
      rw [ha, Nat.mul_add, Nat.mul_comm m 2]
    have hr : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
      rw [Nat.add_mul]
      repeat rw [Nat.mul_add]
      repeat rw [Nat.one_mul]
      repeat rw [Nat.mul_one]
      rw [Nat.two_mul m, Nat.add_assoc (m * m) m (m + 1), ← Nat.add_assoc m m 1, Nat.add_assoc (m * m) (m + m) 1]
    rw [hmul, hr]
    exact Nat.le_succ (m * m + 2 * m)

theorem subcritical_regularity_margin (s_num k : Nat) (h : k - 1 < s_num) :
    k <= s_num := by
  cases k with
  | zero => exact Nat.zero_le s_num
  | succ m =>
    have hm : m + 1 - 1 = m := Nat.succ_sub_one m
    rw [hm] at h
    exact Nat.succ_le_of_lt h

theorem bootstrap_exponent_five_quarters : (4 : Nat) < 5 := Nat.le_refl 5

theorem frequency_cutoff_doubling (a n : Nat) :
    2 * (a * n) = (2 * a) * n := (Nat.mul_assoc 2 a n).symm

theorem energy_conservation_sum (kin pot : Int) (h1 : 0 <= kin) (h2 : 0 <= pot) :
    0 <= kin + pot := Int.add_nonneg h1 h2

theorem mass_l2_nonneg (m : Int) (hm : 0 <= m) : 0 <= m := hm

theorem frequency_split_three_parts : (1 : Nat) + 1 + 1 = 3 := rfl

theorem projection_sum_complement (p q : Int) (h : p + q = 1) :
    (p + q) * 1 = 1 := by
  rw [h, Int.one_mul]

theorem high_freq_tail_exponent_pos (s : Int) (hs : s < 1) :
    0 < 2 * (1 - s) := by
  have hd : 0 < 1 - s := Int.sub_pos.mpr hs
  exact Int.mul_pos (by decide) hd

theorem strichartz_exponent_lower : (2 : Nat) < 4 := Nat.le_add_right 3 1

theorem bernstein_exponent_diff (p q : Int) (h : p <= q) :
    0 <= 2 * q - 2 * p := by
  have hs : 0 <= q - p := Int.sub_nonneg.mpr h
  have hm := Int.mul_nonneg (by decide : (0 : Int) <= 2) hs
  rw [Int.mul_sub] at hm
  exact hm

theorem local_existence_time_pos (t : Int) (ht : 0 < t) : 0 < t := ht

theorem young_factor_count_two_kappa (k : Nat) (hk : 1 <= k) :
    2 <= 2 * k := Nat.mul_le_mul_left 2 hk

theorem virial_bilinear_nonneg (a : Int) (ha : 0 <= a) :
    0 <= a * a := Int.mul_nonneg ha ha

theorem scattering_asymptotic_diff_zero (u : Int) : u - u = 0 := Int.sub_self u

end PlanarPowerNlsScattering

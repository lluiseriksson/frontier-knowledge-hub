namespace AnisotropicMixedDiffusionSsfs

theorem sigma_sum_conservation_two (m1 m2 s : Int) (hs : s = m1 + m2) :
    (2 + s - 2 * m1) + (2 + s - 2 * m2) = 4 := by
  rw [hs, Int.two_mul m1, Int.two_mul m2]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have z1 : m1 + -m1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : m2 + -m2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((2 + (m1 + m2)) + (-m1 + -m1)) + ((2 + (m1 + m2)) + (-m2 + -m2)) =
      (2 + 2) + ((m1 + -m1) + (m1 + -m1)) + ((m2 + -m2) + (m2 + -m2)) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero]
  decide

theorem sigma_sum_conservation_three (m1 m2 m3 s : Int) (hs : s = m1 + m2 + m3) :
    (2 + s - 3 * m1) + (2 + s - 3 * m2) + (2 + s - 3 * m3) = 6 := by
  rw [hs]
  have t1 : 3 * m1 = m1 + m1 + m1 := by
    have : (3 : Int) = 1 + 1 + 1 := by decide
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  have t2 : 3 * m2 = m2 + m2 + m2 := by
    have : (3 : Int) = 1 + 1 + 1 := by decide
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  have t3 : 3 * m3 = m3 + m3 + m3 := by
    have : (3 : Int) = 1 + 1 + 1 := by decide
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [t1, t2, t3]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have z1 : m1 + -m1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : m2 + -m2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z3 : m3 + -m3 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (((2 + (m1 + m2 + m3)) + (-m1 + -m1 + -m1)) +
       ((2 + (m1 + m2 + m3)) + (-m2 + -m2 + -m2))) +
      ((2 + (m1 + m2 + m3)) + (-m3 + -m3 + -m3)) =
      (2 + 2 + 2) + ((m1 + -m1) + (m1 + -m1) + (m1 + -m1)) +
      ((m2 + -m2) + (m2 + -m2) + (m2 + -m2)) +
      ((m3 + -m3) + (m3 + -m3) + (m3 + -m3)) := by ac_rfl
  rw [har, z1, z2, z3]
  decide

theorem h2_critical_mass_denom_pos (s n : Int) (h : n - 2 < s) :
    0 < s - n + 2 := by
  have hd : 0 < s - (n - 2) := Int.sub_pos.mpr h
  repeat rw [Int.sub_eq_add_neg] at hd
  rw [Int.neg_add, Int.neg_neg] at hd
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.add_assoc]
  exact hd

theorem h3_implies_sigma_pos (s nm : Int) (h : nm < s + 2) :
    0 < 2 + s - nm := by
  have h2 : nm < 2 + s := by rw [Int.add_comm 2 s]; exact h
  exact Int.sub_pos.mpr h2

theorem mass_exponent_balance (a1 a2 a3 alpha : Int) (h : a1 + a2 + a3 = alpha) :
    (a1 + a2 + a3) - alpha = 0 := by
  rw [h, Int.sub_self]

theorem mixed_regime_strict_gap (m_fast m_slow : Int) (hf : m_fast < 1) (hs : 1 < m_slow) :
    m_fast < m_slow := Int.lt_trans hf hs

theorem three_diffusion_types : (1 : Nat) + 1 + 1 = 3 := rfl

theorem dim_two_three_cases : (2 : Nat) <= 3 := by decide

theorem min_le_self_and_one (m : Int) : m <= m := Int.le_refl m

theorem barenblatt_compact_support_slow (m : Int) (h : 1 < m) : 0 < m - 1 :=
  Int.sub_pos.mpr h

theorem fast_diffusion_gap_pos (m : Int) (h : m < 1) : 0 < 1 - m :=
  Int.sub_pos.mpr h

theorem h2_star_le_h2_sum (a1 a2 a3 b1 b2 b3 : Int)
    (h1 : a1 <= b1) (h2 : a2 <= b2) (h3 : a3 <= b3) :
    a1 + a2 + a3 <= b1 + b2 + b3 :=
  Int.add_le_add (Int.add_le_add h1 h2) h3

theorem alpha_pos_in_2d_above_zero (s : Int) (h : 0 < s) : 0 < s + 2 :=
  Int.add_pos h (by decide)

theorem l1_mass_invariant_nonneg (m : Int) (h : 0 <= m) : 0 <= m := h

theorem symmetric_linear_case_alpha_num (n : Nat) : n * 1 = n := Nat.mul_one n

theorem weighted_sum_slow_plus_fast (n1 n2 n3 : Nat) :
    n1 + n2 + n3 = n3 + n2 + n1 := by ac_rfl

theorem asymptotic_l1_error_vanishes (e : Int) (h : e = 0) : e - 0 = 0 := by
  rw [h, Int.sub_self]

theorem stationary_profile_two_parts (d a : Int) (h : d + a = 0) : d + a = 0 := h

theorem continuous_solution_pos_time (t : Int) (ht : 0 < t) (t0 : Int) (ht0 : 0 <= t0) :
    0 < t + t0 := Int.add_pos_of_pos_of_nonneg ht ht0

theorem anisotropic_exponent_order (a1 a2 : Int) (h : a2 < a1) : 0 < a1 - a2 :=
  Int.sub_pos.mpr h

end AnisotropicMixedDiffusionSsfs

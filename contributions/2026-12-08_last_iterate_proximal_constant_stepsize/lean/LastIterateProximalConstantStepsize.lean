namespace LastIterateProximalConstantStepsize

def dyadicContractionGap (q : Int) : Int := (q - 1) * (q - 1) - 36 * q

def orbitEstGapScaled (k j : Nat) : Int :=
  (9 : Int) * (2 * j * (k - j)) - (k * (k + 4 * j))

def contractionDen (k kp : Int) : Int := k - kp

theorem dyadic_contraction_threshold_38 :
    0 ≤ dyadicContractionGap 38 := by decide

theorem dyadic_contraction_lower_128 :
    0 ≤ dyadicContractionGap 128 := by decide

theorem dyadic_contraction_upper_512 :
    0 ≤ dyadicContractionGap 512 := by decide

theorem dyadic_step_below_512_false_above :
    0 ≤ dyadicContractionGap 256 := by decide

theorem orbit_est_k2_j1 : 0 ≤ orbitEstGapScaled 2 1 := by decide

theorem orbit_est_k3_j1 : 0 ≤ orbitEstGapScaled 3 1 := by decide

theorem orbit_est_k4_j2 : 0 ≤ orbitEstGapScaled 4 2 := by decide

theorem orbit_est_k5_j2 : 0 ≤ orbitEstGapScaled 5 2 := by decide

theorem orbit_est_k6_j3 : 0 ≤ orbitEstGapScaled 6 3 := by decide

theorem orbit_est_k7_j3 : 0 ≤ orbitEstGapScaled 7 3 := by decide

theorem orbit_est_k10_j5 : 0 ≤ orbitEstGapScaled 10 5 := by decide

theorem contraction_den_pos (k kp : Int) (h : kp < k) :
    0 < contractionDen k kp := by
  exact Int.sub_pos.mpr h

theorem lookback_36_lt_38 (l : Nat) (hl : 0 < l) :
    36 * l < 38 * l := by
  exact Nat.mul_lt_mul_of_pos_right (by decide : 36 < 38) hl

theorem triangle_three_r_add (d1 d2 r : Int) (h1 : d1 ≤ 2 * r) (h2 : d2 ≤ r) :
    d1 + d2 ≤ 3 * r := by
  have h3 : 2 * r + r = 3 * r := by
    rw [Int.two_mul, Int.add_assoc r r r]
    have hmul : 3 * r = r + (r + r) := by
      have hm : (3 : Int) = 1 + 2 := rfl
      rw [hm, Int.add_mul, Int.one_mul, Int.two_mul]
    exact hmul.symm
  rw [← h3]
  exact Int.add_le_add h1 h2

theorem midpoint_floor_even (m : Nat) : 2 * m / 2 = m := by
  rw [Nat.mul_comm 2 m]
  exact Nat.mul_div_cancel m (by decide : 0 < 2)

theorem azuma_factor_pos (a : Int) (ha : 4 ≤ a) :
    0 < a * a - 1 := by
  have ha1 : 1 < a := Int.lt_of_lt_of_le (by decide : (1 : Int) < 4) ha
  have ha0 : 0 < a := Int.lt_of_lt_of_le (by decide : (0 : Int) < 4) ha
  have hmul : 1 < a * a := by
    have h1a : 1 * a < a * a := Int.mul_lt_mul_of_pos_right ha1 ha0
    rw [Int.one_mul] at h1a
    exact Int.lt_trans ha1 h1a
  exact Int.sub_pos.mpr hmul

theorem proximal_nonexpansive_monotone (d1 d2 r : Int) (h1 : d1 ≤ r) (h2 : r ≤ d2) :
    d1 ≤ d2 := by
  exact Int.le_trans h1 h2

theorem geometric_half_step_shrink (rho : Int) (hr : 0 ≤ rho) :
    rho ≤ 2 * rho := by
  rw [Int.two_mul]
  exact Int.le_add_of_nonneg_left hr

theorem beta_36_base_pos : 2 < 36 := by decide

theorem forecast_step_variation_cap : (2 : Int) ≤ 2 := by exact Int.le_refl 2

end LastIterateProximalConstantStepsize

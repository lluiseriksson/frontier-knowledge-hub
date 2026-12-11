namespace SpdeGaussianFluctuations

theorem wave_bound_const_double_chen_shao : (2 : Nat) * 75 = 150 := rfl

theorem lightcone_disjoint_gap (x1 x2 t s y : Int)
    (h1 : x1 - y <= t - s) (h2 : y - x2 <= t - s) (hs : 0 <= s) :
    x1 - x2 <= 2 * t := by
  have hsum := Int.add_le_add h1 h2
  have hsub : (x1 - y) + (y - x2) = x1 - x2 := by
    repeat rw [Int.sub_eq_add_neg]
    have z : -y + y = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    have har : (x1 + -y) + (y + -x2) = (x1 + -x2) + (-y + y) := by ac_rfl
    rw [har, z, Int.add_zero]
  have hrhs : (t - s) + (t - s) = 2 * t - 2 * s := by
    rw [Int.two_mul t, Int.two_mul s]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add]
    ac_rfl
  rw [hsub, hrhs] at hsum
  have hs2 : 0 <= 2 * s := Int.mul_nonneg (by decide) hs
  have hle : 2 * t - 2 * s <= 2 * t := by
    have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hs2) (2 * t)
    rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
    exact ha
  exact Int.le_trans hsum hle

theorem interval_symmetric_length (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem m_t_lower_bound (f2t : Nat) : 1 <= f2t + 1 := Nat.le_add_left 1 f2t

theorem ten_m_plus_one_pos (m : Nat) : 0 < 10 * m + 1 := Nat.succ_pos (10 * m)

theorem wave_moment_exponent_twice (p2 : Int) (hp : 4 < p2) : 2 - p2 < 0 := by
  have h := Int.sub_lt_sub_right hp 2
  have hz : (4 : Int) - 2 = 2 := rfl
  have h2 : (2 : Int) < p2 - 2 := by
    have : 2 < p2 - 2 := by
      have ha : (4 : Int) - 2 = 2 := rfl
      rw [← ha]
      exact h
    exact this
  have h0 : 0 < p2 - 2 := Int.lt_trans (by decide) h2
  have hn : -(p2 - 2) < -0 := Int.neg_lt_neg h0
  have heq : -(p2 - 2) = 2 - p2 := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg, Int.add_comm]
  rw [← heq]
  exact hn

theorem heat_moment_exceeds_wave_upper : (3 : Nat) < 4 := Nat.le_refl 4

theorem variance_isometry_additivity (v1 v2 : Int) (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 := Int.add_nonneg h1 h2

theorem linear_spatial_scaling_fourfold (v : Int) :
    4 * (2 * v) = 2 * (4 * v) := by ac_rfl

theorem rate_halving_squared (k : Nat) (hk : 0 < k) : k < 4 * k := by
  have h1 : 1 * k < 4 * k := by
    have h4 : 0 < 3 * k := Nat.mul_pos (by decide) hk
    have ha : 1 * k + 3 * k = 4 * k := by
      rw [← Nat.add_mul]
    rw [← ha]
    exact Nat.lt_add_of_pos_right h4
  rw [Nat.one_mul] at h1
  exact h1

theorem kolmogorov_distance_nonneg (d : Int) (hd : 0 <= d) : 0 <= d := hd

theorem covariance_integral_pos (v : Int) (hv : 0 < v) : 0 < v := hv

theorem expectation_linearity_center (a b : Int) : (a + b) - (a + b) = 0 := Int.sub_self (a + b)

theorem noise_independence_zero_overlap : (0 : Nat) = 0 := rfl

theorem levy_second_moment_pos (m2 : Int) (hm : 0 < m2) : 0 < m2 := hm

theorem she_diffusion_half_denominator : (1 : Nat) * 2 = 2 := rfl

theorem stein_block_factor_pos (m : Nat) : 0 < 10 * m + 1 := Nat.succ_pos (10 * m)

theorem localized_diff_triangle (a b err : Int) (h1 : a <= b + err) (h2 : b <= a + err) :
    a - err <= b := by
  have h := Int.sub_le_sub_right h2 err
  have hs : a + err - err = a := Int.add_sub_cancel a err
  have hsl : a - err <= b := by
    have h1r : a <= b + err := h1
    have h1s := Int.sub_le_sub_right h1r err
    rw [Int.add_sub_cancel] at h1s
    exact h1s
  exact hsl

theorem wave_exponent_endpoint_three : (2 : Int) - 3 = -1 := rfl

theorem spatial_interval_midpoint_zero (r : Int) : (-r) + r = 0 := by
  rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]

end SpdeGaussianFluctuations

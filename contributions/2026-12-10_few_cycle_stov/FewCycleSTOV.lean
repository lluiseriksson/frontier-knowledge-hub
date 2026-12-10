namespace FewCycleSTOV

theorem hermite_two_recurrence (u : Int) :
    2 * u * (2 * u) - 2 * 1 * 1 = 4 * u * u - 2 := by
  have e : 2 * u * (2 * u) = 4 * u * u := by ac_rfl
  rw [e, Int.mul_one, Int.mul_one]

theorem hermite_three_recurrence (u : Int) :
    2 * u * (4 * u * u - 2) - 2 * 2 * (2 * u) = 8 * u * u * u - 12 * u := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have e1 : 2 * u * (4 * u * u) = 8 * u * u * u := by ac_rfl
  have e2 : 2 * u * 2 = 4 * u := by ac_rfl
  have e3 : 2 * 2 * (2 * u) = 8 * u := by ac_rfl
  have e4 : -(4 * u) + -(8 * u) = -(12 * u) := by
    rw [← Int.neg_add, ← Int.add_mul]
    rfl
  rw [e1, e2, e3, Int.add_assoc, e4]

theorem hermite_two_even (u : Int) :
    4 * (-u) * (-u) - 2 = 4 * u * u - 2 := by
  have e : 4 * (-u) * (-u) = 4 * ((-u) * (-u)) := Int.mul_assoc 4 (-u) (-u)
  have hs : (-u) * (-u) = u * u := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [e, hs, Int.mul_assoc]

theorem hermite_three_odd (u : Int) :
    8 * (-u) * (-u) * (-u) - 12 * (-u) = -(8 * u * u * u - 12 * u) := by
  have e1 : 8 * (-u) * (-u) * (-u) = -(8 * u * u * u) := by
    simp only [Int.mul_neg, Int.neg_mul, Int.neg_neg]
  have e2 : 12 * (-u) = -(12 * u) := Int.mul_neg 12 u
  rw [e1, e2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]

theorem beam_waist_ratio_complement (z zr : Int) :
    z * z + zr * zr = zr * zr + z * z :=
  Int.add_comm (z * z) (zr * zr)

theorem beam_waist_denom_le (z zr : Int) :
    zr * zr <= z * z + zr * zr := by
  have hsq : 0 <= z * z := by
    match Int.le_total 0 z with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -z := by
        have ht := Int.add_le_add_right h (-z)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-z) * (-z) = z * z := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  have ht := Int.add_le_add_right hsq (zr * zr)
  rw [Int.zero_add] at ht
  exact ht

theorem beam_waist_pos_at_prop (z zr : Int) (hz : 0 < zr) :
    0 < z * z + zr * zr := by
  have hzr : 0 < zr * zr := Int.mul_pos hz hz
  exact Int.lt_of_lt_of_le hzr (beam_waist_denom_le z zr)

theorem vortex_core_modulus_nonneg (tNorm xNorm : Int) :
    0 <= tNorm * tNorm + xNorm * xNorm := by
  have h1 : 0 <= tNorm * tNorm := by
    match Int.le_total 0 tNorm with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -tNorm := by
        have ht := Int.add_le_add_right h (-tNorm)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-tNorm) * (-tNorm) = tNorm * tNorm := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  have h2 : 0 <= xNorm * xNorm := by
    match Int.le_total 0 xNorm with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -xNorm := by
        have ht := Int.add_le_add_right h (-xNorm)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-xNorm) * (-xNorm) = xNorm * xNorm := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg h1 h2

theorem topological_charge_negation_flip (ell : Int) :
    -(-ell) = ell :=
  Int.neg_neg ell

theorem stov_chirality_sign (sgn x : Int) (hs : sgn = -1) :
    sgn * x = -x := by
  rw [hs, Int.neg_mul, Int.one_mul]

theorem fresnel_phase_arg_sq_nonneg (x x0 : Int) :
    0 <= (x - x0) * (x - x0) := by
  match Int.le_total 0 (x - x0) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(x - x0) := by
      have ht := Int.add_le_add_right h (-(x - x0))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(x - x0)) * (-(x - x0)) = (x - x0) * (x - x0) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem far_field_divergence_angle (x z theta : Int) (h : x = z * theta) :
    x - z * theta = 0 := by
  rw [h, Int.sub_self]

theorem gouy_phase_tan_prod (z zr : Int) (hzr : 0 <= zr) :
    z * zr + (-z) * zr = 0 := by
  have _guard := hzr
  rw [Int.neg_mul, Int.add_right_neg]

theorem carrier_freq_pos_spectrum (omega0 dOmega : Int)
    (h1 : 0 < omega0) (h2 : 0 <= dOmega) :
    0 < omega0 + dOmega :=
  Int.lt_of_lt_of_le h1 (by have t := Int.add_le_add_left h2 omega0; rw [Int.add_zero] at t; exact t)

theorem hermite_scale_pow_pos (ell : Nat) :
    1 <= 2 ^ ell :=
  Nat.one_le_pow ell 2 (Nat.zero_lt_succ 1)

theorem fourier_parseval_pair (r1 i1 r2 i2 : Int) :
    (r1 * r1 + i1 * i1) + (r2 * r2 + i2 * i2) = (r1 * r1 + r2 * r2) + (i1 * i1 + i2 * i2) := by
  ac_rfl

theorem stov_oam_conservation (ell1 ell2 ellTot : Int) (h : ell1 + ell2 = ellTot) :
    ellTot - ell1 = ell2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem rayleigh_range_scales_w0 (w0_1 w0_2 : Int)
    (h1 : 0 <= w0_1) (hle : w0_1 <= w0_2) :
    w0_1 * w0_1 <= w0_2 * w0_2 :=
  Int.mul_le_mul hle hle h1 (Int.le_trans h1 hle)

theorem transverse_waist_growth_nonneg (w0 wz : Int) (h : w0 <= wz) :
    0 <= wz - w0 :=
  Int.sub_nonneg_of_le h

theorem vortex_center_intensity_zero : (0 : Int) * 0 + 0 * 0 = 0 := rfl

end FewCycleSTOV

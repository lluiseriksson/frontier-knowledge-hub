namespace FiniteMirrorOpenResonator

/-- Scaled diffraction denominator `s - 2 * iVal` for spillover fraction `iVal / s`. -/
def mirrorDenom (s iVal : Int) : Int := s - 2 * iVal

/-- Scaled diffraction numerator `s - iVal`. -/
def mirrorNum (s iVal : Int) : Int := s - iVal

/-- Perturbed wavenumber sum `k + dk`. -/
def kappaShift (k dk : Int) : Int := k + dk

/-- Excess loss numerator `(s - iVal) - (s - 2 * iVal) = iVal`. -/
def lossExcess (s iVal : Int) : Int := mirrorNum s iVal - mirrorDenom s iVal

theorem mirror_excess_eq (s iVal : Int) :
    lossExcess s iVal = iVal := by
  dsimp [lossExcess, mirrorNum, mirrorDenom]
  rw [Int.sub_eq_add_neg (a := s - iVal) (b := s - 2 * iVal)]
  rw [Int.sub_eq_add_neg (a := s) (b := iVal)]
  rw [Int.sub_eq_add_neg (a := s) (b := 2 * iVal), Int.neg_add (a := s) (b := -(2 * iVal)), Int.neg_neg]
  rw [Int.add_assoc s (-iVal) (-s + 2 * iVal), Int.add_comm (-iVal) (-s + 2 * iVal)]
  rw [Int.add_assoc (-s) (2 * iVal) (-iVal), ← Int.add_assoc s (-s) (2 * iVal + -iVal)]
  rw [Int.add_right_neg, Int.zero_add, Int.two_mul, Int.add_assoc iVal iVal (-iVal)]
  rw [Int.add_right_neg, Int.add_zero]

theorem mirrorDenom_pos {s iVal : Int} (h : 2 * iVal < s) :
    0 < mirrorDenom s iVal := Int.sub_pos.mpr h

theorem mirrorNum_gt_denom {s iVal : Int} (hi : 0 < iVal) :
    mirrorDenom s iVal < mirrorNum s iVal := by
  have h0 : 0 < lossExcess s iVal := by
    rw [mirror_excess_eq]
    exact hi
  dsimp [lossExcess] at h0
  exact Int.sub_pos.mp h0

theorem mirrorDenom_nonneg_half {s iVal : Int} (h : 2 * iVal <= s) :
    0 <= mirrorDenom s iVal := Int.sub_nonneg.mpr h

theorem mirrorNum_zero_spillover (s : Int) :
    mirrorNum s 0 = s := Int.sub_zero s

theorem mirrorDenom_zero_spillover (s : Int) :
    mirrorDenom s 0 = s := by
  dsimp [mirrorDenom]
  exact Int.sub_zero s

theorem kappaShift_zero_loss (k : Int) : kappaShift k 0 = k :=
  Int.add_zero k

theorem kappaShift_additive (k dk1 dk2 : Int) :
    kappaShift (kappaShift k dk1) dk2 = kappaShift k (dk1 + dk2) :=
  Int.add_assoc k dk1 dk2

theorem purcell_cooperativity_scale {gJ g0 : Int} (hg : 0 <= gJ) (h0 : 0 < g0) :
    0 <= gJ * g0 := Int.mul_nonneg hg (Int.le_of_lt h0)

theorem purcell_enhancement_pos {gJ g0 : Int} (h : g0 <= gJ) :
    0 <= gJ - g0 := Int.sub_nonneg.mpr h

theorem dicke_coeff_sq_add_comm (c1 c2 : Int) :
    c1 * c1 + c2 * c2 = c2 * c2 + c1 * c1 := Int.add_comm (c1 * c1) (c2 * c2)

theorem helmholtz_wave_sq_nonneg (k : Int) :
    0 <= k * k := by
  by_cases hk : 0 <= k
  · exact Int.mul_nonneg hk hk
  · have hn : 0 <= -k := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp hk))
      rw [Int.neg_zero] at t
      exact t
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem cavity_length_pos {len : Int} (h : 0 < len) : 0 < len := h

theorem gaussian_waist_ratio_order {x1 x2 : Int} (h : x1 <= x2) :
    x1 - x2 <= 0 := by
  have t := Int.sub_le_sub_right h x2
  rw [Int.sub_self] at t
  exact t

theorem fresnel_emitter_count_pos (nEmit : Nat) (hn : 1 <= nEmit) :
    0 < nEmit := hn

theorem mode_polarization_dim_two : (1 : Nat) + 1 = 2 := rfl

theorem green_tensor_pole_gap {kRes kProbe : Int} (h : kProbe < kRes) :
    0 < kRes - kProbe := Int.sub_pos.mpr h

theorem finite_mirror_cutoff_gap (w1 w2 : Int) :
    (w1 - w2) + w2 = w1 := Int.sub_add_cancel w1 w2

theorem roundtrip_phase_shift_comm (p1 p2 : Int) :
    p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem open_cavity_step_count_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

end FiniteMirrorOpenResonator

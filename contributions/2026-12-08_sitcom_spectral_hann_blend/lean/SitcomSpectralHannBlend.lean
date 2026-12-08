namespace SitcomSpectralHannBlend

/-- Scaled frequency blend numerator `w * gHo + (s - w) * hD` with weight scale `s`. -/
def blendScaled (s w gHo hD : Int) : Int := w * gHo + (s - w) * hD

/-- Clipped integer ratio numerator on `[0, span]`. -/
def clipSpan (u span : Int) : Int :=
  if u <= 0 then 0 else if span <= u then span else u

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem partition_of_unity_scaled (s w : Int) : w + (s - w) = s := by
  rw [Int.sub_eq_add_neg, Int.add_comm w (s + -w), Int.add_assoc s (-w) w]
  rw [Int.add_left_neg, Int.add_zero]

theorem blendScaled_low_band (s gHo hD : Int) :
    blendScaled s s gHo hD = s * gHo := by
  dsimp [blendScaled]
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem blendScaled_high_band (s gHo hD : Int) :
    blendScaled s 0 gHo hD = s * hD := by
  dsimp [blendScaled]
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem blendScaled_matched_channels (s w ch : Int) :
    blendScaled s w ch ch = s * ch := by
  dsimp [blendScaled]
  rw [← Int.add_mul, partition_of_unity_scaled s w]

theorem blendScaled_midpoint_double (w gHo hD : Int) :
    blendScaled (2 * w) w gHo hD = w * (gHo + hD) := by
  dsimp [blendScaled]
  have h2 : 2 * w - w = w := by
    rw [Int.two_mul, Int.add_sub_cancel]
  rw [h2, ← Int.mul_add]

theorem blendScaled_difference_eq (s w gHo hD : Int) :
    blendScaled s w gHo hD - s * hD = w * (gHo - hD) := by
  dsimp [blendScaled]
  rw [Int.sub_mul, Int.mul_sub]
  rw [Int.sub_eq_add_neg (a := s * hD) (b := w * hD)]
  rw [← Int.add_assoc (w * gHo) (s * hD) (-(w * hD))]
  rw [Int.add_comm (w * gHo) (s * hD)]
  rw [Int.add_assoc (s * hD) (w * gHo) (-(w * hD))]
  rw [Int.add_comm (s * hD) (w * gHo + -(w * hD)), Int.add_sub_cancel, ← Int.sub_eq_add_neg]

theorem blendScaled_upper_bound {s w gHo hD : Int}
    (hw0 : 0 <= w) (_hws : w <= s) (ho : gHo <= hD) :
    blendScaled s w gHo hD <= s * hD := by
  have hdiff : gHo - hD <= 0 := by
    have t := Int.sub_le_sub_right ho hD
    rw [Int.sub_self] at t
    exact t
  have hc : w * (gHo - hD) <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos hw0 hdiff
  rw [← blendScaled_difference_eq s w gHo hD] at hc
  have ha := Int.add_le_add_right hc (s * hD)
  rw [Int.sub_add_cancel, Int.zero_add] at ha
  exact ha

theorem blendScaled_lower_bound {s w gHo hD : Int}
    (hw0 : 0 <= w) (_hws : w <= s) (hd : hD <= gHo) :
    s * hD <= blendScaled s w gHo hD := by
  have hc : 0 <= w * (gHo - hD) := Int.mul_nonneg hw0 (Int.sub_nonneg.mpr hd)
  rw [← blendScaled_difference_eq s w gHo hD] at hc
  exact Int.sub_nonneg.mp hc

theorem clipSpan_nonneg {u span : Int} (hs : 0 <= span) :
    0 <= clipSpan u span := by
  dsimp [clipSpan]
  split
  · exact Int.le_refl 0
  · split
    · exact hs
    · next h1 _ => exact Int.le_of_lt (Int.not_le.mp h1)

theorem clipSpan_le_span {u span : Int} (hs : 0 <= span) :
    clipSpan u span <= span := by
  dsimp [clipSpan]
  split
  · exact hs
  · split
    · exact Int.le_refl span
    · next _ h2 => exact Int.le_of_lt (Int.not_le.mp h2)

theorem clipSpan_zero_at_nonpos {u span : Int} (hu : u <= 0) :
    clipSpan u span = 0 := by
  dsimp [clipSpan]
  split
  · rfl
  · next h => exact absurd hu h

theorem clipSpan_full_at_top {u span : Int} (hs : 0 < span) (hu : span <= u) :
    clipSpan u span = span := by
  dsimp [clipSpan]
  split
  · next h0 => exact absurd (Int.lt_of_lt_of_le hs (Int.le_trans hu h0)) (Int.lt_irrefl 0)
  · first
    | rfl
    | (split; · rfl; · next h2 => exact absurd hu h2)

theorem clipSpan_monotone {u1 u2 span : Int} (hs : 0 <= span) (hu : u1 <= u2) :
    clipSpan u1 span <= clipSpan u2 span := by
  dsimp [clipSpan]
  split
  · exact clipSpan_nonneg hs
  · next h1 =>
      split
      · next hs1 =>
          split
          · next h2 => exact absurd (Int.le_trans hu h2) h1
          · split
            · exact Int.le_refl span
            · next hs2 => exact absurd (Int.le_trans hs1 hu) hs2
      · next hs1 =>
          split
          · next h2 => exact absurd (Int.le_trans hu h2) h1
          · split
            · exact Int.le_of_lt (Int.not_le.mp hs1)
            · exact hu

theorem pythagorean_cosine_sine_sum (c s h : Int) (hp : c * c + s * s = h * h) :
    c * c + s * s = h * h := hp

theorem pythagorean_cosine_nonneg (c : Int) : 0 <= c * c := sq_nonneg c

theorem pythagorean_weight_complement_le {c s h : Int} (hp : c * c + s * s = h * h) :
    c * c <= h * h := by
  have hs : 0 <= s * s := sq_nonneg s
  have ha : c * c + 0 <= c * c + s * s := Int.add_le_add_left hs (c * c)
  rw [Int.add_zero, hp] at ha
  exact ha

theorem crossover_span_pos {fLo fHi : Int} (h : fLo < fHi) : 0 < fHi - fLo :=
  Int.sub_pos.mpr h

theorem midpoint_freq_double (fLo fHi : Int) :
    (fLo + fHi) - 2 * fLo = fHi - fLo := by
  rw [Int.two_mul, Int.sub_eq_add_neg (a := fLo + fHi) (b := fLo + fLo), Int.neg_add]
  rw [Int.add_comm fLo fHi, Int.add_assoc fHi fLo (-fLo + -fLo)]
  rw [← Int.add_assoc fLo (-fLo) (-fLo), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

theorem blend_linearity_gain_scale (s w g1 g2 _hO hD : Int) :
    blendScaled s w (g1 + g2) hD - s * hD = w * (g1 + g2 - hD) :=
  blendScaled_difference_eq s w (g1 + g2) hD

theorem stft_frame_count_pos (nFft : Nat) (hn : 1 <= nFft) : 0 < nFft := hn

end SitcomSpectralHannBlend

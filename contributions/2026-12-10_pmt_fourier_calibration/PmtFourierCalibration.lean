namespace PmtFourierCalibration

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem gain_estimation_exact (q0 qr mu g : Int)
    (h : qr = q0 + mu * g) :
    qr - q0 = mu * g := by
  rw [h, Int.add_comm q0 (mu * g), Int.add_sub_cancel]

theorem zero_bias_when_exact_gain (g gt : Int) (h : g = gt) :
    g - gt = 0 := by
  rw [h, Int.sub_self]

theorem fourier_damping_exponent_nonpos (mu re_s s0 k : Int)
    (hm : 0 <= mu) (hre : re_s <= 1) :
    -(mu * (1 - re_s) + (s0 * k) * (s0 * k)) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.add_nonneg (Int.mul_nonneg hm (Int.sub_nonneg_of_le hre)) (sq_nonneg (s0 * k)))

theorem calibration_band_k1_lt_k2 : (2 : Int) < 3 := Int.le.intro 0 rfl

theorem gaussian_pedestal_variance_pos (sig : Int) (hs : 0 < sig) :
    0 < sig * sig :=
  Int.mul_pos hs hs

theorem poisson_recurrence_weight_nonneg (w mu : Int)
    (hw : 0 <= w) (hm : 0 <= mu) :
    0 <= w * mu :=
  Int.mul_nonneg hw hm

theorem total_charge_expectation (q0 mu g qr : Int) (h : q0 + mu * g = qr) :
    qr - mu * g = q0 := by
  rw [<- h, Int.add_sub_cancel]

theorem occupancy_mu_positive (ntot nt : Int) (h : 0 < nt) (ht : nt <= ntot) :
    0 < ntot :=
  Int.lt_of_lt_of_le h ht

theorem dark_noise_fraction_nonneg (f n : Int) (hf : 0 <= f) (hn : 0 < n) :
    0 <= f * n :=
  Int.mul_nonneg hf (Int.le_of_lt hn)

theorem convolution_index_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem zero_pe_pedestal_base (q0 : Int) :
    q0 + 0 = q0 :=
  Int.add_zero q0

theorem spectral_magnitude_squared_nonneg (re im : Int) :
    0 <= re * re + im * im :=
  Int.add_nonneg (sq_nonneg re) (sq_nonneg im)

theorem gain_bias_monotone (g1 g2 gt : Int) (h : g1 <= g2) :
    g1 - gt <= g2 - gt :=
  Int.sub_le_sub_right h gt

theorem polya_shape_param_pos (th : Int) (ht : 0 <= th) :
    0 < 1 + th :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right ht)

theorem frequency_cutoff_ordered (k1 k2 : Int) (h : k1 <= k2) :
    0 <= k2 - k1 :=
  Int.sub_nonneg_of_le h

theorem single_pe_shape_weight_sum (w : Int) (hw0 : 0 <= w) (hw1 : w <= 1) :
    0 <= w * (1 - w) :=
  Int.mul_nonneg hw0 (Int.sub_nonneg_of_le hw1)

theorem fourier_transform_linearity (a1 a2 c : Int) :
    c * (a1 + a2) = c * a1 + c * a2 :=
  Int.mul_add c a1 a2

theorem pmt_channel_count_pos (c : Nat) : 0 < c + 1 := Nat.zero_lt_succ c

theorem relative_bias_zero_iff (g gt : Int) (h : g - gt = 0) :
    g = gt :=
  Int.sub_eq_zero.mp h

theorem signal_pedestal_separation (q0 qr : Int) (h : q0 < qr) :
    0 < qr - q0 :=
  Int.sub_pos_of_lt h

end PmtFourierCalibration

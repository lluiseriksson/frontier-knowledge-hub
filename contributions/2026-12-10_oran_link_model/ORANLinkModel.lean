namespace ORANLinkModel

theorem ibler_beta_cleared_identity (O F : Int) (hO : 0 < O) (hF : F < O) :
    F * O = F * ((O - F) + F) := by
  have _g1 := hO
  have _g2 := hF
  have h1 : (O - F) + F = O := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [h1]

theorem slot_accounting_total_split (newTB retx totalTB : Int)
    (h : newTB = totalTB - retx) :
    newTB + retx = totalTB := by
  rw [h]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem tx_power_delta_add (att att0 bo bo0 : Int) :
    -(att - att0) - (bo - bo0) = (att0 + bo0) - (att + bo) := by
  have hL : -(att - att0) - (bo - bo0) = att0 + bo0 + -att + -bo := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : (att0 + bo0) - (att + bo) = att0 + bo0 + -att + -bo := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hL, hR]

theorem sinr_reciprocal_additive_bound (invGam ici invTx invRx : Int)
    (h1 : 0 <= ici) (h2 : 0 <= invTx) (h3 : 0 <= invRx) :
    invGam <= invGam + ici + invTx + invRx := by
  have hS : 0 <= ici + invTx + invRx := Int.add_nonneg (Int.add_nonneg h1 h2) h3
  have ht := Int.add_le_add_left hS invGam
  simpa only [Int.add_zero, Int.add_assoc] using ht

theorem papr_sum_eq_sample_count (s N mean : Int) (h : s = N * mean) :
    s - N * mean = 0 := by
  rw [h, Int.sub_self]

theorem papr_max_ge_average (maxPsi total N : Int)
    (h : total <= N * maxPsi) :
    0 <= N * maxPsi - total :=
  Int.sub_nonneg_of_le h

theorem error_floor_ratio_lt_one (num den : Int) (_hn : 0 <= num) (hd : 0 < den) :
    num < den + num := by
  have ht := Int.add_lt_add_right hd num
  simpa only [Int.zero_add] using ht

theorem error_floor_nonneg (cf qf : Int) (hc : 0 <= cf) (hq : 0 <= qf) :
    0 <= cf * qf :=
  Int.mul_nonneg hc hq

theorem ici_doppler_sq_nonneg (eps : Int) :
    0 <= eps * eps := by
  match Int.le_total 0 eps with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -eps := by
      have ht := Int.add_le_add_right h (-eps)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-eps) * (-eps) = eps * eps := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem mcs_loop_window_bracket (lo w hi : Int) (h1 : lo <= w) (h2 : w <= hi) :
    lo <= hi :=
  Int.le_trans h1 h2

theorem dwell_share_total_steps (nUp nDn : Nat) :
    nUp + nDn = nDn + nUp :=
  Nat.add_comm nUp nDn

theorem ofdm_subcarrier_count_bound (K N : Nat) (h : K <= N) :
    K <= N := h

theorem retx_ratio_monotone (f1 f2 o : Int) (h : f1 <= f2) (ho : 0 <= o) :
    f1 * o <= f2 * o :=
  Int.mul_le_mul_of_nonneg_right h ho

theorem attenuation_step_nonneg (a0 a1 : Int) (h : a0 <= a1) :
    0 <= a1 - a0 :=
  Int.sub_nonneg_of_le h

theorem ibler_zero_retx_zero : (0 : Int) * 10 = 0 := rfl

theorem hardware_impairment_noise_sum (nTx nRx : Int) (h1 : 0 <= nTx) (h2 : 0 <= nRx) :
    0 <= nTx + nRx :=
  Int.add_nonneg h1 h2

theorem cyclic_prefix_margin (cp len : Nat) (h : cp <= len) :
    len - cp + cp = len :=
  Nat.sub_add_cancel h

theorem nack_count_le_slot_blocks (nack cap : Nat) (h : nack <= cap) :
    nack <= cap := h

theorem backoff_zero_no_shift (bo0 : Int) :
    bo0 - bo0 = 0 :=
  Int.sub_self bo0

theorem snr_gap_nonneg (sHi sLo : Int) (h : sLo <= sHi) :
    0 <= sHi - sLo :=
  Int.sub_nonneg_of_le h

end ORANLinkModel

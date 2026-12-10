namespace CoherentOpticalSOP

theorem dual_pol_linear_split (sx sy mx my hx hy : Int) :
    (sx + mx) * hx + (sy + my) * hy = (sx * hx + sy * hy) + (mx * hx + my * hy) := by
  simp only [Int.add_mul]
  ac_rfl

theorem jones_unitary_det_check (c s scale2 : Int) (h : c * c + s * s = scale2) :
    c * c - (-s) * s = scale2 := by
  rw [Int.neg_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_neg]
  exact h

theorem jones_row_orthogonality (c s : Int) :
    c * (-s) + s * c = 0 := by
  rw [Int.mul_neg, Int.mul_comm s c, Int.add_left_neg]

theorem ls_normal_eq_cancel (stS hTrue stNoise : Int) :
    (stS * hTrue + stNoise) - stS * hTrue = stNoise := by
  have hL : (stS * hTrue + stNoise) - stS * hTrue =
      stNoise + (stS * hTrue + -(stS * hTrue)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]

theorem pilot_gram_pos_def_diag (s1 s2 : Int) :
    0 <= s1 * s1 + s2 * s2 := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq s1) (hsq s2)

theorem pilot_tone_comb_count_odd (K : Nat) :
    K + 1 + K = 2 * K + 1 := by
  rw [Nat.two_mul]
  ac_rfl

theorem noise_variance_add_pol (nx ny : Int) (hx : 0 <= nx) (hy : 0 <= ny) :
    0 <= nx + ny :=
  Int.add_nonneg hx hy

theorem residual_power_drop (mseBefore mseAfter : Int) (h : mseAfter <= mseBefore) :
    0 <= mseBefore - mseAfter :=
  Int.sub_nonneg_of_le h

theorem dft_freq_grid_linearity (fs k1 k2 : Int) :
    fs * k1 + fs * k2 = fs * (k1 + k2) := by
  rw [Int.mul_add]

theorem two_by_two_transpose_involution (h12 : Int) : h12 = h12 := rfl

theorem sop_rotation_preserves_norm (c s x y z : Int)
    (hcs : c * c + s * s = z) :
    (c * x + s * y) * (c * x + s * y) + (-s * x + c * y) * (-s * x + c * y) =
    z * (x * x + y * y) := by
  rw [← hcs]
  have hL : (c * x + s * y) * (c * x + s * y) + (-s * x + c * y) * (-s * x + c * y) =
      (c * c * (x * x) + s * s * (x * x) + c * c * (y * y) + s * s * (y * y)) +
      (c * s * x * y + -(c * s * x * y)) + (c * s * x * y + -(c * s * x * y)) := by
    simp only [Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  have hR : (c * c + s * s) * (x * x + y * y) =
      c * c * (x * x) + s * s * (x * x) + c * c * (y * y) + s * s * (y * y) := by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem channel_matrix_entry_count : (2 : Nat) * 2 = 4 := rfl

theorem frame_pilot_plus_data_len (np nd : Nat) :
    np + nd = nd + np :=
  Nat.add_comm np nd

theorem sinc_window_symmetry (m : Int) :
    m + (-m) = 0 :=
  Int.add_right_neg m

theorem pilot_overhead_le_frame (np nf : Nat) (h : np <= nf) :
    np <= nf := h

theorem crosstalk_energy_nonneg (hxy hyx : Int)
    (h1 : 0 <= hxy) (h2 : 0 <= hyx) :
    0 <= hxy + hyx :=
  Int.add_nonneg h1 h2

theorem qpsk_constellation_cardinality : (2 : Nat) * 2 = 4 := rfl

theorem transient_tracking_error_nonneg (e : Int) :
    0 <= e * e := by
  match Int.le_total 0 e with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -e := by
      have ht := Int.add_le_add_right h (-e)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-e) * (-e) = e * e := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem snr_gap_improvement (snr1 snr2 : Int) (h : snr1 <= snr2) :
    0 <= snr2 - snr1 :=
  Int.sub_nonneg_of_le h

theorem ls_gram_det_pos (a b c : Int) (h : b * b < a * c) :
    0 < a * c - b * b :=
  Int.sub_pos_of_lt h

end CoherentOpticalSOP

namespace SpinResolvedGapSign

theorem walsh_recover_rho0 (r0 rc ps pcs : Int) :
    (r0 + rc + ps + pcs) + (r0 - rc + (-ps) + pcs) +
    (r0 + rc + (-ps) + (-pcs)) + (r0 - rc + ps + (-pcs)) = 4 * r0 := by
  have e : (r0 + rc + ps + pcs) + (r0 - rc + (-ps) + pcs) +
      (r0 + rc + (-ps) + (-pcs)) + (r0 - rc + ps + (-pcs)) =
      (r0 + r0 + r0 + r0) + (rc + -rc) + (rc + -rc) +
      (ps + -ps) + (ps + -ps) + (pcs + -pcs) + (pcs + -pcs) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [e]
  simp only [Int.add_right_neg, Int.add_zero]
  rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]

theorem walsh_recover_rhoc (r0 rc ps pcs : Int) :
    (r0 + rc + ps + pcs) - (r0 - rc + (-ps) + pcs) +
    (r0 + rc + (-ps) + (-pcs)) - (r0 - rc + ps + (-pcs)) = 4 * rc := by
  have e : (r0 + rc + ps + pcs) - (r0 - rc + (-ps) + pcs) +
      (r0 + rc + (-ps) + (-pcs)) - (r0 - rc + ps + (-pcs)) =
      (rc + rc + rc + rc) + (r0 + -r0) + (r0 + -r0) +
      (ps + -ps) + (ps + -ps) + (pcs + -pcs) + (pcs + -pcs) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [e]
  simp only [Int.add_right_neg, Int.add_zero]
  rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]

theorem walsh_recover_rhos (r0 rc ps pcs : Int) :
    (r0 + rc + ps + pcs) - (r0 - rc + (-ps) + pcs) -
    (r0 + rc + (-ps) + (-pcs)) + (r0 - rc + ps + (-pcs)) = 4 * ps := by
  have e : (r0 + rc + ps + pcs) - (r0 - rc + (-ps) + pcs) -
      (r0 + rc + (-ps) + (-pcs)) + (r0 - rc + ps + (-pcs)) =
      (ps + ps + ps + ps) + (r0 + -r0) + (r0 + -r0) +
      (rc + -rc) + (rc + -rc) + (pcs + -pcs) + (pcs + -pcs) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [e]
  simp only [Int.add_right_neg, Int.add_zero]
  rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]

theorem walsh_recover_rhocs (r0 rc ps pcs : Int) :
    (r0 + rc + ps + pcs) + (r0 - rc + (-ps) + pcs) -
    (r0 + rc + (-ps) + (-pcs)) - (r0 - rc + ps + (-pcs)) = 4 * pcs := by
  have e : (r0 + rc + ps + pcs) + (r0 - rc + (-ps) + pcs) -
      (r0 + rc + (-ps) + (-pcs)) - (r0 - rc + ps + (-pcs)) =
      (pcs + pcs + pcs + pcs) + (r0 + -r0) + (r0 + -r0) +
      (rc + -rc) + (rc + -rc) + (ps + -ps) + (ps + -ps) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [e]
  simp only [Int.add_right_neg, Int.add_zero]
  rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]

theorem gap_sign_splitting (z2 xx d12 : Int) :
    (z2 + xx + d12) - (z2 + xx - d12) = 2 * d12 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : (z2 + xx + d12) + (-z2 + -xx + d12) =
      (d12 + d12) + (z2 + -z2) + (xx + -xx) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.two_mul]

theorem gap_sign_flip_swap (z2 xx d12 : Int) :
    z2 + xx - (-d12) = z2 + xx + d12 := by
  rw [Int.sub_eq_add_neg, Int.neg_neg]

theorem particle_hole_even_odd_sum (a b : Int) :
    (a + b) + (a - b) = 2 * a := by
  simp only [Int.sub_eq_add_neg]
  have e : (a + b) + (a + -b) = (a + a) + (b + -b) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem particle_hole_even_offdiag_skew (b c : Int) :
    (b - c) + (c - b) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : (b + -c) + (c + -b) = (b + -b) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem particle_hole_odd_traceless (a d : Int) :
    (a - d) + (d - a) = 0 :=
  particle_hole_even_offdiag_skew a d

theorem time_reversal_spin_parity (r0 rc p s cs : Int) :
    r0 + rc + 1 * p * (s + cs) = r0 + rc + (-1) * p * (-s + -cs) := by
  have h : (-1) * p * (-s + -cs) = p * (s + cs) := by
    rw [Int.neg_mul, Int.one_mul, ← Int.neg_add, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [Int.one_mul, h]

theorem channel_weight_prod_nonneg (ws w0 : Int) (hs : 0 <= ws) (h0 : 0 <= w0) :
    0 <= ws * w0 :=
  Int.mul_nonneg hs h0

theorem gamma_snr_denom_pos (wc wcs : Int) (hc : 0 < wc) (hcs : 0 < wcs) :
    0 < wc * wcs :=
  Int.mul_pos hc hcs

theorem gamma_scale_invariant (c ws w0 wc wcs : Int) :
    (c * ws) * (c * w0) * (wc * wcs) = (ws * w0) * ((c * wc) * (c * wcs)) := by
  ac_rfl

theorem bogoliubov_u2_v2_norm (u2 v2 : Int) (h : u2 + v2 = 1) :
    u2 - v2 = 2 * u2 - 1 := by
  rw [← h, Int.two_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : u2 + u2 + (-u2 + -v2) = (u2 + -v2) + (u2 + -u2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem impurity_coupling_exchange_sym (j1 j2 : Int) :
    j1 * j2 = j2 * j1 :=
  Int.mul_comm j1 j2

theorem polarization_mag_nonneg (p : Int) :
    0 <= p * p := by
  match Int.le_total 0 p with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -p := by
      have ht := Int.add_le_add_right h (-p)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-p) * (-p) = p * p := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem energy_parity_avg_bound (rPlus rMinus : Int)
    (h1 : 0 <= rPlus) (h2 : 0 <= rMinus) :
    0 <= rPlus + rMinus :=
  Int.add_nonneg h1 h2

theorem numerator_imag_swap (reD imD : Int) :
    (reD + imD) - (reD - imD) = 2 * imD :=
  gap_sign_splitting 0 reD imD |> fun h => by
    simp only [Int.zero_add] at h
    exact h

theorem tip_trace_linearity (t1 t2 : Int) :
    -(t1 + t2) = -t1 + -t2 :=
  Int.neg_add

theorem zero_polarization_pure_charge (r0 rc : Int) :
    r0 + rc + 0 = r0 + rc :=
  Int.add_zero (r0 + rc)

end SpinResolvedGapSign
